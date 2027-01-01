from contextlib import closing
from pathlib import Path, PureWindowsPath
import re
import shutil
import sqlite3
import subprocess
import sys
import tomllib
import json
import zlib

import pytest

from scripts import mc_community


root = Path(__file__).resolve().parents[1]


def test_portable_indexes():
    for version in ('1.21.1', '26.4'):
        db = root / 'references' / ('minecraft-' + version) / 'atlas/atlas.sqlite'
        with closing(sqlite3.connect(db.as_uri() + '?mode=ro', uri=True)) as conn:
            source, = conn.execute('SELECT source FROM meta').fetchone()
            assert source == PureWindowsPath(source).name and source.endswith('.zip')


def test_community_snapshots():
    folder = root/'references/community'
    rows = json.loads((folder/'manifest.json').read_bytes())+json.loads((folder/'snapshots.json').read_bytes())
    expected = {r['sha'] for r in rows if 'warning' not in r}
    for name,table in [('portable','snapshots'),('calls','meta'),('art','meta'),('source-digests','sources')]:
        with closing(sqlite3.connect((folder/(name+'.sqlite')).as_uri()+'?mode=ro',uri=True)) as db:
            assert {row[0] for row in db.execute('select distinct sha from '+table)}==expected
            if name=='portable':
                for body, in db.execute('select body from paths'):
                    for _,path,*_ in json.loads(zlib.decompress(body)):
                        assert not path.startswith(('/',chr(92))) and not PureWindowsPath(path).drive
                        assert '..' not in path.split('/')
            if name=='art':
                for body, in db.execute('select content from art'):
                    for _,_,_,links,_ in json.loads(zlib.decompress(body)):
                        for _,ref,destination,ptr in links:
                            assert not ptr.endswith(('/relative_path','/path'))
                            assert not (PureWindowsPath(ref).anchor or PureWindowsPath(destination).anchor)
                            assert not ref.startswith(('file:','~')) and '..' not in ref.split('/')


def test_portable_query_ignores_broken_cache_pointer(tmp_path, monkeypatch, capsys):
    pointer = tmp_path / '.config/minecraft-modding-guide/community-cache.txt'
    pointer.parent.mkdir(parents=True)
    pointer.write_bytes(b'\xff\xfe')
    monkeypatch.delenv('MC_COMMUNITY_CACHE', raising=False)
    monkeypatch.setenv('HOME', str(tmp_path))
    monkeypatch.setenv('USERPROFILE', str(tmp_path))
    monkeypatch.setattr(mc_community, '__file__', str(tmp_path / 'scripts/mc_community.py'))
    monkeypatch.setattr(sys, 'argv', ['mc_community.py', 'symbol', 'AnimationController#triggerableAnim',
                                     '-m', 'geckolib', '-v', 'head', '--portable', '--json', '--limit', '1'])
    mc_community.main()
    assert json.loads(capsys.readouterr().out.splitlines()[0])['mod'] == 'geckolib'


def test_shareable_text():
    local = re.compile(r'(?<![\w])(?:[A-Za-z]:[\\/]|file:///|/(?:home|Users|mnt|opt|tmp|root)/)', re.I)
    files = [root / name for name in ('SKILL.md', 'README.md', 'AGENTS.md')]
    for folder in ['agents', 'scripts', 'assets', 'references', 'research/one-line-demo/src', 'research/one-line-demo/art']:
        files.extend(p for p in (root / folder).rglob('*') if p.is_file() and p.suffix not in ('.sqlite', '.pyc', '.ogg', '.png', '.jar'))
    for path in files:
        assert not local.search(path.read_text(encoding='utf8')), path.relative_to(root)


