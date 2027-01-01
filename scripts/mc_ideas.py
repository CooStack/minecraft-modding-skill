"""按版本查询研究卡，按问题查询 experience 开发经验或 topics 跨版本证据。"""
import argparse
from contextlib import closing
from collections import Counter
import json
from pathlib import Path
import re
import sqlite3
import zlib

if __package__:
    from .mc_community import catalog, rank, permalink
    from .mc_prompt_scope import scoped_tasks
    from .mc_recall.analysis import plan
    from .mc_recall.cards import card_id, system_cards
    from .mc_recall.scenarios import WEAK_GENERATION
    from .mc_recall.scoring import cue_score, independent_terms, media_match, preferences, recommendation, system_evidence
    from .mc_recall.terms import DOMAINS, GENERAL_CUES, MEDIA_DOMAINS, MEDIUM, SCOPE_TAGS
else:
    from mc_community import catalog, rank, permalink
    from mc_prompt_scope import scoped_tasks
    from mc_recall.analysis import plan
    from mc_recall.cards import card_id, system_cards
    from mc_recall.scenarios import WEAK_GENERATION
    from mc_recall.scoring import cue_score, independent_terms, media_match, preferences, recommendation, system_evidence
    from mc_recall.terms import DOMAINS, GENERAL_CUES, MEDIA_DOMAINS, MEDIUM, SCOPE_TAGS


def studies(root, version):
    if version == '1.21.1':
        yield from json.loads((root/'studies.json').read_text(encoding='utf8'))
    else:
        for path in sorted((root/'versions').glob('group-*.md')):
            sections = re.split(r'(?m)^##\s+([^\n]+)\n',path.read_text(encoding='utf8'))
            for heading,body in zip(sections[1::2],sections[2::2]):
                yield {'id':heading.strip(' `'), 'comparison':body.strip()}


def matches(phrase, row, card):
    if not phrase:
        return 1
    text = ' '.join(str(v) for k,v in card.items() if k!='sources').casefold()
    terms = phrase.casefold().split()
    return sum(rank(row,t) + 5*(t in text) + 10*(t in card.get('topic','')) for t in terms)


def topic_hits(root, phrase):
    terms = list(dict.fromkeys(phrase.casefold().split()))
    links = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    pairs = sorted({word[i:i+2] for word in re.findall('[一-鿿]{4,}', phrase) for i in range(len(word)-1)})
    for folder in ('mainline', 'geckolib', 'iris', 'handbook'):
        for path in sorted((root/folder).glob('*.md')):
            if path.stem == 'index':
                continue
            title = heading = ''
            best = {}
            for number, line in enumerate(path.read_text(encoding='utf8').splitlines(), 1):
                if line.startswith('# '):
                    title = line[2:]
                    continue
                if line.startswith(('## ', '### ')):
                    heading = line.split(' ', 1)[1]
                    continue
                if not line.strip() or line.startswith('|---'):
                    continue
                plain = links.sub(r'\1', line).replace('<br>', ' ').strip('| ')
                text = plain.casefold()
                section = (heading + ' ' + title + ' ' + path.stem).casefold()
                exact = [term for term in terms if term in text]
                in_title = [term for term in terms if term in section]
                overlap = [pair for pair in pairs if pair in text]
                if not exact and not in_title and len(overlap) < 2:
                    continue
                score = 20*len(set(exact + in_title)) + 6*len(in_title) + min(12, len(overlap))
                score += 3*sum(pair in section for pair in pairs)
                sources = list(dict.fromkeys(u for _,u in links.findall(line) if '/blob/' in u))
                if sources:
                    score += 4
                if heading in best and best[heading][0] >= score:
                    continue
                pos = min((text.index(k) for k in (exact or overlap)), default=0)
                start = max(0, pos-65)
                snippet = ('…' if start else '') + plain[start:start+260] + ('…' if len(plain)>start+260 else '')
                data = dict(doc=path.relative_to(root).as_posix(), line=number, section=heading or title,
                            excerpt=snippet, matched=list(dict.fromkeys(exact + in_title)) or overlap, sources=sources[:4])
                best[heading] = (score, data)
            yield from best.values()


