from collections import defaultdict
import json
import os
from pathlib import Path
from statistics import mean
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


CASES = json.loads(Path(__file__).with_name('hook_quality.json').read_text(encoding='utf8'))


def evaluate():
    rows = []
    with TemporaryDirectory() as root, patch.dict(os.environ, MC_HOOK_CACHE=str(Path(root) / 'cache'), MC_HOOK_FEEDBACK=''):
        with patch.object(sys, 'path', [str(Path(__file__).resolve().parents[1] / 'scripts'), *sys.path]):
            from mc_hook import inject

            for number, case in enumerate(CASES, 1):
                debug = {}
                request = {'prompt': case['prompt'], 'host': 'test', 'cwd': root,
                           'session_id': f'quality-{number}'}
                if case['budget']:
                    request['budget'] = case['budget']
                text = inject(request, debug)
                selected = debug['selected']
                domains = {entry['domain'] for entry in selected[:5]}
                gold = set(case['domains'])
                implicit = set(case.get('implicit', []))
                injected = {entry['domain'] for entry in selected}
                forbidden = set(case['forbidden'])
                estimate = (len(text.encode('utf8')) + 2) // 3
                rows.append(dict(number=number, gold=gold, implicit=implicit, domains=domains,
                                  allowed=set(case['allowed']), expected=set(case['intents']),
                                 banned=injected if '*' in forbidden else injected & forbidden,
                                 tokens=debug.get('tokens', estimate), estimate=estimate, budget=case['budget'],
                                 length=len(text), selected=selected, intents=debug['intents'],
                                 duplicates=len(selected) - len({entry['summary'].strip() for entry in selected})))
    return rows


def exposure(rows):
    """仅汇总固定集上真实选中的卡；领域偏离是待复核信号，不是用户差评。"""
    by_id = defaultdict(list)
    for row in rows:
        for card in row['selected']:
            by_id[card['id']].append((row, card))
    for key, items in by_id.items():
        off_topic = [r['number'] for r,c in items if c['domain'] not in r['gold'] | r['allowed']]
        yield dict(id=key, title=items[0][1]['title'], count=len(items),
                   domains=sorted({c['domain'] for _,c in items}), off_topic=off_topic)


def report(rows):
    positives = [r for r in rows if r['gold']]
    negatives = [r for r in rows if not r['gold']]
    hits = sum(len(r['domains'] & r['gold']) for r in positives)
    predicted = sum(len(r['domains']) for r in positives)
    expected = sum(len(r['gold']) for r in positives)
    hidden_hits = sum(len(r['domains'] & r['implicit']) for r in positives)
    hidden = sum(len(r['implicit']) for r in positives)
    lengths = sorted(r['length'] for r in rows if r['length'])
    total = sum(len(r['selected']) for r in rows)
    duplicates = sum(r['duplicates'] for r in rows)
    extended = hits + sum(len(r['allowed'] & r['domains']) for r in positives)
    intents = sum(len(r['expected'] & set(r['intents'])) for r in positives)
    intent_count = sum(len(set(r['intents'])) for r in positives)
    intent_gold = sum(len(r['expected']) for r in positives)
    print(f'Precision@5 {hits}/{predicted} = {hits / max(1, predicted):.2%}; '
          f'Recall@5 {hits}/{expected} = {hits / expected:.2%}; '
          f'隐含 Recall@5 {hidden_hits}/{hidden} = {hidden_hits / hidden:.2%}')
    print(f'含允许扩展 Precision@5 {extended}/{predicted} = {extended / max(1, predicted):.2%}; '
          f'正例命中禁止域 {sum(bool(r["banned"]) for r in positives)}/{len(positives)}; '
          f'意图 Precision {intents}/{intent_count} = {intents / max(1, intent_count):.2%}; '
          f'Recall {intents}/{intent_gold} = {intents / intent_gold:.2%}')
    for budget in sorted({r['budget'] for r in rows}):
        counts = [r['estimate'] for r in rows if r['budget'] == budget]
        print(f'预算 {budget} 超限 {sum(n > budget for n in counts)}/{len(counts)} '
              f'mean={mean(counts):.1f} max={max(counts)}')
    print(f'正例未注入 {sum(not r["length"] for r in positives)}/{len(positives)}; '
          f'反例误触发 {sum(bool(r["length"]) for r in negatives)}/{len(negatives)}; '
          f'重复摘要 {duplicates}/{total} = {duplicates / max(1, total):.2%}')
    if lengths:
        print(f'非空注入 {len(lengths)} 次，字符数 mean={mean(lengths):.1f} '
              f'p95={lengths[(95 * len(lengths) - 1) // 100]} max={lengths[-1]}')
    repeated = [c for c in exposure(rows) if c['count'] > 1]
    for c in sorted(repeated, key=lambda c: (-len(c['off_topic']), -c['count'], c['id']))[:8]:
        print(f'复现 {c["id"]} {c["title"]} 次数={c["count"]} 领域={c["domains"]} 偏离题号={c["off_topic"]}')
    for r in rows:
        missing = r['gold'] - r['domains']
        extra = r['domains'] - r['gold']
        intent_diff = r['expected'] ^ set(r['intents'])
        if missing or extra or r['duplicates'] or r['banned'] or intent_diff or r['estimate'] > r['budget']:
            print(f'#{r["number"]} 缺失={sorted(missing)} 多出={sorted(extra)} '
                  f'隐含缺失={sorted(missing & r["implicit"])} 重复={r["duplicates"]} '
                  f'允许={sorted(r["allowed"])} 禁止={sorted(r["banned"])} '
                  f'字符={r["length"]} tokens={r["estimate"]}/{r["budget"]} '
                  f'预期意图={sorted(r["expected"])} 意图={r["intents"]}')


class HookQualityTests(unittest.TestCase):
    def test_exposure_distinguishes_frequent_from_unrelated(self):
        rows = [dict(number=i, gold={'storage'}, allowed={'sync'},
                     selected=[dict(id='k', title='同一条目', domain=d)])
                for i,d in enumerate(('storage', 'sync', 'model'), 1)]
        card, = exposure(rows)
        self.assertEqual(card['count'], 3)
        self.assertEqual(card['off_topic'], [3])

    def test_independent_cases(self):
        self.assertGreaterEqual(len(CASES), 60)
        self.assertEqual(len({case['prompt'].strip().casefold() for case in CASES}), len(CASES))
        self.assertGreaterEqual(sum(not c['domains'] for c in CASES), 10)
        self.assertGreaterEqual(sum(bool(c.get('implicit')) for c in CASES), 10)
        for case in CASES:
            self.assertTrue(set(case.get('implicit', [])) <= set(case['domains']), case)
            self.assertTrue(set(case['allowed']).isdisjoint(case['domains']), case)
            self.assertTrue(set(case['forbidden']).isdisjoint(case['domains'] + case['allowed']), case)
            self.assertEqual(bool(case['intents']), bool(case['domains']), case)
            self.assertIn(case['budget'], (300, 800, 1500) if case['domains'] else (0,))

    def test_actual_injection(self):
        rows = evaluate()
        self.assertTrue(any(r['implicit'] & r['domains'] for r in rows))
        self.assertTrue(any(not r['gold'] and not r['length'] for r in rows))
        for row in rows:
            with self.subTest(number=row['number']):
                self.assertEqual(row['tokens'], row['estimate'])
                self.assertFalse(row['duplicates'])
                self.assertTrue(row['length'] or not row['selected'])
                ids = [entry['id'] for entry in row['selected']]
                self.assertEqual(len(ids), len(set(ids)))


if __name__ == '__main__':
    report(evaluate())