def test_skill_metadata():
    skill = (root / 'SKILL.md').read_text(encoding='utf8')
    activation = (root / 'agents/openai.yaml').read_text(encoding='utf8')
    match = re.search(r'^Skill version: `([^`]+)`\.', skill, re.M)
    assert match, '缺少 Skill 版本'
    version = match.group(1)
    package = json.loads((root/'packaging/guide/package.json').read_bytes())
    assert package['version'] == version
    assert f"name: {package['name']}\n" in skill and '$' + package['name'] in activation
    assert skill.count(f'我已知道这是一个MC项目 ({version})') == 1
    assert activation.count(f'我已知道这是一个MC项目 ({version})') == 1
    assert f'我已知道这是一个MC项目 ({version})' in (root/'README.md').read_text(encoding='utf8')
    for path in (root / 'SKILL.md', root / 'agents/openai.yaml'):
        assert not path.read_bytes().startswith(b'\xef\xbb\xbf'), path.relative_to(root)


def test_skill_entry_routes():
    entry = root / 'SKILL.md'
    text = entry.read_text(encoding='utf8')
    assert len(text.encode('utf8')) <= 10 * 1024
    exclusions, routes = text.split('## Outcome-driven task routing')
    assert '纯建模到此停止' in exclusions and 'pixel-art-no-reference.md' in exclusions
    assert '混合任务分阶段取全部适用项' in routes
    assert '## Verification Scope' in routes and '### Mandatory creative inventory inclusion' in routes
    assert {p.name for p in (root / 'references').glob('agent-*.md')} <= set(re.findall(r'references/(agent-[\w-]+\.md)', routes))
    for trigger, targets in [
        ('API、Yarn', ['agent-lookup-guide.md#精确查询']),
        ('玩法、交互', ['gameplay-review.md#按任务选择']),
        ('代码、资源、行为、契约', ['agent-reuse-impact.md']),
        ('临时文件', ['委派', '测试', '构建', 'agent-build-init.md']),
        ('Java/Kotlin', ['agent-declarations-docs.md', 'agent-kotlin-rules.md']),
        ('每个新增物品', ['#mandatory-creative-inventory-inclusion']),
        ('建模、UV', ['agent-art.md#模型与动作', '提供 Blockbench MCP 时必须', '未提供可用脚本']),
        ('容器 UI', ['agent-art.md#容器界面']),
        ('GUI 离线查询', ['#coostackminecraft-mcp', 'agent-client.md#实操']),
        ('模组需客户端验收', ['agent-client.md#启动测试端', '主动复用', '受管安装', '优先离屏', 'readyToRun=true', '独立授权', '无 MCP 仅必要或用户要求时测客户端']),
        ('必须充分验证本次改动', ['agent-development.md#按影响选择验证', '行为变化须实测']),
        ('新增或改变着色器输出', ['agent-render-rules.md#着色器效果测试', '必须实测', '玻璃、水、云']),
    ]:
        row = next(line for line in routes.splitlines() if trigger in line)
        assert all(target in row for target in targets), row


def test_resource_policy_reachable_before_use_and_at_handoff():
    refs = root / 'references'
    policy = 'agent-build-init.md'
    section = '协作与回收'
    activation = (root / 'agents/openai.yaml').read_text(encoding='utf8')
    assert f'references/{policy}「{section}」' in activation
    for name, start in [('agent-development.md', '#### 快速回归入口'),
                        ('agent-client.md', '## 启动测试端'),
                        ('delivery-review.md', '## 从需求到交付')]:
        portion = (refs / name).read_text(encoding='utf8').split(start, 1)[1].split('\n##', 1)[0]
        assert f']({policy}#{section})' in portion, name
    rules = (refs / policy).read_text(encoding='utf8').split(f'#### {section}\n')[1].split('\n#### ', 1)[0]
    for boundary in ('同一任务树', '跨会话', '冷热构建对照', '测试世界', '受管世界', '无人依赖'):
        assert boundary in rules


def test_architecture_and_review_reach_same_rules():
    refs = root / 'references'
    development = (refs / 'agent-development.md').read_text(encoding='utf8')
    decisions = (refs / 'agent-decisions.md').read_text(encoding='utf8')
    for text, heading in [(development, '### Project nature and architecture scope gate'),
                          (development, '## 行为验收'), (decisions, '## 12. Sub-agent reviews')]:
        section = text.split(heading, 1)[1].split('\n##', 1)[0]
        assert '](agent-reuse-impact.md#模块化与反硬编码)' in section, heading