def _best(tasks, lookup, clauses=()):
    """按委托绑定分句。重复卡片只合并已支持的位置，不跨委托拼分数或关键词。"""
    found = {}
    for task in tasks:
        positive = task.positive.casefold()
        sources = [(i, text) for i, text in clauses if text in positive]
        for score, hit in lookup(task):
            key = hit['id']
            prior, best = found.get(key, (score, hit))
            chosen = hit if score > prior else best
            if clauses:
                positions = {i for i, text in sources if any(t.casefold() in text for t in hit['matched'])}
                chosen['clauses'] = sorted(positions.union(best.get('clauses', ())))
            found[key] = max(score, prior), chosen
    return found.values()


def _sections(folder):
    for path in sorted(folder.glob('*.md')):
        if path.stem=='index':
            continue
        text = path.read_text(encoding='utf8')
        for section in re.finditer(r'(?ms)^## (.+?)\n(.*?)(?=^## |\Z)',text):
            title,body = section.groups()
            fields = dict(re.findall(r'(?m)^(线索|判断|依据|边界|验证)：(.+)$',body))
            terms = fields['线索'].casefold().split()
            doc = path.relative_to(folder.parent).as_posix()
            yield doc, text.count('\n', 0, section.start()) + 1, title, fields, terms, path.stem == 'media'


def _experience(sections, task, bias):
    positive = task.positive.casefold()
    direct = task.direct
    scoped = {t for d in direct for t in DOMAINS[d].split()}
    words = set(re.findall(r'[a-z0-9_]+|[一-鿿]{2,}', positive))
    words.update(direct.get('inventory_ui', ()))
    for doc, line, title, fields, terms, media in sections:
        if scenario := SCOPE_TAGS.get(terms[0]):
            matched = direct.get(scenario)
            if not matched:
                continue
            score = cue_score(matched) + 9
        elif media:
            hit = media_match(terms, positive, words, direct)
            if not hit:
                continue
            _, matched, score = hit
        else:
            matched = [t for t in terms if (t in words if t.isascii() else t in positive)
                       and (t not in WEAK_GENERATION or t in direct.get('worldgen', ()))]
            # 若上下文分析已排除某个同名领域（如机器菜单、背包图标），不能只凭名词再派一次。
            if matched and not set(matched) & scoped and all(t in DOMAIN_WORDS for t in matched):
                continue
            # 不按出处名或验证样例召回，避免同名个案挤掉机制相关的经验。
            concepts = title.casefold()+' '+fields['判断'].casefold()
            hints = sorted(w for w in words if len(w)>=2 and w in concepts and w not in matched)
            if not matched and (not hints or (len(words)>1 and len(hints)<2)):
                continue
            if direct.keys() & MEDIA_DOMAINS and set(matched+hints) <= MEDIUM | {'静态'}:
                continue
            score = cue_score(matched)+2*len(hints)
            matched += hints
        result = recommendation(card_id('references/'+doc, title), score, bias)
        yield result['score'], dict(doc=doc, line=line, **result, section=title, matched=matched,
                                    decision=fields['判断'], boundary=fields['边界'],
                                    check=fields['验证'], evidence=fields['依据'])


def experience_hits(folder, phrase, *, tasks=None, clauses=()):
    tasks = plan(phrase) if tasks is None else tasks
    if not tasks:
        return
    sections, bias = list(_sections(folder)), preferences()
    yield from _best(tasks, lambda task: _experience(sections, task, bias), clauses)


