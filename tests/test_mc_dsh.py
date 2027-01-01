import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from scripts import mc_dsh


class DshTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory(prefix='dsh 适配 ')
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.skill_root = Path(mc_dsh.__file__).resolve().parents[1]
        scripts = self.root / 'scripts'
        scripts.mkdir()
        bundle = shutil.copytree(mc_dsh.BUNDLE, scripts / 'dsh')
        self.enterContext(patch.object(mc_dsh, 'BUNDLE', bundle))
        self.enterContext(patch.dict(os.environ, MC_DSH_PYTHON=sys.executable))
        self.hook = scripts / 'mc_hook.py'

    def test_profile_only_and_recovery_without_hook(self):
        for action in ('install', 'update', 'uninstall', 'doctor'):
            with self.assertRaisesRegex(ValueError, '项目级'):
                mc_dsh.manage(action, self.root, False)
        with self.assertRaisesRegex(FileNotFoundError, 'mc_hook'):
            mc_dsh.manage('doctor', None, False)
        self.assertIn('remove_bundle', mc_dsh.manage('uninstall', None, False))

    def test_bundle_and_manual_steps(self):
        self.hook.touch()
        bundle = mc_dsh.BUNDLE
        self.assertIn(mc_dsh.NAME, (bundle / 'cordis.patch.yml').read_text(encoding='utf8'))
        ElementTree.parse(bundle / 'icon.svg')
        package = json.loads((bundle / 'package.json').read_text(encoding='utf8'))
        self.assertIn('docs', package['files'])
        ElementTree.parse(bundle / 'docs' / 'preview.svg')
        for lang in ('zh', 'en'):
            locale = json.loads((bundle / 'locale' / f'{lang}.json').read_text(encoding='utf8'))
            meta = locale['meta']
            detail = (bundle / meta['detail']).read_text(encoding='utf8').strip()
            self.assertRegex(detail, r'^!\[.+\]\(preview\.svg\)$')
            self.assertRegex(meta['description'], r'(?i)(profile|配置档)')
            self.assertRegex(meta['description'], 'Python')
            self.assertTrue(meta['title'] and meta['description'])
        for action, tool in [('install', 'install_bundle'), ('update', 'set_plugin'), ('doctor', '未验证')]:
            result = mc_dsh.manage(action, None, False)
            self.assertIn(tool, result)
            self.assertIn(str(bundle), result)
            self.assertIn('dry-run', mc_dsh.manage(action, None, True))

    @unittest.skipUnless(shutil.which('node'), '需要 Node.js 测试 Host 插件')
    def test_pre_step_contract(self):
        shutil.copy2(self.skill_root / 'scripts' / 'mc_hook.py', self.hook)
        scripts = self.hook.parent
        shutil.copy2(self.skill_root / 'scripts' / 'mc_environment.py', scripts / 'mc_environment.py')
        shutil.copy2(self.skill_root / 'scripts' / 'mc_prompt_scope.py', scripts / 'mc_prompt_scope.py')
        shutil.copytree(self.skill_root / 'scripts/mc_recall', scripts / 'mc_recall',
                        ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copytree(self.skill_root / 'assets', self.root / 'assets')
        shutil.copytree(self.skill_root / 'references', self.root / 'references')
        project = self.root / 'Minecraft 项目'
        project.mkdir()
        script = self.root / 'dsh-event-test.mjs'
        script.write_text(f"""
const assert = (await import('node:assert/strict')).default
const {{ apply }} = await import('./scripts/dsh/index.js')
let listener, gate, remote = false, dispose
const session = {{ id: 'session', header: {{}} }}
const agent = {{ id: 'session', session }}
const directory = {json.dumps(str(project))}
const ctx = {{
  effect(setup) {{ dispose = setup() }},
  on(name, fn, options) {{
    if (name === 'agent/pre-step') {{ if (options?.prepend) listener = fn; else gate = fn }}
    else if (['agent/disposed','agent/turn-stopping','llm/stream','loader/volatile-update','tools/result'].includes(name)) return
    else assert.fail(`unexpected event: ${{name}}`)
  }},
  workingDirectory: {{
    get(value) {{ assert.equal(value, session); return directory }},
    host(value) {{ assert.equal(value, session); return remote ? {{ id: 'ssh', cwd: directory }} : undefined }},
  }},
}}
let pixel = '自动', resolution, enabled
apply(ctx, {{ pixelStyle: {{ get: () => pixel }}, modelResolution: {{ get: () => resolution }},
  modelResolutionEnabled: {{ get: () => enabled }} }})
const msg = text => ({{ id: `u-${{text}}`, source: {{ kind: 'user' }}, role: 'user', content: [{{ type: 'text', text }}] }})
let turn = 0
const density = async (text='Minecraft 制作模型贴图') => {{
  const messages = [msg(text)]
  const out = await gate({{agent,messages,turn:++turn}}, async () => ({{kind:'enter',messages}}))
  return out.messages.find(m=>m.source.kind==='minecraft-model-resolution')?.content[0].text ?? ''
}}
assert.match(await density(), /16x 80%、32x 10%、64x 7.5%、128x 2.5%/)
resolution = '24:100,32:5'
assert.match(await density(), /硬锁定为 24x/)
assert.doesNotMatch(await density(), /32x/)
enabled = false
assert.equal(await density(), '')
enabled = true
assert.match(await density(), /硬锁定为 24x/)
assert.equal(await density('给 MC 物品画一张独立图标'), '')
resolution = undefined
const run = async (message, decision = {{ kind: 'enter', messages: [message], startsRequestSeries: true }}, signal = new AbortController().signal) =>
  listener({{ agent, messages: [message], signal }}, async () => decision)
const first = msg('Minecraft NeoForge 1.21.1 机器存储物品，右键打开界面')
const source = kind => ({{ source: {{ kind }} }})
const skill = source('skill-catalog'), time = source('time-context')
const firstDecision = {{ kind: 'enter', messages: Object.freeze([first, skill, time]), startsRequestSeries: true }}
const out = await run(first, firstDecision)
assert.equal(out.startsRequestSeries, true)
assert.deepEqual(out.messages.map(m => m.source.kind), ['user','skill-catalog','minecraft-modding-knowledge','time-context'])
assert.equal(out.messages[0], first)
assert.equal(out.messages[2].source.form, 'recall')
assert.equal(out.messages[2].role, 'user')
assert.equal(await run(first, out), out)
assert.equal(first.content.length, 1)
assert.match(out.messages[2].content[0].text, /Minecraft Modding Knowledge/)
assert.match(out.messages[2].content[0].text, /references\\//)
assert.doesNotMatch(out.messages[2].content[0].text, /DSH 风格偏好/)
pixel = '偏写实'
for (const task of ['Minecraft 绘制物品图标贴图', 'Minecraft 绘制可平铺方块贴图']) {{
  assert.match((await run(msg(task))).messages[1].content[0].text, /像素画画风=偏写实/)
}}
pixel = '自动'
const nextPrompt = msg('Minecraft GeckoLib 给实体添加一个动画')
const next = await run(nextPrompt)
assert.equal(next.messages[0], nextPrompt)
assert.match(next.messages[1].content[0].text, /Minecraft Modding Knowledge/)
const asset = msg('Minecraft 陶罐开裂后等待，负重驮兽奔跑')
const assetRecall = (await run(asset)).messages[1].content[0].text
assert.match(assetRecall, /独立冻结/)
assert.match(assetRecall, /支撑足相对身体后移/)
const glide = msg('Blockbench 不要扑翼，只做滑翔')
assert.match((await run(glide)).messages[1].content[0].text, /固定翼滑翔/)
const server = msg('Minecraft 修复服务端跑步速度同步')
assert.doesNotMatch((await run(server)).messages[1].content[0].text, /支撑足相对身体后移/)
const pull = msg('Minecraft 修复游戏内牵引像平移，移动时抽搐')
assert.match((await run(pull)).messages[1].content[0].text, /力度独立核对。仅用户明确要求验证流畅性/)
const unrelated = msg('Python csv')
assert.deepEqual((await run(unrelated)).messages, [unrelated])
for (const task of ['优化 Minecraft Guide 的测试规则，游戏内验证按需要选', 'MC 仅补充着色器和动画的注释']) {{
  const narrow = msg(task)
  assert.deepEqual((await run(narrow)).messages, [narrow])
}}
assert.equal((await run(first, {{kind:'enter', messages:[skill,time]}})).messages.length, 2)
session.header.origin = 'subagent'
assert.equal(await run(first, firstDecision), firstDecision)
delete session.header.origin
const rejected = {{ kind: 'reject' }}
assert.equal(await run(first, rejected), rejected)
remote = true
assert.equal(await run(first, firstDecision), firstDecision)
remote = false
const cancelled = new AbortController()
cancelled.abort()
const cancelledMessage = msg('Minecraft GeckoLib 动画取消')
assert.deepEqual((await run(cancelledMessage, undefined, cancelled.signal)).messages, [cancelledMessage])
dispose()
assert.equal(await run(first, firstDecision), firstDecision)
""", encoding='utf8')
        env = os.environ.copy()
        env['MC_HOOK_CACHE'] = 'off'
        env['MC_DSH_PYTHON'] = sys.executable
        request = json.dumps({'prompt': 'Minecraft NeoForge 1.21.1 机器存储物品，右键打开界面',
                              'cwd': str(project), 'session_id': 'probe', 'host': 'dsh'}, ensure_ascii=False)
        probe = subprocess.run([sys.executable, '-X', 'utf8', str(self.hook)], cwd=self.root,
                               input=request, env=env, capture_output=True, text=True,
                               encoding='utf8', timeout=10)
        self.assertIn('Minecraft Modding Knowledge', probe.stdout, probe.stderr)
        result = subprocess.run([shutil.which('node'), str(script)], cwd=self.root, env=env,
                                capture_output=True, text=True, encoding='utf8', timeout=20)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == '__main__':
    unittest.main()