def test_art_review_preserves_target_geometry():
    pixel = (root/'references/pixel-art.md').read_text(encoding='utf8')
    assert '不设转折数上限' in pixel and '用一两个有方向的大转折概括曲线' not in pixel
    art = (root/'references/agent-art.md').read_text(encoding='utf8')
    bb = (root/'references/blockbench-modeling.md').read_text(encoding='utf8')
    for text in (art, bb):
        assert 'model-audit.md#等效检查与独立渲染' in text
        assert '花瓣默认先画整朵花冠' not in text
    edges, flowers = bb.split('#### 边缘表达\n')[1].split('#### 花冠的分件判断\n')
    assert '花冠' not in edges and '按层或按瓣保留真实几何' in flowers.split('\n### ')[0]


def test_minecraft_mcp_is_external():
    tracked = subprocess.check_output(['git', 'ls-files', '--', 'assets/minecraft-mcp',
                                       ':(icase)assets/*.jar', ':(icase)scripts/*.jar',
                                       ':(icase)references/*.jar', ':(icase)agents/*.jar'], cwd=root)
    assert not tracked, tracked
    for file in ['SKILL.md', 'agents/openai.yaml', 'references/agent-client.md', 'references/minecraft-mcp-recovery.md',
                 'references/agent-integration-rules.md', 'references/minecraft-mcp-control.md']:
        text = (root / file).read_text(encoding='utf8')
        assert not any(s in text for s in ('assets/minecraft-mcp', 'minecraftMcpExpectedJar', '仅使用只读检查',
                                           '缺包、归属不明或需要写入时停下', '仅检测外部 Minecraft MCP')), file
    for lang in ('java', 'kt'):
        for stem in ('SmokeClientHarness', 'MinecraftShaderSmokeTest'):
            source = (root / f'assets/templates/{stem}.{lang}.template').read_text(encoding='utf8')
            assert 'attachVerified()' in source and 'attachOrLaunch' not in source and 'runClient' not in source


def test_verification_choices_follow_actual_impact():
    guide = (root / 'references/agent-development.md').read_text(encoding='utf8')
    scope = guide.split('### 按影响选择验证\n')[1].split('\n### ')[0]
    rows = {row.split()[1]: row for row in scope.splitlines() if row.startswith('| L')}
    for level, evidence in {
        'L0': ('显示名', '布局', '占位符'),
        'L1': ('等价重构', '编译', '调用方'),
        'L2': ('生产实现', '属性测试', '边界'),
        'L3': ('GameTest', '隔离服务端', '不启动图形客户端'),
        'L4': ('真实输入', '跨端同步', '不默认截图或录像'),
        'L5': ('取景策略', '逐关系验收'),
    }.items():
        assert all(part in rows[level] for part in evidence), rows[level]
    for term in ('等效方法', '不逐级执行', '注册 ID', '存档键', '序列化', '迁移',
                 'core.verify', '--check', '--category', '候选仅供查漏'):
        assert term in scope
    regression = guide.split('#### 快速回归入口\n')[1].split('\n### ')[0]
    for term in ('复用', '静态检查足够', '随项目保存', '原失败路径', 'ingame.prepare', 'ingame.run'):
        assert term in regression
    assert '必须在已加载本次改动的目标客户端' not in guide


def test_shader_verification_scope():
    for file in ['SKILL.md', 'agents/openai.yaml']:
        text = (root / file).read_text(encoding='utf8')
        assert '新增或改变着色器输出必须实测' in text and '能离屏就必须跑' not in text
        assert '无 MCP 仅必要或用户要求时测客户端' in text
        assert '未明确委托客户端测试' not in text and '未获明确委托不得启动' not in text
    client = (root / 'references/agent-client.md').read_text(encoding='utf8')
    assert '独立测试或服务端断言足够' in client and 'agent-render-rules.md#着色器效果测试' in client
    assert '不得切换到无 MCP 分支' in client
    rules = (root / 'references/agent-render-rules.md').read_text(encoding='utf8')
    for evidence in ['执行绘制并回读', '同条件对照', '没有效果证据不得宣称验收完成', '等效方法', '非交互测试']:
        assert evidence in rules