def coverage(books,cards):
    total = covered = majority = count = deep_covered = 0
    for mod,sections in books.items():
        gaps = {str(i):title for i,title in sections.items() if (mod,i) not in cards}
        hits = len(sections)-len(gaps)
        if mod!='deep-systems':
            covered += hits
            total += len(sections)
            count += 1
            majority += hits*2>len(sections)
        else:
            deep_covered = hits
        yield dict(book=mod,covered=hits,sections=len(sections),percent=round(100*hits/len(sections),2),gaps=gaps)
    yield dict(book='total',projects=count,majority=majority,covered=covered,sections=total,
               percent=round(100*covered/total,2),deep_systems_covered=deep_covered,
                unit='项目手册二级标题数，含范围声明；深挖专题另计')


DOMAIN_WORDS = {t for aliases in DOMAINS.values() for t in aliases.split()}


def guide_hits(root, phrase, books, cards, mod, *, tasks=None, clauses=()):
    tasks = plan(phrase) if tasks is None else tasks
    if not tasks:
        return
    counts = Counter(t for variants in cards.values() for terms,*_ in variants for t in set(terms))
    rows = [r for r in catalog() if r['id'] == r['project']]
    bias, bodies = preferences(), {}
    yield from _best(tasks, lambda task: _guide(root, books, cards, mod, task, counts, rows, bias, bodies), clauses)


def _guide(root, books, cards, mod, task, counts, rows, bias, bodies):
    query = task.positive.casefold()
    creative = task.direct.keys() & MEDIA_DOMAINS
    words = set(re.findall('[a-z0-9_]+',query))
    pairs = {s[i:i+2] for s in re.findall('[一-鿿]+',query) for i in range(len(s)-1)}
    pairs.difference_update(GENERAL_CUES, '一个 一起 时候 可以 这个 那个 不能 不要 之后 继续 另一 出来 起来 做一 设计 制作 实现 添加 创建 个人 通过 现在'.split())
    projects = {r['id']:rank(r,query) for r in rows}
    passages = {}
    if len(pairs)>=2:
        if not bodies:
            for project, sections in books.items():
                if mod and mod != project:
                    continue
                lines = (root/'handbook'/f'{project}.md').read_text(encoding='utf8').splitlines()
                starts = list(sections)+[len(lines)+1]
                for start, end in zip(starts, starts[1:]):
                    bodies[project, start] = re.sub(r'`[^`]+`', '', ' '.join(lines[start:end-1]))
        for key, body in bodies.items():
            passages[key] = {p for p in pairs if p in body}
    frequency = Counter(p for found in passages.values() for p in found)
    for (project,line),variants in cards.items():
        if mod and mod!=project:
            continue
        title = books[project][line]
        for ordinal,(terms,decision,boundary,check) in enumerate(variants,1):
            matched = list(dict.fromkeys(t for t in terms if (t in words if t.isascii() else len(t)>1 and t in query)))
            # 创作中，题材名或媒介名不能单独证明某个玩法/接线案例适用。
            # 已指定项目则保留项目内查证；混合任务中明确的系统关系仍可独立入选。
            if creative and not mod and project not in words:
                keys = set(matched) - GENERAL_CUES
                if not any(t in title or t in decision for t in keys) or not system_evidence(matched):
                    continue
            # 标题中的连续词补足用语差异；不能靠项目热度推荐无关小节。
            spans = {s[i:i+n] for s in re.findall('[一-鿿]+',title) for n in (3,4) for i in range(len(s)-n+1)
                     if s[i:i+n] in query and s[i:i+n] not in matched}
            # 字对仅能补证：至少一个来自标注或小节标题，不能靠正文中碰巧跨词的两个字直接推荐。
            anchors = {p for p in pairs if p in title or any(p in t for t in terms)}
            overlap = anchors | {p for p in passages.get((project,line),()) if p in counts or p in DOMAIN_WORDS}
            support = sorted(p for p in overlap if frequency[p]<=len(passages)/10 and not any(p in t for t in matched))
            independent = any(abs(query.index(a)-query.index(b))>=2 for a in support for b in anchors if b in support)
            if not mod and project not in words and not (independent or system_evidence(matched) or
                    any(len(t) >= 4 and t in title for t in matched + list(spans))):
                continue
            if not matched and not spans and not independent:
                continue
            score = sum((4+min(6,len(t)))/(1+counts[t]/20) for t in independent_terms(matched)[:3])
            score += min(6,len(spans)*2)
            if independent:
                score += min(12,sum((6 if p in anchors else 3)/(1+frequency[p]/18) for p in support))
            # 项目路由只在经验内容已经相关时用于打破近似同分，不制造假阳性。
            score += min(1,projects.get(project,0)/20)
            result = recommendation(card_id(project, title, ordinal), score, bias)
            yield result['score'],dict(doc=f'community/handbook/{project}.md',line=line,section=title, **result,
                                       matched=list(dict.fromkeys(matched+sorted(spans)[:2]+(support[:4] if independent else []))),
                                       decision=decision,boundary=boundary,check=check)


