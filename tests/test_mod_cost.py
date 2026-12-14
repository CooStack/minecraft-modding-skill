from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import subprocess
import sys
import unittest

from scripts import mod_cost


def run(group, *calls, **fields):
    return dict(id=group, group=group, protocol='fixture', billing='fixture-unit', complete=True,
                skills='fixture', calls=list(calls)) | fields


class ModCostTests(unittest.TestCase):
    def test_documented_template_offline(self):
        guide = Path(mod_cost.__file__).resolve().parents[1] / 'references/mod-cost.md'
        template = guide.read_text(encoding='utf8').split('```json')[1].split('```')[0]
        result = subprocess.check_output([sys.executable, '-B', '-S', '-X', 'utf8', mod_cost.__file__,
                                          '-', '--json'], input=template, encoding='utf8')
        data = json.loads(result)
        self.assertIn('缺少对照组', data['warnings'])
        self.assertIsNone(data['runs'][0]['metrics']['tokens'])
        self.assertEqual(data['top'], {'tokens': None, 'fee': None})

    def test_stage_ranking_and_call_trace(self):
        a = run('A', dict(id='a', stage='检索', input=60, cached=40, output=10, agent='main',
                          fee=2, tool_chars=5000, ms=20),
                dict(id='b', stage='检索', input=10, cached=5, output=0, agent='worker',
                     fee=1, tool_chars=20, ms=15), wall_ms=25)
        b = run('B', dict(id='c', stage='代码', input=100, output=0, fee=1),
                dict(id='d', stage='验证', input=0, output=3, fee=9),
                dict(id='e', stage='动画', input=0, output=4, fee=2))
        data = mod_cost.compare([a, b])
        metrics = data['runs'][0]['metrics']
        self.assertEqual((metrics['tokens'], metrics['cached'], metrics['subcalls']), (80, 45, 1))
        self.assertEqual((metrics['tool_chars'], metrics['ms'], metrics['wall_ms']), (5020, 35, 25))
        self.assertEqual([(s['stage'], s['delta']) for s in data['top']['tokens']],
                         [('代码', -100), ('检索', 80), ('动画', -4)])
        self.assertEqual(data['top']['fee'][0]['stage'], '验证')
        self.assertEqual(data['summary']['fee']['delta'], -9)
        self.assertEqual(data['runs'][0]['calls'][1]['id'], 'b')

    def test_compact_trace_shows_largest_calls(self):
        calls = [dict(id=f'c{i}', stage='检索', input=i, output=0) for i in range(4)]
        output = StringIO()
        with redirect_stdout(output):
            mod_cost.show(mod_cost.compare([run('A', *calls), run('B', calls[0])]))
        self.assertIn('tokens 检索 +6', output.getvalue())
        self.assertIn('A/c3=3 A/c2=2 A/c1=1 …', output.getvalue())
        self.assertNotIn('A/c0=', output.getvalue())

    def test_missing_is_not_zero(self):
        call = dict(id='a', stage='设计', input=0, output=0, fee=0)
        a = run('A', call, dict(call, id='b', fee=None), missed=0, known=0)
        b = run('B', call)
        data = mod_cost.compare([a, b])
        self.assertIsNone(data['summary']['fee'])
        self.assertIsNone(data['runs'][0]['metrics']['miss_rate'])
        self.assertIsNone(data['top']['fee'])
        self.assertEqual(data['top']['tokens'], [])
        for variant in (dict(a, complete=False), dict(a, calls=[]), dict(a, calls=None),
                        dict(a, calls=[dict(call, output=None)])):
            self.assertIsNone(mod_cost.compare([variant, b])['summary']['tokens'])
        unassigned = mod_cost.compare([dict(a, calls=[dict(call, stage=None)]), b])
        self.assertIsNone(unassigned['top']['tokens'])
        self.assertEqual(unassigned['summary']['tokens']['delta'], 0)

    def test_control_and_price_boundaries(self):
        call = dict(id='c', stage='验证', input=2, output=1, fee=3)
        a = run('A', call)
        b = run('B', call, billing='other-unit')
        data = mod_cost.compare([a, b])
        self.assertIsNone(data['summary']['fee'])
        self.assertEqual(data['summary']['tokens']['delta'], 0)
        for protocol in (None, 'different'):
            self.assertIsNone(mod_cost.compare([a, dict(b, protocol=protocol)])['summary']['tokens'])

    def test_quality_medians_per_run(self):
        runs = [run('A', id=str(i), missed=i, known=10, recognized=2, trials=4, reworks=i) for i in (9, 0, 1)]
        runs.append(run('B', missed=1, known=2, recognized=3, trials=4, reworks=0))
        summary = mod_cost.compare(runs)['summary']
        self.assertEqual(summary['miss_rate']['A'], [0.1, 0, 0.9])
        self.assertEqual(summary['recognition']['delta'], -0.25)
        self.assertEqual(summary['reworks']['delta'], 1)

    def test_invalid_records(self):
        call = dict(id='c', input=1)
        for item in (run('A', call, call), run('A', dict(call, cached=2)), run('A', dict(call, fee=-1)),
                     run('A', dict(call, retries=2)), run('A', dict(call, output=True)),
                     run('A', missed=2, known=1), run('A', client=2)):
            with self.subTest(item=item), self.assertRaises(ValueError):
                mod_cost.compare([item])
