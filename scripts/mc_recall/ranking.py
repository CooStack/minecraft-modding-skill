"""作用域准入、领域排序和跨委托的预算分配。数据库仅返回未打分的原始记录。"""
import re

from .scoring import cue_score, independent_terms, media_match, recommendation, system_evidence
from .terms import (ASSET_MECHANISMS, CHECK_TAGS, DOMAINS, MEDIA, MEDIA_DOMAINS, MEDIUM,
                    SCOPED, SCOPE_TAGS, TECHNICAL, matches)


def ranked_cards(index, task, scope, bias, refused):
    direct, inferred, excluded, intents = task.direct, task.inferred, task.negative, task.intents
    text = task.positive.casefold()
    ranked = []
    words = set(re.findall('[a-z0-9_]+', text))

    def eligible(card):
        summary = card['summary']
        reason = next((field for field in ('versions', 'loaders') if card[field] and
                       not set(card[field].split()) <= set(scope[field])), None)
        if not reason and (summary.startswith('查阅「') or '|' in summary or len(summary) < 18):
            reason = '缺少独立判断'
        # 分流卡已按正向委托筛选，边界说明会提及相邻范围（如被排除的玩家槽区）。
        if not reason and excluded and card.get('hints', '').partition(' ')[0] not in CHECK_TAGS and matches(summary.casefold(), {d: DOMAINS[d] for d in excluded}):
            reason = '用户排除'
        if reason and len(refused) < 40:
            refused.append([card['id'], reason])
        return not reason

    # 只读小型媒体词表，避免大类高频词的 SQL 截断或跨域候选吞掉专项卡。
    if direct.keys() & MEDIA_DOMAINS:
        for row in index.media():
            card = dict(row)
            hit = media_match(card.pop('hints').split(), text, words, direct)
            if not hit or not eligible(card):
                continue
            domain, matched, score = hit
            if domain not in direct:
                continue
            card.update(domain=domain, matched=matched, related=[], **recommendation(card['id'], score, bias))
            ranked.append(card)

    queries = {}
    covered = {card['domain'] for card in ranked}
    for domain in [*direct, *inferred]:
        if domain in ASSET_MECHANISMS or domain in MEDIA_DOMAINS and domain in covered:
            continue
        terms = ([DOMAINS[domain].split()[0]] if domain in SCOPED else
                 list(dict.fromkeys(direct.get(domain, []) + DOMAINS[domain].split()[:4]))[:8])
        queries[domain] = terms, set(direct.get(domain, ()))
    for domain, candidates in index.candidates(queries):
        best = []
        for row, hits in candidates:
            card = dict(row)
            if card['source'] == MEDIA or not eligible(card):
                continue
            summary = card['summary']
            key = card['id']
            declared = card.pop('hints').split()
            scenario = SCOPE_TAGS.get(declared[0]) if declared else None
            if scenario or domain in SCOPED:
                if scenario == domain and domain in direct:
                    cues = direct[domain]
                    card.update(domain=domain, matched=cues, related=[], **recommendation(key, cue_score(cues) + 9, bias))
                    best.append(card)
                continue
            body = (card['title'].split(' · ')[-1] + ' ' + summary.partition(' 边界：')[0]).casefold()
            exact = set(hits).intersection(direct.get(domain, ()))
            contextual = [t for d, cues in direct.items() if d != domain for t in cues
                          if t in declared or (not declared and not t.isascii() and t in body)]
            if card['source'].endswith('.tsv'):
                # 一个泛词不能把某个模组的制作或玩法案例当成通则。
                evidence = independent_terms(t for t in declared if (t in words if t.isascii() else t in text))
                if not system_evidence(evidence) or not exact.intersection(evidence):
                    continue
            if domain in MEDIA_DOMAINS and not (exact - MEDIUM or TECHNICAL.search(text) or 'diagnose' in intents):
                continue
            if declared:
                exact.intersection_update(declared)
                if not exact and not set(hits).intersection(declared):
                    continue
            else:
                # 普通文档没有手工适用条件。标题片段、文件总标题、跨域同名和联想词不能单独作证。
                focus = card['title'].split(' · ')[-1].casefold()
                body_words = set(re.findall('[a-z0-9_]+', body))
                exact = {t for t in exact if (t in body_words if t.isascii() else t in body)}
                if not exact or not (len(independent_terms(exact)) >= 2 or
                                     any(t in focus and len(t) >= 3 and t != 'api' for t in exact if t not in MEDIUM)):
                    continue
                if 'minecraft-mcp' in card['source'] and not re.search(r'\bmcp\b|实机|假玩家|测试端|客户端验收', text):
                    continue
                if (domain not in MEDIA_DOMAINS and not direct.keys() & MEDIA_DOMAINS and
                        re.search(r'art|model|animat|vfx|pixel', card['source'])):
                    continue
            score = (max(hits.values()) / 2 + card['priority'] / 2 + cue_score(exact)
                     + min(5, len(independent_terms(contextual)) * 2) + 2 * bool(card['versions'] or card['loaders']))
            if domain in inferred or not exact:
                score *= 0.6
            if not exact:
                # 没命中原词时只允许该领域明确的入口；排除偶然落在同义词列表尾部的旁支。
                if domain == 'api' or not set(DOMAINS[domain].split()[:2]).intersection(declared):
                    continue
            card.update(domain=domain, matched=sorted(exact), related=inferred.get(domain, []),
                        expanded=sorted(set(hits) - exact), **recommendation(key, score, bias))
            best.append(card)
        if any(c['matched'] for c in best):
            best = [c for c in best if c['matched']]
        ranked.extend(sorted(best, key=lambda c: (-c['score'], c['id']))[:3])
    return sorted(ranked, key=lambda c: (-c['score'], c['id']))


def combine(groups, *, multiple_scopes=False):
    """同一 ID 只占一次。先给独立委托各一次机会，再按证据与分数填余量。"""
    chosen, seen, ids = [], {}, set()
    first, others = [], []
    for group in groups:
        if group:
            first.append(group[0])
            others.extend(group[1:])
    order = lambda card: (-card['score'], card['id'])
    for card in [*sorted(first, key=order), *sorted(others, key=order)]:
        domain = card['domain']
        if multiple_scopes:
            domain = (domain, card['versions'], card['loaders'])
        if card['id'] in ids:
            continue
        # 同一个领域只有独立的需求证据才能再占一个位置，不用近义改写凑数。
        new = set(card['matched'])
        if domain in seen:
            prior = seen[domain]
            if not prior or not new - prior or not prior - new or len(independent_terms(new | prior)) <= len(independent_terms(prior)):
                continue
            new.update(prior)
        seen[domain] = new
        chosen.append(card)
        ids.add(card['id'])
    return chosen