def guide_clauses(phrase):
    """保留旧编号。仅将有效内容交给命中归属，否定项和其他平台上的同名对象不算命中。"""
    clauses = [s.strip() for s in re.split(r'[，,。！？!?；;\n]+', phrase) if s.strip()]
    sources = []
    if len(clauses) > 1:
        for i, clause in enumerate(clauses, 1):
            for scope in scoped_tasks(clause):
                if scope.positive and not scope.unrelated:
                    sources.append((i, scope.positive.casefold()))
    return clauses, sources


def select_guide(results, phrase, limit, *, coverage=None):
    clauses, sources = coverage if coverage is not None else guide_clauses(phrase)
    ranked = sorted(results,key=lambda item:-item[0])
    if len(clauses)<2 or not ranked:
        return ranked[:limit]
    pending = set(range(1,len(clauses)+1))
    selected = []
    remaining = []
    for score,hit in ranked:
        if 'clauses' not in hit:
            hit['clauses'] = sorted({i for i, text in sources if any(t.casefold() in text for t in hit['matched'])})
        if not selected or (not pending.isdisjoint(hit['clauses']) and score>=ranked[0][0]/3):
            selected.append((score,hit))
            pending.difference_update(hit['clauses'])
            if len(selected)==limit:
                break
        elif len(remaining)<limit:
            remaining.append((score,hit))
    selected.extend(remaining[:limit-len(selected)])
    for _,hit in selected:
        pending.difference_update(hit['clauses'])
    if pending:
        selected[0][1]['unmatched'] = [clauses[i-1] for i in sorted(pending)]
    return selected


