import json
from pathlib import Path
import subprocess
import sys
import unittest

from scripts import encounter_review


class EncounterReviewTests(unittest.TestCase):
    def setUp(self):
        guide = Path(encounter_review.__file__).resolve().parents[1] / 'references/encounter-review.md'
        self.example = guide.read_text(encoding='utf8').split('```json')[1].split('```')[0]
        self.rule = json.loads(self.example)

    def test_distance_windows_include_exact_edges(self):
        result = encounter_review.review(self.rule)
        self.assertEqual(result['issues'], [])
        self.assertEqual(result['cases']['2/timing'], [20, 20, 25, 26])
        self.assertEqual(result['cases']['6/timing'], [28, 28, 33, 34])
        self.assertEqual(result['cases']['12/timing'], [40, 40, 45, 46])
        self.assertEqual(result['sweep'], {'samples': 1101, 'failed_cm': []})

    def test_float_step_keeps_intermediate_rounding(self):
        rule = self.rule | dict(speed=0.7, lead=2, grace=0.1, distances=[2, 2.7, 6])
        decimal = encounter_review.review(rule)
        single = encounter_review.review(rule | {'precision': 'float_step'})
        self.assertEqual(decimal['cases']['2.7/timing'][1], 21)
        self.assertEqual(single['cases']['2.7/timing'][1], 22)
        self.assertEqual(single['precision'], 'float_step')
        for override in (dict(radius=1), dict(speed=1e-60), dict(fixed=[14, 22]), dict(precision='guess')):
            with self.subTest(override=override), self.assertRaises(ValueError):
                encounter_review.review(rule | dict(precision='float_step') | override)

    def test_skipped_window_and_missing_crossing(self):
        result = encounter_review.review(self.rule | dict(lead=0, grace=0, sweep_cm=[100, 102]))
        self.assertEqual(result['sweep']['failed_cm'], [101, 102])
        self.assertTrue(result['issues'])
        result = encounter_review.review(self.rule | dict(end=45))
        self.assertIsNone(result['cases']['12/timing'][-1])
        self.assertTrue(result['issues'])

    def test_both_orders_resolve_once_and_ally_can_rescue(self):
        cases = encounter_review.review(self.rule)['cases']
        self.assertEqual(cases['2/together'], [[20, 'p1', 'success'], [20, 'p2', 'resolved']])
        self.assertEqual(cases['2/swapped'], [[20, 'p2', 'success'], [20, 'p1', 'resolved']])
        self.assertEqual(cases['2/rescue'], [[19, 'p1', 'early'], [20, 'p2', 'success']])
        self.assertEqual(cases['split/rescue'], [[19, 'p1', 'early'], [40, 'p2', 'success']])
        self.assertEqual(cases['2/repeat'], [[19, 'p1', 'early'], [20, 'p1', 'cooldown'], [27, 'p1', 'late']])

    def test_delay_too_late_only_at_short_range(self):
        result = encounter_review.review(self.rule | dict(distances=[1, 6, 12]))
        self.assertEqual(result['issues'], ['1 格提示后延迟 4 刻已错过窗口'])
        self.assertEqual(result['cases']['1/delayed'], [[24, 'p1', 'late']])
        self.assertEqual(result['cases']['6/delayed'], [[32, 'p1', 'success']])

    def test_warning_keeps_early_attempt_but_action_cue_flags_it(self):
        rule = self.rule | dict(cue=20)
        action = encounter_review.review(rule)
        self.assertEqual(action['issues'], ['6 格提示后延迟 4 刻仍早于窗口', '12 格提示后延迟 4 刻仍早于窗口'])
        warning = encounter_review.review(rule | dict(cue_mode='warning'))
        self.assertEqual(warning['issues'], [])
        self.assertEqual(warning['cases'], action['cases'])
        self.assertEqual(warning['cases']['6/delayed'], [[24, 'p1', 'early']])
        self.assertEqual(warning['cases']['2/delayed'], [[24, 'p1', 'success']])
        late = encounter_review.review(rule | dict(cue_mode='warning', cue=22))
        self.assertEqual(late['issues'], ['2 格提示后延迟 4 刻已错过窗口'])
        with self.assertRaisesRegex(ValueError, 'cue_mode'):
            encounter_review.review(rule | dict(cue_mode='warn'))

    def test_fixed_action_accepts_both_window_edges(self):
        rule = {k: v for k, v in self.rule.items() if k not in ('lead', 'grace')}
        for cue in (12, 18):
            result = encounter_review.review(rule | dict(fixed=[16, 22], hold=3, cue=cue, cue_mode='action'))
            self.assertEqual(result['issues'], [])

    def test_fixed_window_rejects_distance_fields(self):
        with self.assertRaisesRegex(ValueError, 'fixed.*距离窗口参数 lead 和 grace'):
            encounter_review.review(self.rule | dict(fixed=[16, 22]))

    def test_fixed_window_closes_before_damage_and_attempt_stays_spent(self):
        rule = {k: v for k, v in self.rule.items() if k not in ('lead', 'grace')}
        rule.update(fixed=[16, 22], hold=3, advance=0.2, radius=1, once=True, cooldown=5)
        result = encounter_review.review(rule)
        self.assertEqual(result['issues'], [])
        self.assertEqual(result['cases']['2/timing'], [16, 16, 22, 23])
        self.assertEqual(result['cases']['12/timing'], [16, 16, 22, 42])
        self.assertEqual(result['cases']['2/repeat'], [[15, 'p1', 'early'], [16, 'p1', 'cooldown'], [20, 'p1', 'spent']])
        self.assertTrue(encounter_review.review(rule | dict(hold=0))['issues'])

    def test_lifecycle_is_idempotent_for_reload_and_reward(self):
        log = encounter_review.lifecycle()
        self.assertEqual(log[2], ['join:p2', 2, 'active', [], 0])
        self.assertEqual([row[3] for row in log[3:8]], [['p2']] * 5)
        self.assertEqual(log[12], ['hit:p1', 2, 'idle', ['p2'], 0])
        self.assertEqual(log[-1], ['death', 2, 'dead', ['p1'], 1])
        self.assertEqual([row for row in log if row[0] == 'reload'][-1][1:], [2, 'dead', ['p1'], 1])

    def test_detects_missing_extra_and_duplicate_settlement_in_records(self):
        records = encounter_review.review(self.rule)['cases']
        records['lifecycle'][-1][-1] += 1
        records['6/together'][1][2] = 'success'
        records['unknown'] = records.pop('12/timing')
        result = encounter_review.review(self.rule, records)
        self.assertEqual(result['issues'], ['缺记录 12/timing', '记录不符 6/together',
                                            '记录不符 lifecycle', '未知场景 unknown'])

    def test_invalid_inputs_rejected(self):
        for patch in (dict(release=True), dict(speed=float('nan')), dict(once=1), dict(distances=[1, 1, 3]),
                      dict(sweep_cm=[100, 10]), dict(delay=-1), dict(end=10001), dict(cooldwon=2)):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                encounter_review.review(self.rule | patch)

    def test_range_errors_identify_units(self):
        for patch, message in ((dict(speed=-1), 'speed.*格/刻'), (dict(radius=-1), 'radius.*格'),
                               (dict(end=-1), 'end.*10000.*刻'), (dict(sweep_cm=[0, 10001]), 'sweep_cm.*百分之一格')):
            with self.subTest(patch=patch), self.assertRaisesRegex(ValueError, message):
                encounter_review.review(self.rule | patch)

    def test_cli_runs_documented_example_without_site_packages(self):
        process = subprocess.run(
            [sys.executable, '-B', '-S', '-X', 'utf8', encounter_review.__file__, '-', '--json'],
            input=self.example, encoding='utf8', capture_output=True,
        )
        self.assertEqual(process.returncode, 0, process.stderr)
        data = json.loads(process.stdout)
        self.assertEqual(data['mode'], 'offline')
        self.assertFalse(data['compared'])


if __name__ == '__main__':
    unittest.main()
