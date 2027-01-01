import json
from io import StringIO
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import mc_hook_manage


class HookManageTest(unittest.TestCase):
    def test_nearest_rank_percentiles(self):
        self.assertEqual(mc_hook_manage._distribution([1, 2, 3, 4]),
                         {'p50': 2, 'p95': 4, 'p99': 4})
        self.assertEqual(mc_hook_manage._percentile([], 95), None)

    def test_failed_all_preflight_never_applies_first_target(self):
        with patch.object(mc_hook_manage, '_preflight', side_effect=RuntimeError('DSH 不可用')), \
                patch('mc_codex.manage') as codex_apply:
            with self.assertRaisesRegex(RuntimeError, 'DSH 不可用'):
                mc_hook_manage._manage('install', 'all', None, True)
            codex_apply.assert_not_called()

    def test_codex_apply_and_uninstall_preserve_unowned_settings(self):
        with TemporaryDirectory(prefix='mc-hook-config-') as folder:
            project = Path(folder)
            config_path = project / '.codex' / 'hooks.json'
            config_path.parent.mkdir()
            config_path.write_text(json.dumps({'userPreference': {'keep': True},
                                               'hooks': {'OtherEvent': [{'hooks': []}]}}), encoding='utf8')
            with patch('mc_index.check', return_value=1):
                mc_hook_manage._manage('install', 'codex', project, True)
                installed = json.loads(config_path.read_text(encoding='utf8'))
                self.assertTrue(installed['userPreference']['keep'])
                self.assertIn('UserPromptSubmit', installed['hooks'])
                self.assertIn('OtherEvent', installed['hooks'])
                mc_hook_manage._manage('uninstall', 'codex', project, True)
            removed = json.loads(config_path.read_text(encoding='utf8'))
            self.assertEqual(removed['userPreference'], {'keep': True})
            self.assertEqual(removed['hooks'], {'OtherEvent': [{'hooks': []}]})

    def test_default_dry_run_and_explicit_dry_run_do_not_write(self):
        with patch.object(mc_hook_manage, '_manage', return_value=['预览']) as manage, \
                patch('sys.argv', ['mc_hook_manage.py', 'install', '--target', 'codex']):
            mc_hook_manage.main()
            self.assertFalse(manage.call_args.args[-1])
        with patch.object(mc_hook_manage, '_manage', return_value=['预览']) as manage, \
                patch('sys.argv', ['mc_hook_manage.py', 'install', '--target', 'codex', '--dry-run']):
            mc_hook_manage.main()
            self.assertFalse(manage.call_args.args[-1])

    def test_project_doctor_preserves_install_scope(self):
        import mc_codex
        with TemporaryDirectory(prefix='mc project ') as folder:
            with self.assertRaises(ValueError) as error:
                mc_codex.manage('doctor', folder, True)
            self.assertIn('install --target codex --root', str(error.exception))
            self.assertIn(str(Path(folder).resolve()), str(error.exception).split('--root')[-1])
            self.assertFalse((Path(folder) / '.codex').exists())

    def test_unsupported_dry_run_has_no_side_effects(self):
        for action, target in [('build-index', 'mc_index.build'), ('clear-cache', 'mc_hook_manage._clear_cache')]:
            with self.subTest(action=action), patch(target) as operation, patch('sys.stderr', new_callable=StringIO) as err, \
                    patch('sys.argv', ['mc_hook_manage.py', action, '--dry-run']):
                with self.assertRaises(SystemExit) as caught:
                    mc_hook_manage.main()
                self.assertEqual(caught.exception.code, 2)
                self.assertIn('不支持 --dry-run', err.getvalue())
                operation.assert_not_called()

    def test_explain_emits_context_and_explanation(self):
        import mc_hook

        def inject(request, debug):
            debug.update(selected=[], timings_ms={'total': 0.0})
            return '简明上下文'

        with patch('sys.argv', ['mc_hook_manage.py', 'explain', '--prompt', 'Minecraft 模组新增机器']), \
                patch('mc_hook.inject', side_effect=inject), patch('sys.stdout', new_callable=StringIO) as stdout:
            mc_hook_manage.main()
            value = json.loads(stdout.getvalue())
            self.assertIn('context', value)
            self.assertEqual(value['context'], '简明上下文')
            self.assertIn('debug', value)

    @unittest.skipUnless(shutil.which('node'), '需要 Node.js 执行真实 DSH 回调基准')
    def test_benchmark_runs_core_and_both_real_adapter_processes(self):
        result = mc_hook_manage.benchmark(iterations=2, process_iterations=1)
        self.assertEqual(result['iterations']['core'], 2)
        self.assertEqual(result['iterations']['codex_process'], 1)
        self.assertEqual(result['iterations']['dsh_callback_process'], 1)
        self.assertGreater(result['dsh_index_callback_plus_python_process']['mean_output_chars'], 0)
        self.assertIn('p50', result['core_in_process']['elapsed_ms'])
        self.assertIn('codex', result['independent_cold_start_ms'])
        self.assertIn('analysis', result['core_stage_timings_ms'])
        self.assertGreater(result['index_bytes'], 0)


if __name__ == '__main__':
    unittest.main()