def implementation_hits(root,books,results):
    grouped = {}
    for _,hit in results:
        if hit['doc'].startswith('community/handbook/'):
            grouped.setdefault(Path(hit['doc']).stem,[]).append(hit)
    if not grouped:
        return
    rows = [r for r in catalog() if 'warning' not in r]
    with closing(sqlite3.connect((root/'portable.sqlite').as_uri()+'?mode=ro',uri=True)) as files, \
         closing(sqlite3.connect((root/'calls.sqlite').as_uri()+'?mode=ro',uri=True)) as calls:
        for book,hits in grouped.items():
            text = (root/'handbook'/f'{book}.md').read_text(encoding='utf8')
            lines = text.splitlines()
            starts = list(books[book])+[len(lines)+1]
            ends = dict(zip(starts,starts[1:]))
            paths = {}
            blocks = {}
            for hit in hits:
                line = hit['line']
                body = '\n'.join(lines[line:ends[line]-1])
                deep = book=='deep-systems'
                header = body if deep else text[:500]
                candidates = [r for r in rows if r['mc']=='1.21.1' and (deep or r['id']==book) and r['sha'][:10] in header]
                hit['implementation'] = []
                if not candidates:
                    hit['gap'] = '未确认手册主提交'
                    continue
                row = min(candidates,key=lambda r:header.index(r['sha'][:10]))
                sha = row['sha']
                if any(r['sha']!=sha and r['sha'][:10] in body for r in rows if r['id']==row['id']) or '26.4' in hit['section']:
                    hit['gap'] = '跨快照章节，需逐条核对来源'
                    continue
                if sha not in paths:
                    if files.execute('select digest,scope from snapshots where sha=?',(sha,)).fetchone()!=(row['sha256'],row['scope']) or \
                       calls.execute('select digest from meta where sha=?',(sha,)).fetchone()!=(row['sha256'],):
                        raise ValueError('便携索引与手册提交不符：'+sha)
                    paths[sha] = {path:(fid,kind) for blob, in files.execute('select body from paths where sha=?',(sha,))
                                  for fid,path,kind,*_ in json.loads(zlib.decompress(blob)) if path.startswith(row['scope'])}
                pattern = r'`([^`\n]+?):(\d+)(?=[`,-])'
                if deep:
                    pattern = re.escape(sha+'.zip!')+r'[^/`]+/([^`\n]+?)#L(\d+)'
                for path,number in dict.fromkeys(re.findall(pattern,body)):
                    if path not in paths[sha]:
                        continue
                    fid,kind = paths[sha][path]
                    pos = int(number)
                    if pos<1:
                        continue
                    ref = dict(path=path,line=pos,kind=kind)
                    if kind=='code':
                        key = sha,fid//256
                        if key not in blocks:
                            blob = calls.execute('select body from sites where sha=? and block=?',key).fetchone()
                            blocks[key] = json.loads(zlib.decompress(blob[0])) if blob else []
                        methods = [entry for entry in blocks[key] if entry[0]==fid and entry[3]<=pos<=entry[4]]
                        if methods:
                            _,owner,name,start,end,sites,_ = min(methods,key=lambda x:x[4]-x[3])
                            ref.update(symbol=f'{owner}#{name}',start=start,end=end)
                            ref['calls'] = list(dict.fromkeys(s[1] for s in sites))
                    ref['url'] = permalink(row,ref)
                    hit['implementation'].append(ref)
                if hit['implementation']:
                    hit['snapshot'] = dict(mod=row['id'],mc=row['mc'],sha=sha[:12],status=row['status'])
                    hit['implementation'].sort(key=lambda ref:('symbol' not in ref,ref['kind']!='code'))
                else:
                    hit['gap'] = '无可核对的文件定位，请查原章'


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('phrase', nargs='?', default='', help='问题或关键词，多词用引号包在一起')
    ap.add_argument('-v','--version',required=True,choices=['1.21.1','26.4','topics','experience','guide','coverage'],
                    help='guide 综合检索，experience 跨项目经验，topics 专题，coverage 统计手册覆盖；1.21.1 查研究卡，26.4 查版本对照')
    ap.add_argument('-m','--mod',help='模组 ID，如 create。guide 中限查该手册；指定游戏版本时可单独按 ID 查')
    ap.add_argument('--focus',choices=['flow','extension','texture','model','animation','idea','test','sources','all'],
                    help='1.21.1 研究卡返回的字段，默认 flow 和 idea，all 展开整卡；26.4 仅接受 all')
    ap.add_argument('--limit',type=int,default=4,help='最多返回 1–44 条，默认 4；coverage 始终列出全部手册')
    ap.add_argument('--details',action='store_true',help='guide 展开全部章节定位、调用候选与永久链接')
    ap.add_argument('--json',action='store_true',help='每行一个 JSON 对象')
    a = ap.parse_args()
    if a.details and a.version!='guide':
        ap.error('--details 需要 -v guide；查其他模式时去掉 --details')
    if not 1 <= a.limit <= 44:
        ap.error(f'--limit 应为 1–44 的整数，收到 {a.limit}')
    if a.version in ('topics','experience') and (a.mod or a.focus):
        options = ' 和 '.join(k for k,v in [('-m',a.mod),('--focus',a.focus)] if v)
        ap.error(f'-v {a.version} 按检索词查询，去掉 {options}；例如 -v {a.version} "输出 堵塞"')
    if not a.phrase.strip() and a.version in ('guide','topics','experience'):
        ap.error(f'-v {a.version} 需要检索词，例如 "输出 堵塞"')
    if not (a.mod or a.phrase.strip() or a.version=='coverage'):
        ap.error(f'-v {a.version} 需要检索词或 -m <模组 ID>')
    if a.version=='26.4' and a.focus not in (None,'all'):
        ap.error(f'-v 26.4 返回版本对照，去掉 --focus {a.focus} 或改用 --focus all')
    root = Path(__file__).resolve().parents[1]/'references/community'
    if a.version in ('guide','coverage'):
        if a.version=='coverage' and (a.mod or a.phrase or a.focus):
            ap.error('用 -v coverage 统计全部手册，去掉检索词、-m 和 --focus')
        if a.focus:
            ap.error('-v guide 按问题检索，去掉 --focus；可用 -m <模组 ID> 限定手册')
        try:
            books,cards = system_cards(root)
        except (ValueError,OSError) as exc:
            ap.error(str(exc))
        if a.version=='coverage':
            for row in coverage(books,cards):
                print(json.dumps(row,ensure_ascii=False) if a.json else ' | '.join(f'{k}={v}' for k,v in row.items()))
            return
        tasks = plan(a.phrase)
        coverage_info = guide_clauses(a.phrase)
        results = list(guide_hits(root,a.phrase,books,cards,a.mod,tasks=tasks,clauses=coverage_info[1]))
        if not a.mod:
            general = sorted(experience_hits(root.parent/'experience',a.phrase,tasks=tasks,clauses=coverage_info[1]),key=lambda hit:-hit[0])
            results.extend(general)
    elif a.version in ('topics','experience'):
        results = list(topic_hits(root,a.phrase) if a.version=='topics' else experience_hits(root.parent/'experience',a.phrase))
    else:
        results = list(card_hits(root, a))
    if a.version=='guide':
        results = select_guide(results,a.phrase,a.limit,coverage=coverage_info)
        try:
            implementation_hits(root,books,results)
        except (ValueError,sqlite3.Error,OSError,zlib.error) as exc:
            ap.error(f'无法核对实现索引：{exc}')
        for _,hit in results:
            if not a.details and hit.get('implementation'):
                hit['implementation'] = [{k:v for k,v in hit['implementation'][0].items() if k not in ('url','calls')}]
    else:
        results = sorted(results,key=lambda item:-item[0])[:a.limit]
    for _,data in results:
        if a.json:
            print(json.dumps(data,ensure_ascii=False))
        else:
            print(' | '.join(f'{k}={v}' for k,v in data.items()))
    if not results:
        print('{"hits":0}' if a.json else '没有匹配的内容。可改用短关键词或查询源码图谱。')


def card_hits(root, a):
    rows = [r for r in catalog() if r['mc']==a.version]
    for card in studies(root,a.version):
        if a.mod and a.mod!=card['id']:
            continue
        row = next(r for r in rows if r['id']==card['id'] and r['sha'].startswith(card.get('sha','')))
        score = matches(a.phrase,row,card)
        if not score:
            continue
        data = dict(mod=row['id'],mc=row['mc'],status=row['status'])
        if 'comparison' in card:
            data.update(comparison=card['comparison'])
        else:
            data.update(sha=row['sha'][:12],topic=card['topic'])
            if a.focus=='all':
                data.update(card)
            elif a.focus:
                data[a.focus]=card[a.focus]
            else:
                data.update(flow=card['flow'],idea=card['idea'])
        yield score,data


if __name__=='__main__':
    main()