def test_spatial_review_routes():
    guide = 'spatial-composition.md'
    for entry in ['SKILL.md', 'references/agent-render-rules.md', 'references/vfx-review.md',
                  'references/shader-compatibility.md', 'assets/templates/shader-spatial-plan.md']:
        source = root / entry
        links = re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', source.read_text(encoding='utf8'))
        assert root / 'references' / guide in [(source.parent / link).resolve() for link in links], entry
    plan = (root/'assets/templates/shader-spatial-plan.md').read_text(encoding='utf8')
    rows = [line.split('|')[1].strip() for line in plan.splitlines() if line.startswith('|')]
    assert {'离屏画面', '实机夹具', '真实玩家触发', 'Iris 最终合成'} <= set(rows)
    assert {medium + side for medium in ('玻璃', '水', '云') for side in ('前景', '背景')} <= set(rows)


def test_skill_route_links():
    for source in [root / 'SKILL.md', *(root / 'references').glob('agent-*.md'),
                   root / 'references/gameplay-review.md', root / 'references/one-sentence.md', root / 'references/gui-palettes.md',
                   root / 'references/encounter-review.md', root / 'references/pixel-art.md',
                   root / 'references/sound-design.md', root / 'references/sound-review.md',
                   root / 'references/experience/gameplay.md', root / 'references/experience/media.md', root / 'references/experience/index.md',
                   root / 'references/minecraft-mcp-recovery.md', root / 'references/minecraft-mcp-control.md',
                   root / 'references/spatial-composition.md', root / 'references/shader-compatibility.md',
                   root / 'references/vfx-review.md', root / 'references/workflow.md',
                   root / 'references/visual-evidence.md', root / 'references/minecraft-mcp-evidence.md',
                   root / 'references/animation-authoring.md', root / 'references/entity-animation.md',
                   root / 'assets/templates/shader-spatial-plan.md']:
        text = source.read_text(encoding='utf8')
        for link in re.findall(r'\]\(((?!https?://)(?:[^()\s#]+\.md(?:#[^()\s]+)?|#[^()\s]+))\)', text):
            path, _, anchor = link.partition('#')
            target = (source.parent / path).resolve() if path else source
            assert target.is_relative_to(root) and target.is_file(), (source, link)
            if anchor:
                titles = re.findall(r'^#+ (.+)$', target.read_text(encoding='utf8'), re.M)
                assert anchor in {re.sub(r'[^\w -]', '', title.lower()).replace(' ', '-') for title in titles}, (source, link)


def test_gui_palette_reference():
    guide = (root/'references/gui-palettes.md').read_text(encoding='utf8')
    assert '](gui-palettes.png)' in guide
    assert (root/'references/gui-palettes.png').read_bytes().startswith(b'\x89PNG\r\n\x1a\n')
    roles = guide.split('## 角色色表')[1].split('\n## ')[0]
    rows = [line.split('|')[1:-1] for line in roles.splitlines() if line.startswith('|')]
    assert len(rows) > 3
    for name, *colors in rows[2:]:
        assert name.strip() in guide.split('## 角色色表')[0]
        assert len(colors) == len(rows[0])-1
        assert all(re.fullmatch(r'`#[0-9A-Fa-f]{6}`', c.strip()) for c in colors)


@pytest.mark.parametrize('suffix', ['.zip', '.zip.sha256'])
def test_build_preserves_existing_release_files(tmp_path, suffix):
    package = json.loads((root/'packaging/guide/package.json').read_bytes())
    version = package['version']
    existing = tmp_path / f'Minecraft-Modding-Guide-{version}{suffix}'
    existing.write_bytes(b'previous release')
    result = subprocess.run([sys.executable, '-B', '-X', 'utf8', root/'packaging/build.py', '--out', tmp_path],
                            capture_output=True, encoding='utf8')
    assert existing.read_bytes() == b'previous release'
    assert result.returncode != 0 and existing.name in result.stderr
    assert list(tmp_path.iterdir()) == [existing]


