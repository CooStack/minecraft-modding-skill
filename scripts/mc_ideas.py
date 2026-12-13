"""按版本查询人工研究卡，或用 topics 检索跨版本专题与源码证据。"""
import argparse
import json
from pathlib import Path
import re

from mc_community import catalog, rank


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


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('phrase', nargs='?', default='')
    ap.add_argument('-v','--version',required=True,choices=['1.21.1','26.4','topics'],
                    help='topics 跨版本检索正文，结论适用范围见原文与固定提交')
    ap.add_argument('-m','--mod')
    ap.add_argument('--focus',choices=['flow','extension','texture','model','animation','idea','test','sources','all'])
    ap.add_argument('--limit',type=int,default=4)
    ap.add_argument('--json',action='store_true')
    a = ap.parse_args()
    if not (a.mod or a.phrase.strip()) or not 1 <= a.limit <= 44:
        ap.error('指定检索词或 -m，并将条数限制在 1 到 44')
    if a.version=='26.4' and a.focus not in (None,'all'):
        ap.error('26.4 仅提供版本对照，不能套用旧版专题')
    root = Path(__file__).resolve().parents[1]/'references/community'
    if a.version == 'topics':
        if a.mod or a.focus:
            ap.error('topics 用检索词查询跨版本正文，-m 和 --focus 仅用于研究卡')
        results = list(topic_hits(root, a.phrase))
    else:
        results = list(card_hits(root, a))
    for _,data in sorted(results,key=lambda item:-item[0])[:a.limit]:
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
