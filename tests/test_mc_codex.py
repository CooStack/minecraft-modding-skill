import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import mc_codex


class CodexTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory(prefix='中文 codex ')
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.path = self.root / '.codex' / 'hooks.json'

    def test_project_merge_update_and_uninstall(self):
        self.path.parent.mkdir()
        other = {'type': 'command', 'command': 'python mc_codex.py'}
        initial = {'description': '保留', 'hooks': {'Stop': [], 'UserPromptSubmit': [{'hooks': [other]}]}}
        original = json.dumps(initial).encode()
        self.path.write_bytes(original)
        mc_codex.manage('install', self.root, False)
        backup, = self.path.parent.glob('*.bak')
        self.assertEqual(backup.read_bytes(), original)
        installed = self.path.read_bytes()
        mc_codex.manage('install', self.root, False)
        self.assertEqual(list(self.path.parent.glob('*.bak')), [backup])
        config = json.loads(installed)
        groups = config['hooks']['UserPromptSubmit']
        groups[1]['hooks'][0]['timeout'] = 1
        groups.append(groups[1])
        self.path.write_text(json.dumps(config), encoding='utf8')
        with self.assertRaises(ValueError):
            mc_codex.manage('doctor', self.root, False)
        mc_codex.manage('update', self.root, False)
        self.assertEqual(self.path.read_bytes(), installed)
        mc_codex.manage('uninstall', self.root, False)
        self.assertEqual(json.loads(self.path.read_bytes()), initial)

    def test_user_dry_run_and_failed_replace(self):
        folder = self.root / 'home'
        with patch.dict(os.environ, CODEX_HOME=str(folder)):
            mc_codex.manage('install', None, True)
            self.assertFalse(folder.exists())
            folder.mkdir()
            path = folder / 'hooks.json'
            path.write_bytes(b'{}')
            with patch.object(Path, 'replace', side_effect=PermissionError), self.assertRaises(PermissionError):
                mc_codex.manage('install', None, False)
            self.assertEqual(path.read_bytes(), b'{}')
            self.assertEqual(len(list(folder.iterdir())), 2)
            self.assertFalse(self.path.exists())

    def test_invalid_config_never_overwritten(self):
        self.path.parent.mkdir()
        for payload in (b'{', b'{"hooks":{},"hooks":{}}', b'{"hooks":{"UserPromptSubmit":{}}}'):
            self.path.write_bytes(payload)
            with self.assertRaises(ValueError):
                mc_codex.manage('install', self.root, False)
            self.assertEqual(self.path.read_bytes(), payload)
            self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    def test_registered_command_protocol(self):
        script = self.root / 'mc_codex.py'
        shutil.copyfile(mc_codex.__file__, script)
        (self.root / 'mc_hook.py').write_text(
            'import json\ndef inject(data):\n    return json.dumps(data) if data["prompt"] == "模组" else ""\n',
            encoding='utf8')
        with patch.object(mc_codex, '__file__', str(script)):
            mc_codex.manage('install', self.root, False)
            mc_codex.manage('doctor', self.root, False)
        handler = json.loads(self.path.read_bytes())['hooks']['UserPromptSubmit'][0]['hooks'][0]
        self.assertEqual(handler['type'], 'command')

        def submit(payload):
            command = (['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', handler['command']]
                       if os.name == 'nt' else ['/bin/sh', '-c', handler['command']])
            return subprocess.run(command, cwd=self.root, input=payload,
                                  capture_output=True, check=True, timeout=handler['timeout']).stdout

        event = dict(hook_event_name='UserPromptSubmit', session_id='s', cwd=str(self.root),
                     prompt='模组', turn_id='t', model='test', transcript_path=None, permission_mode='default')
        response = json.loads(submit(json.dumps(event, ensure_ascii=False).encode()))
        output = response['hookSpecificOutput']
        self.assertEqual(output['hookEventName'], 'UserPromptSubmit')
        self.assertEqual(json.loads(output['additionalContext']),
                         dict(prompt='模组', session_id='s', cwd=str(self.root), host='codex', reset=False))
        for changes in (dict(prompt='天气'), dict(hook_event_name='Stop'), dict(session_id=None)):
            self.assertEqual(submit(json.dumps(dict(event, **changes)).encode()), b'')
        self.assertEqual(submit(b'{'), b'')