def test_dsh_skill_registration_without_hook(tmp_path):
    if not shutil.which('node'):
        pytest.skip('需要 Node.js 测试 DSH 插件')
    plugin = shutil.copytree(root/'packaging/guide', tmp_path/'向导')
    skill = plugin/'skills/minecraft-modding-guide'
    skill.mkdir(parents=True)
    shutil.copyfile(root/'SKILL.md', skill/'SKILL.md')
    shutil.copytree(root/'scripts/dsh', skill/'scripts/dsh')
    subprocess.run(['node', '--input-type=module', '-e', '''
        import assert from 'node:assert/strict'
        import { readFileSync } from 'node:fs'
        import { resolve } from 'node:path'
        import { apply, inject } from './index.js'
        assert.deepEqual(inject, ['skills', 'workingDirectory', 'tools'])
        const rows = []
        const hooks = {}
        let pixel = '偏写实', resolution = '48:100', enabled = true
        apply({workingDirectory: {host: () => null, get: () => process.cwd()},
               on: (name, fn) => { hooks[name] = fn }, skills: {register: value => {
            rows.push(value)
            return () => rows.pop()
        }}}, {pixelStyle: {get: () => pixel}, modelResolution: {get: () => resolution},
              reviewGateEnabled: {get: () => false}, modelResolutionEnabled: {get: () => enabled}})
        const update = hooks['loader/volatile-update']
        const run = async (text = '给 MC 生物模型重绘纹理') => {
            const messages = [{id:'q', source:{kind:'user'},content:[{type:'text',text}]}]
            const result = await hooks['agent/pre-step']({agent:{session:{id:'a',header:{}}}, messages, turn:1},
                async () => ({kind:'enter',messages}))
            return result.messages.slice(1).map(m=>m.content[0].text).join('')
        }
        assert.equal(await run('整理邮件'), '')
        assert.match(await run(), /硬锁定为 48x/)
        assert.match(await run('给 Minecraft 生物模型的身体纹理去饱和。'), /硬锁定为 48x/)
        assert.match(await run('把 MC 模型贴图上印着的代码字样擦掉。'), /硬锁定为 48x/)
        assert.equal(await run('修改 MC 模型贴图的引用路径'), '')
        assert.match(await run('把 MC 盔甲贴图的边缘柔和一点'), /硬锁定为 48x/)
        assert.equal(await run('看看 MC 模型贴图调色效果'), '')
        assert.equal(await run('MC 只给独立图标调色'), '')
        resolution = '24:75,32:25'
        assert.equal(rows.length, 1)
        const [row] = rows
        assert.equal(row.resourceBase.path, resolve('skills', row.name))
        assert.equal(row.path, resolve(row.resourceBase.path, 'SKILL.md'))
        assert.ok(readFileSync(row.path, 'utf8').includes(row.description))
        assert.ok(row.content.startsWith('# Minecraft-Modding-Guide'))
        assert.ok(row.content.includes('像素画画风=偏写实'))
        pixel = '自动'
        update()
        assert.match(await run(), /24x 75%、32x 25%/)
        enabled = false
        update()
        assert.equal(await run(), '')
        resolution = 'invalid'
        assert.equal(await run(), '')
        enabled = true
        assert.match(await run(), /配置无效/)
        assert.equal(await run('MC 绘制图标'), '')
        assert.equal(rows.length, 1)
        assert.ok(!rows[0].content.includes('像素画画风=偏写实'))
    '''], check=True, cwd=plugin)


def test_template(tmp_path):
    project = tmp_path / '新 工程'
    args = [sys.executable, '-B', '-X', 'utf8', str(root/'scripts/new_mod.py'), 'tea_house', '--name', '山间茶馆', '--out', project.name]
    subprocess.run(args, check=True, cwd=tmp_path)
    meta = project / 'src/main/resources/META-INF/neoforge.mods.toml'
    mod, = tomllib.loads(meta.read_text(encoding='utf8'))['mods']
    assert mod['modId'] == 'tea_house' and mod['displayName'] == '山间茶馆'
    main = project / 'src/main/java/dev/mod_tea_house/Main.java'
    assert '"tea_house"' in main.read_text(encoding='utf8')
    before = main.read_bytes()
    assert subprocess.run(args, cwd=tmp_path).returncode != 0
    assert main.read_bytes() == before
