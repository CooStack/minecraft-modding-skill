"""按实际入口检查客户端决策表；不执行 MCP 操作、不模拟安装成功。"""
from pathlib import Path

import pytest


refs = Path(__file__).resolve().parents[1] / 'references'
client = (refs / 'agent-client.md').read_text(encoding='utf8').split('## 启动测试端\n')[1]
flow = (refs / 'minecraft-mcp-recovery.md').read_text(encoding='utf8').split('## 启动客户端\n')[1].split('\n## ')[0]
project, preview = flow.split('### 只读预览与授权恢复')
preview, launch = preview.split('### 启动一次')
launch, verify = launch.split('### 上线核验')


def check(text, *parts):
    for part in parts:
        assert part in text, (part, text)


def branch(section, condition):
    # 条件必须和处理方式在同一条决策中，不允许仅在文档别处提过某个词。
    rows = [line.split('|')[1:3] for line in section.splitlines() if line.startswith('|')]
    result, = [action for state, action in rows if condition in state]
    return result


def test_consultation_does_not_grant_game_access():
    check(client.strip().split('\n\n')[0], '仅咨询', '不安装、不启动、不配对、不操作游戏', '已有授权', '不等用户重复要求')
    check(client, '`offline` 表示服务已响应、游戏实例未连接，走有 MCP 分支',
          'minecraft-mcp-recovery.md#启动客户端', '不得切换到无 MCP 分支')


def test_offscreen_client_and_shader_are_independent_routes(monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(refs.parent / 'scripts'))
    monkeypatch.setenv('MC_HOOK_CACHE', 'off')
    from mc_hook import inject
    from mc_ideas import experience_hits

    prompt = 'Minecraft 用 MCP 启动离屏测试端，验收这个模组'
    for host in ('dsh', 'codex'):
        trace = {}
        inject(dict(prompt=prompt, cwd=str(tmp_path), host=host), trace)
        assert trace['selected'][0]['domain'] == 'client_setup'
        assert 'shader' not in trace['direct']
    hits = [row for _, row in experience_hits(refs/'experience', prompt)]
    assert any('minecraft-mcp-recovery.md#启动客户端' in h['evidence'] for h in hits)
    assert all('着色器' not in h['section'] for h in hits)
    for prompt, want in [('Minecraft 离屏渲染 GLSL 着色器', {'shader'}),
                         ('Fabric 运行 runClient，准备离屏环境', {'client_setup'}),
                         ('Minecraft runClient 编译依赖报错', set()),
                         ('Minecraft 测试端验收着色器效果', {'client_setup', 'shader'})]:
        trace = {}
        inject(dict(prompt=prompt, cwd=str(tmp_path), host='dsh'), trace)
        assert {c['domain'] for c in trace['selected']} & {'client_setup', 'shader'} == want


@pytest.mark.parametrize('loader,metadata', [('Fabric', 'fabric.mod.json'), ('NeoForge', 'neoforge.mods.toml')])
def test_module_and_dynamic_directory(loader, metadata):
    check(project, loader, metadata, '目标模块', '精确版本', 'runClient.workingDir', '子项目', 'MCP 项目根',
          'gradleRunDir', 'runDir', '目录越界', 'expectedProjectId', 'requiredMods', 'loadedMods')
    check(preview, 'request_mod(install=false)', '预览和后续安装', '实际目录', 'purpose="mod_test"', '两次均传 `offscreen=true`')


@pytest.mark.parametrize('condition,required', [
    ('已加载本次改动', ('复用', '#上线核验', '不另装、不另启')),
    ('指定实例离线', ('保持原目标', '不另起或回退')),
    ('在线却缺', ('零匹配时仍须核实原端连接状态', 'MCP 模组版本', '构建日志', '不另起')),
    ('已在启动', ('超时', '日志', '不重复启动')),
    ('已确认离线、未在启动且未指定实例', ('启动任务', '只读预览')),
])
def test_existing_target(condition, required):
    check(branch(project, condition), *required)


def test_missing_release_then_native_auto_install():
    check(preview, 'readyToRun=false', '只禁止立即启动', 'nextAction', 'missingItems', 'releaseRecovery', '重新只读预览')
    check(branch(preview, 'prepare_service_release'), '仅在获准维护 MCP', '可信仓库', '服务 Python',
          'scripts/prepare_release.py', 'python -m scripts.prepare_release <游戏版本> <加载器>', '成功后重新预览',
          '禁止执行任意回执命令', '历史 JAR', '伪造摘要')
    check(branch(preview, '`status=available` 且 `autoInstallRunClient=true`'), '无需再问', '本次预览的 `sha256`',
          'expectedSha256', 'install=true', 'automatic=true', '唯一 `actionId`')
    check(branch(preview, 'readyToRun=true'), '不重复安装', '#启动一次')


@pytest.mark.parametrize('condition,required', [
    ('自动授权关闭', ('只问该操作的权限', '固定摘要', '不冒充自动授权')),
    ('已有包需升级', ('受管包', '离线', 'autoUpgradeRunClient=true', 'expectedCurrentSha256',
                'currentSha256', 'expectedSha256', '首次安装授权不能用于升级')),
    ('回滚', ('单独', 'operation=rollback', '双摘要')),
    ('摘要缺失、冲突', ('不覆盖、不启动', '重新预览')),
    ('UNKNOWN', ('get_action_receipt', '不重放、不启动')),
])
def test_independent_write_guards(condition, required):
    check(branch(preview, condition), *required)


def test_old_service_and_visibility():
    check(preview, '用户明确要求可见', '旧服务无此参数时省略', '服务版本', '现有离屏配置', 'fakePlayer',
          '不会隐藏窗口', '不启动可见端', '不永久修改全局偏好')
    check(verify, 'backgroundClient=true', 'windowVisible=false', 'windowVisible=true', '停止实操', '不切换真人窗口')


def test_managed_queue_precedes_native_launch():
    dispatch = project.split('### 找到工程和原目标')[0]
    check(dispatch, '准备前', '独立子智能体', '不代跑', 'minecraft_mcp_test_prepare', '不得绕过队列',
          '`queued` 结束本轮等唤醒', '`pending` 直接续查', '仅传原 `prepareId`',
          '持有者', 'test_prepare({release:true})', '`task_stop` 仅停任务')
    assert launch.index('无统一调度') < launch.index('`runClient`')


def test_reuse_does_not_grant_creation_or_player_control():
    quick = next(line for line in project.splitlines() if 'quick:true' in line)
    check(quick, 'joinOnly:true', '缺档先停', '获准')
    control = (refs / 'minecraft-mcp-control.md').read_text(encoding='utf8')
    fallback = next(line for line in control.splitlines() if 'actorFallback' in line)
    check(fallback, '同一自启离屏端', '获准后操作并释放', '用户指定方式、玩家端和私人世界不自动切换')


def test_launch_once_verify_and_release():
    check(launch, 'readyToRun=true', '再次确认离线', '没有同目标启动任务', '系统 `gradle`', 'runClient',
          'testPlan.minecraftMcpBackground', '-PminecraftMcpBackground=<返回值>')
    check(verify, 'session_prepare(waitForClientMs=', 'requiredMods', '原实例', '不重发启动', '项目归属',
          'loadedMods', '权限', '真实触发路径', '截图或录像', '释放租约', '仅按授权关闭自己本次启动', '不关闭复用端')
