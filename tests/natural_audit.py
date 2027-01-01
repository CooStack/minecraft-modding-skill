"""手动采样 DSH 实际注入结果，供逐题审阅。例：python -B -X utf8 tests/natural_audit.py --output audit-after.json"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory


# 题号和分组只用于阅读报告；传给 Hook 的只有题面、宿主和工程目录。
CASES = {
    'beam': '做一把能持续放冰束的法杖。',
    'summon': '放下水晶召唤巨人，冰壳炸开巨人出现。',
    'slam': '新增一把蓄力后砸地的战锤。',
    'bow': '做一把右键发射火箭的弩。',
    'spin': '做一柄可以横扫的长刀，击中敌人造成伤害。',
    'cast_only': '只给法杖施法加粒子，别改动作。',
    'menu_only': '打开背包看看有几颗钻石。',
    'steady_use': '做一把长按引导的魔杖，全程稳持。',
    'lang': '只翻译蓄力战锤的物品名。',
    'remote': '服务器里别人看不到我投掷长矛的动作。',
    'command': '加个指令能查某个玩家上次回城的位置。',
    'potion': '喝下药水后水下呼吸三十秒，死亡后清掉。',
    'storage': '把这个背包丢地上再捡起来东西全没了。',
    'recipe_only': '给能发射火球的法杖加一个合成配方。',
    'compat': '没有安装联动模组时也要能正常进服。',
    'perf': '大量漏斗同时工作时每刻耗时太高。',
    'light': '挂在腰上的灯笼跑起来要跟着晃，停下后慢慢稳住。',
    'shell': '召唤碎开没有爆炸的冲击感，而且我希望使用粒子做爆炸效果。',
    'staff': '施法动画没有甩的感觉，感觉就是在平移。',
    'shield': '护盾破的时候，想让人看见碎晶从里面一下冲出来，烟晚一点散开。',
    'hammer': '长柄锤抡起来像整根往前送，改一下出手动作。',
    'steady': '法杖蓄力期间稳稳指着目标，手不能抖，持续照射时也别反复挥。',
    'damage': '只把爆炸伤害从 6 调到 8，动画和粒子都别动。',
    'cooldown': '施法冷却改成两秒，其他保持原样。',
    'boss': '冰原 Boss 二阶段举起双拳砸地，落下去太轻了，地上的冲击波也慢半拍。',
    'boss_ai': 'Boss 残血后优先追治疗者，脱战回满血。',
    'press': '让冲床真把铁片压平，压头抬到一半断电，通电接着走。',
    'press_data': '机器断电后保留加工进度，重进世界不要重复扣料。',
    'gears': '做个开闸机关，两个齿轮反着转，闸门到顶后停住。',
    'throw': '给石巨人做扔巨石的动作，石头离手时要能看出来是胳膊带出去的。',
    'throw_data': '雪球投掷距离加倍，别动第一人称动作。',
    'wing': '做只大鸟从地面起飞再滑翔，翅膀现在上下扇得像电风扇。',
    'water': '海蛇游动时让力从头传到尾，转弯别整条一起转。',
    'water_ai': '水里的鱼寻路总是卡在岸边，修一下。',
    'hover': '祭坛上的晶体缓缓上下浮动，到顶换向太硬了。',
    'walk': '这只鹿跑起来脚在地上打滑，帮我修走跑切换。',
    'hand': '弓拉满时副手离弦了，换成左撇子第三人称更明显。',
    'model': '用 Blockbench 做一只背着药箱的小獾，要有幼体。',
    'model_static': '只做静态展柜里的法杖模型，别做施法动画。',
    'texture': '这套盔甲肩膀的贴图糊了，接缝还串色，帮我修 UV。',
    'icon': '画个背包里一眼能认出来的铜镐图标。',
    'ui': '烤炉界面把玩家物品栏挡住了，能量条和进度条也看不清。',
    'vfx': '传送门边缘的雾要慢慢往里卷，别盖住门里的景物。',
    'shader': 'Iris 开光影后水面折射穿过墙了，帮我定位并验证。',
    'sound': '挥剑的音效听着像橡皮筋，想要短促一点的破风声。',
    'mixed': '加一把雷矛，蓄力甩出去，落地炸出电弧和碎石，声音跟命中对齐，联机别重复扣耐久。',
    'create': '做个我的世界模组，夜里会有萤火虫引路。',
    'registry': '新加的蓝莓派能用指令拿到，创造栏却找不到。',
    'recipe': '配方里的铜锭也要能用其他模组的，别一个个列。',
    'loot': '废弃矿井的箱子里偶尔能开到古钥匙。',
    'world': '在雪山上生成废弃瞭望塔，别悬空也别堵住村庄。',
    'inventory': '漏斗从机器侧面抽东西时会复制物品。',
    'network': '联机后进来的玩家看不到已经打开的闸门，重登才正常。',
    'side': '单机能玩，专用服务器启动报 NoClassDefFoundError: net/minecraft/client/Minecraft。',
    'mixin': 'Mixin 注入点升级后找不到了，帮我查目标方法签名。',
    'migration': '把这个模组从 1.21.1 NeoForge 移植到 26.4 Fabric。',
    'gradle': 'Gradle 构建模组时依赖解析失败，帮我查原因。',
    'api': '给其他模组提供一个查询机器剩余能量的 API。',
    'locale': '把物品名和提示文字补上简体中文翻译。',
    'test': '启动 runClient，在游戏里实际试一下新武器，录下来看看出手有没有卡顿。',
    'inspect': '打开我的世界，看看背包第一个格子里是什么。',
    'build': '在游戏里河边建座木桥，别碰岸边的房子。',
    'tooling': 'DSH 里 Blockbench MCP 工具列表为空，怎么重新加载插件？',
    'unrelated': '网页上的按钮动画太慢，改一下 CSS 过渡时间。',
}


def retrieval_digest(scripts):
    """入口兼容旧报告；另记会影响这条采样路径的全部代码和相对规则。"""
    paths = [scripts / name for name in ('mc_hook.py', 'mc_prompt_scope.py', 'mc_environment.py',
                                         'dsh/project-markers.json', 'dsh/task-contract.json')]
    paths.extend(p for p in (scripts / 'mc_recall').glob('*') if p.suffix in ('.py', '.json'))
    digest = hashlib.sha256()
    for path in sorted(paths):
        if path.is_file():
            digest.update(path.relative_to(scripts).as_posix().encode() + b'\0')
            digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skill-root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    root = args.skill_root.resolve()
    version = re.search(r'Skill version: `([^`]+)`', (root / 'SKILL.md').read_text(encoding='utf8'))
    rows = []
    with TemporaryDirectory() as temp:
        project = Path(temp) / 'mod'
        project.mkdir()
        (project / 'build.gradle').write_text("plugins { id 'fabric-loom' }\ndependencies { minecraft 'com.mojang:minecraft:1.21.1' }\n", encoding='utf8')
        os.environ.update(MC_HOOK_CACHE=str(Path(temp) / 'cache'), MC_HOOK_FEEDBACK='')
        sys.path.insert(0, str(root / 'scripts'))
        import mc_hook

        fixture = mc_hook.env.detect(str(project))
        if not fixture['minecraft'] or fixture['loaders'] != ['fabric'] or fixture['versions'] != ['1.21.1']:
            raise RuntimeError('测试工程未正确识别')

        for workspace, cwd in [('mod', str(project)), ('no_project', None)]:
            for name, prompt in CASES.items():
                trace = {}
                context = mc_hook.inject(dict(host='dsh', cwd=cwd, prompt=prompt), trace)
                environment = trace.get('environment', {})
                if workspace == 'mod' and environment and not environment['minecraft']:
                    raise RuntimeError('测试工程未被识别为 Minecraft 模组')
                rows.append(dict(workspace=workspace, case=name, prompt=prompt, context=context,
                                 environment_checked=bool(environment),
                                 **{key: trace.get(key) for key in ('direct', 'inferred', 'exclusions', 'selected', 'scope', 'tasks', 'budget', 'tokens', 'error')}))
    report = dict(version=version[1] if version else None, host='dsh', fixture={k: fixture[k] for k in ('minecraft','loaders','versions')},
                  hook_sha256=hashlib.sha256(Path(mc_hook.__file__).read_bytes()).hexdigest(),
                  retrieval_sha256=retrieval_digest(root / 'scripts'),
                  index_sha256=hashlib.sha256(mc_hook.INDEX.read_bytes()).hexdigest(), rows=rows)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    print(f"{len(rows)} 次采样，{sum(bool(r['error']) for r in rows)} 次异常。请逐题审阅实际注入内容。")


if __name__ == '__main__':
    main()
