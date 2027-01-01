import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import mc_hook
import mc_index


class HookTest(unittest.TestCase):
    def test_entity_overlay_diagnosis(self):
        for host in ('codex', 'dsh'):
            for query in ('原版正常但模组生物不显示', '冻住了只有粒子', '附加层没走', '换机位冰壳漂移',
                          '石化层跟着关节错位', '甲片上的护盾只有一种模型缺层', '实体覆盖层串姿',
                          '附加层缺失', 'HUD图标正常，实体身上冰壳不显示'):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt='MC ' + query), trace)
                self.assertIn('geckolib/entity-overlays.md', text, (host, query, trace))
            for query in ('护盾只在屏幕边缘显示受击方向', '只修物品栏附加层不显示', '冻住时只做粒子',
                          'GeckoLib 生物播放待机动画', '原版正常但模组生物不寻路',
                          '原版正常但模组生物没有掉落物', '只做冰壳消失的粒子'):
                text = mc_hook.inject(dict(host=host, prompt='MC ' + query), {})
                self.assertNotIn('geckolib/entity-overlays.md', text, (host, query))

    def test_in_game_motion_quality(self):
        for host in ('codex', 'dsh'):
            for phrase in ('修复牵引像平移，触手移动时抽搐', '修复收绳时的插值回跳', '验收起重臂猛拉吊篮',
                           '修好游戏内重锤挥击动画，打击感太软', '修复游戏内移动动画抖动并补音效', '游戏内牵引动画需要有传力感'):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt='MC ' + phrase), trace)
                self.assertIn('力度独立核对', text, (host, phrase, trace))
                self.assertIn('仅用户明确要求验证流畅性', text, (host, phrase, trace))
            for phrase in ('静态展品', '输送带按设计恒速移动', '只改猛拉技能的伤害判定', '只改冲击动作的贴图'):
                trace = {}
                mc_hook.inject(dict(host=host, prompt='MC ' + phrase), trace)
                self.assertNotIn('motion_review', trace['direct'], phrase)

    def test_entity_animation_sampling(self):
        for host in ('codex', 'dsh'):
            for phrase in ('高帧率下实体动画抽搐', '岩羊走路，帧率越高越抖', '怪物在144 FPS时转身一卡一卡',
                           '机器人的骨骼一抽一抽', '网络抖动时实体动画回跳', '飞龙飞行时翅膀一抽一抽',
                           '实体动画，帧率越高，抽搐越明显', '矿车过弯一顿一顿'):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt='MC ' + phrase), trace)
                self.assertIn('motion_review', trace['direct'], phrase)
                self.assertIn('references/entity-animation.md', text, phrase)
            for phrase in ('实体播放动画时帧率抖动', '人物移动时网络抖动', '走路时镜头抖动', '只改转向动画的图标',
                           '实体转身时镜头剧烈抖动', '实体移动时 FPS 频繁卡顿'):
                trace = {}
                mc_hook.inject(dict(host=host, prompt='MC ' + phrase), trace)
                self.assertNotIn('motion_review', trace['direct'], phrase)

    def test_implicit_action_routes(self):
        for host in ('dsh', 'codex'):
            def selected(prompt):
                trace = {}
                mc_hook.inject(dict(host=host, prompt='MC ' + prompt), trace)
                self.assertFalse(trace.get('error'))
                return {c['domain'] for c in trace['selected']}

            for prompt in ('做一把能持续放冰束的法杖', '新增一把能够横扫的长刀',
                           '做个甩手臂施法动作，要有力量感',
                           '只改法杖挥击动画和贴图。', '只做战锤砸地动作和音效。',
                           '做一把蓄力后砸地造成伤害的战锤', '做一把蓄力后砸地的战锤，附上贴图',
                           '做一把蓄力后砸地的战锤，加点粒子'):
                self.assertTrue({'held_motion', 'vfx_timing'} <= selected(prompt), prompt)
            self.assertIn('固定握姿随臂', mc_hook.inject(dict(host=host, prompt='MC 新增一把能够横扫的长刀'), {}))
            for prompt in ('放下水晶召唤巨人，冰壳炸开巨人出现', '护盾碎开，碎屑向外冲出'):
                self.assertTrue({'particle', 'vfx_timing'} <= selected(prompt), prompt)
            for prompt in ('只改法杖施法动画的贴图', '法杖甩动动画只改声音', '长枪挥击动作只改配方', '给法杖施法做特效'):
                self.assertFalse({'held_motion', 'vfx_timing'} & selected(prompt), prompt)
            self.assertNotIn('particle', selected('只用模型动画表现冰壳破裂，禁止粒子'))
            self.assertNotIn('held_motion', selected('让骷髅挥动长枪攻击玩家'))
            self.assertNotIn('held_motion', selected('裸手甩臂施法动作'))
            for prompt in ('挥舞剑', '挥舞镰刀', '挥舞锄头', '做个挥剑动作', '玩家扔石头', '做一个投掷动作',
                           '给玩家做拔刀动作', '做一把能自动射击的步枪', '做一把投掷长矛，离手后沿弹道飞行',
                           '做一条能抽打敌人的鞭子', '做一把右键开火的步枪', '用斧头劈柴', '给锄头做翻地动作'):
                self.assertIn('held_motion', selected(prompt), prompt)
            for prompt in ('只做步枪射击时的枪机动画', '只改锄头翻地的冷却', '做个自动炮台开火动画',
                           '只做飞行中的回旋镖投掷动画', '投掷物离手后按抛物线飞行', '只做鞭子图标', '骷髅举枪射击动作'):
                self.assertNotIn('held_motion', selected(prompt), prompt)
            self.assertNotIn('vfx_timing', selected('做一把长按引导的魔杖，全程稳持'))
            self.assertFalse({'model', 'asset_review'} & selected('Gradle 构建模组时依赖解析失败'))

    @classmethod
    def setUpClass(cls):
        mc_index.check()

    def run_prompt(self, prompt, **request):
        with TemporaryDirectory() as cache, patch.dict(os.environ, MC_HOOK_CACHE=cache):
            trace = {}
            text = mc_hook.inject(dict(prompt=prompt, host='test', session_id='session-1', **request), trace)
            return text, trace

    def test_negative_and_unrelated_work_are_empty(self):
        for prompt in ('Write a CSV parser in Python.', '调整项目 README 的排版。', '', '   '):
            text, trace = self.run_prompt(prompt)
            self.assertEqual(text, '')
            self.assertEqual(trace['selected'], [])

    def test_dsh_distinguishes_tools_from_development(self):
        with patch.object(mc_hook.env, 'detect', return_value=dict(minecraft=True, versions=[], loaders=[])):
            for prompt in ('排查 DSH 插件 BlockbenchMCP 按需工具注册与模型切换错误',
                           '修改 Minecraft modding skill 的上下文注入', '优化数据库缓存和网络同步',
                           'Blockbench MCP 的 API 为什么加载失败？'):
                self.assertFalse(mc_hook.inject(dict(prompt=prompt, cwd=str(ROOT), host='dsh')), prompt)
            for prompt in ('给机器添加存储和界面', '用 BlockbenchMCP 制作 Minecraft 熔炉模型和纹理'):
                self.assertTrue(mc_hook.inject(dict(prompt=prompt, cwd=str(ROOT), host='dsh')), prompt)

    def test_gameplay_checks_follow_the_affected_result(self):
        cases = [
            ('骑上坐骑弹教程', '望远镜初次使用总弹字', '只改望远镜的提示音', '主动查阅'),
            ('骑乘挥拳打不到人', '弩炮切换攻击后误挥', '只改挥拳的声音', '判定体'),
            ('矿脉生成高度超限', '珊瑚礁自然生成频率正常但实产很低', '只改粒子生成频率', '最终方块量'),
            ('投掷动作离手停一帧', '花盆脱手后突然跳位', '只改花盆的掉落表', '跨界速度'),
            ('原版方块重复加入创造栏', '同纹但独立共存的雕花门，怎么注册到创造栏', '只改门的音效', '同纹异形保留造型'),
            ('复制配方需要先拿到原件', '图纸复制配方要保留模板', '只改图纸的模型', '绕过首次获取'),
        ]
        with patch.object(mc_hook.env, 'detect', return_value=dict(minecraft=True, versions=[], loaders=[])):
            for original, transfer, adjacent, check in cases:
                for example in (original, transfer, adjacent):
                    for prompt in (example, 'Minecraft ' + example):
                        result = mc_hook.inject(dict(prompt=prompt, cwd=str(ROOT), host='dsh'))
                        self.assertEqual(check in result, example != adjacent, (prompt, result))

    def test_player_feedback_uses_the_same_scope_in_both_hosts(self):
        cases = [
            ('首次受阻', ('木梯旁的台阶下不去', '驮兽走过桥洞总被卡住', '玩家进门洞撞头', '实测走廊卡头，只改提示文案'),
             ('只换楼梯贴图', '楼梯，容器菜单卡住', '只做走廊通行音效', '只改隧道卡头的提示音', '上台阶卡头，只换贴图', '走廊卡头，只改提示文案')),
            ('按最终邻居', ('塔楼护栏只剩立柱', '玻璃板转角连不上', '玻璃板，转角没连上'),
             ('画栅栏断开的图标', '护栏旁的客户端断线', '修复护栏旁玩家断开连接后崩溃')),
            ('最长空段', ('山腹有长直洞壁上下对齐', '岩洞出现重复轮廓'), ('搭建竖井', '洞穴里做垂直光柱特效')),
            ('同速晚变向', ('持续走位就能躲过俯冲', '箭矢穿过目标不命中', '修复箭矢穿过目标有命中特效却不扣血', '守卫冲锋，穿过目标没有造成伤害'),
             ('只改俯冲预判动画', '修改冲撞伤害数值', '只改高速冲锋穿过目标时造成的伤害')),
            ('固定时间换视角', ('上下两层转盘物品公转', '货物没有跟着输送带移动', '货架物品只显示了首件', '修复转盘上物品贴图正常但公转位置漂移'),
             ('只做货架物品总数的汇总显示', '传送带的物品过滤条件', '物品展示柜的贴图', '物品栏槽位只显示物品数量', '只改转盘展示物品的材质')),
            ('累计加工', ('结果槽只取走一部分', '自动提取后多发经验', '快捷转移时，经验会重复发'),
             ('只改领取奖励的音效', '修改经验条颜色', '只改领取结算的音效', '只改任务领取奖励的冷却时间')),
            ('同版同视图', ('工具图标', '只画锤子的手持图', '图标 工具 剪影 原版'),
             ('工具提示的图标', '工具图标只换色', '禁止外部参照，画个镐子图标', '不得使用任何外部参考，画个镐子图标')),
            ('派生条目可解析', ('原版工具纹理换色', '沿用原版物品图层再换色', '原版铁镐只换材质', '原版铁镐图标只换颜色'),
             ('原创铃铛图标', '自制徽章图标只换色', '原版生物纹理换色', '从零原创带染色宝石的原版风格剑图标')),
            ('单体长度', ('矿洞的冰锥太多了，砍掉一半', '林下藤蔓太密，减少一半'),
             ('减少矿洞冰锥攻击特效的密度', '地下玩家放的冰锥太多', '矿洞中怪物太多')),
            ('局部最大坡坎', ('高原坡太陡，改成缓坡', '丘陵缓升到台地'), ('只改高原配色', '模型肩部太陡')),
            ('可达战斗净面积', ('试炼 刷怪笼 探索 宝箱', '竞技场里没有空间躲避', '刷怪笼不出怪', '宝箱打不开', '修复地牢宝箱打不开并更新音效', '地牢，没空间躲避'),
             ('只画地牢宝箱图标', '只调宝箱奖励概率', '只改刷怪笼翻译', '只修试炼宝箱的奖励表路径', '只改地牢宝箱的开箱声音')),
            ('起点命中率', ('地形 自然生成 分布 取样', '没有看到我要的超高山地形', '从出生点走了很远也找不到峡谷', '峡谷，出生点附近看不见'),
             ('修改地形着色器采样', '只调矿脉生成高度', '修复怪物自然生成频率', '找不到结构文件')),
            ('共用声源', ('音效又变成弹橡皮筋了', '齿轮声又变成电子音了', '风声，像发动机', '音效 弹橡皮筋'),
             ('设计一套电子音提示音', '只改发动机音效的字幕', '给投石器做个弹橡皮筋的音效')),
        ]
        with patch.object(mc_hook.env, 'detect', return_value=dict(minecraft=True, versions=[], loaders=[])):
            for check, positive, negative in cases:
                for example in (*positive, *negative):
                    for request in (dict(host='codex', prompt='Minecraft ' + example),
                                    dict(host='dsh', prompt=example, cwd=str(ROOT))):
                        trace = {}
                        result = mc_hook.inject(request, trace)
                        self.assertNotIn('error', trace)
                        self.assertEqual(check in result, example in positive, (example, request, result))

    def test_generation_rate_needs_a_world_feature(self):
        for text in ('只改萤火虫粒子，降低生成频率', '调整法术拖尾的生成密度', '降低爆炸烟尘的生成频率', '调整僵尸自然生成频率',
                     '森林中僵尸自然生成频率太高', '村庄位于森林群系，降低僵尸生成频率'):
            result = mc_hook.inject(dict(prompt='Minecraft ' + text, host='dsh'))
            self.assertNotIn('最终方块量', result, text)
        result = mc_hook.inject(dict(prompt='Minecraft 调整珊瑚礁自然生成频率和鱼类实体数量', host='dsh'))
        self.assertIn('最终方块量', result)

    def test_creative_inventory_does_not_imply_a_charged_sample(self):
        for prompt, charged in [('如何把长凳注册到创造栏', False), ('给机器的创造栏增加满电样品', True)]:
            result = mc_hook.inject(dict(prompt='Minecraft ' + prompt, host='dsh'))
            self.assertEqual('预充能' in result, charged, result)

    def test_player_inventory_ui_protects_visible_player_regions(self):
        for prompt, expected in [
            ('MC 容器UI 设计审查：终端的玩家背包、快捷栏改成了深色风格，材质包会跟随吗', True),
            ('Minecraft 给炼金台做一个界面，右边显示玩家物品栏和快捷栏，左边是配方', True),
            ('Minecraft 交易菜单只显示快捷栏供玩家取物', True),
            ('Minecraft 交易菜单隐藏背包槽位，只显示玩家快捷栏供取物', True),
            ('MC 炼金台界面展示玩家背包，也优化 HUD 的能量计', True),
            ('MC 炼金台界面展示玩家背包并优化 HUD 能量计', True),
            ('MC 交易界面展示背包区和剩余容量', True),
            ('MC 容器界面显示玩家背包的槽位和物品数量', True),
            ('Minecraft 设计玩家背包界面贴图', True),
            ('Minecraft design a container screen with the player inventory', True),
            ('MC 更换 HUD 快捷栏底板', True),
            ('MC 改造玩家物品栏', True),
            ('Minecraft change hotbar texture', True),
            ('MC 行旅日志界面显示玩家的护甲槽', True),
            ('MC 图鉴中展示只读的玩家副手槽', True),
            ('MC 制作一个仓库物品栏界面', False),
            ('MC 设计坐骑装备槽界面', False),
            ('MC 教程书页脚只显示玩家背包里铜锭的总数', False),
            ('Minecraft 给炼金台做一个界面，右边只显示配方预览和材料图标', False),
            ('Minecraft 容器界面不包含玩家背包，只画机器槽位', False),
            ('MC 在容器界面里显示玩家背包中材料总数，不显示实际槽位', False),
            ('MC 在容器界面里只显示玩家背包中材料总数', False),
            ('MC 交易菜单只显示玩家库存总数', False),
            ('MC 交易菜单只显示玩家背包剩余空间', False),
            ('MC 做一个容器 UI，隐藏玩家库存，只显示机器物品栏', False),
            ('MC 在容器界面隐藏玩家背包槽位', False),
            ('MC 给 HUD 加个快捷栏 UI 计时器', False),
            ('Minecraft 服务端玩家背包和容器之间转移物品时数量不对', False),
        ]:
            with self.subTest(prompt=prompt):
                text, trace = self.run_prompt(prompt)
                self.assertNotIn('error', trace)
                self.assertEqual('容器 UI 中玩家区' in text, expected, text)
                if expected:
                    self.assertIn('必须使用原版 GUI', text)
                    self.assertIn('禁止仿画', text)

    def test_gui_style_requires_a_visual_task_and_respects_ownership(self):
        for host in ('codex', 'dsh'):
            for prompt, inventory, style in [
                ('教程书排版和配色', False, True), ('做多个设置项的配色表', False, True),
                ('设置界面不要蓝紫渐变', False, True), ('配置页背景颜色', False, True),
                ('设计选择界面，让玩家从背包里选择装备', True, True),
                ('设计港口的班次查询界面，不涉及背包', False, True),
                ('设计港口的班次查询界面，不涉及玩家背包', False, True),
                ('设计自定义 HUD，不涉及快捷栏', False, True),
                ('设计 HUD，快捷栏旁的倒计时', False, True),
                ('设计 HUD，只显示玩家背包内材料汇总', False, True),
                ('制作一个宠物背包界面', False, True),
                ('设计传送界面，玩家快捷栏保留，目的地列表重新配色', True, True),
                ('设计展示玩家的副手栏的图鉴', True, True),
                ('设计一个金属面板方块的配色', False, False),
                ('调试 HUD 重新设计布局', False, True), ('设计神龛的配置页，只显示材料总数', False, True),
                ('重新设计教程书排版，同时展示玩家副手槽', True, True),
                ('design a settings screen with compact layout', False, True),
                ('改玩家背包界面的配色', True, False), ('修改配置文件里的颜色值', False, False),
                ('制作教程书的物品图标', False, False), ('修复交易界面同步', False, False),
                ('制作指南书的封面贴图', False, False), ('设计机械面板的纹理和配色', False, False),
                ('设计机身面板接缝和机翼配色', False, False), ('只改教程书的译文', False, False),
            ]:
                with self.subTest(host=host, prompt=prompt):
                    text = mc_hook.inject(dict(prompt='MC ' + prompt, host=host, ttl=0))
                    self.assertEqual('必须使用原版 GUI' in text, inventory, text)
                    self.assertEqual('references/gui-palettes.md' in text, style, text)

        for minecraft in (False, True):
            with patch.object(mc_hook.env, 'detect', return_value=dict(minecraft=minecraft, versions=[], loaders=[])):
                text = mc_hook.inject(dict(prompt='设计设置页的布局', cwd=str(ROOT), host='dsh', ttl=0))
                self.assertEqual('gui-palettes.md' in text, minecraft, text)

    def test_inventory_ui_in_local_dsh_project(self):
        for minecraft in (False, True):
            with patch.object(mc_hook.env, 'detect', return_value=dict(minecraft=minecraft, versions=[], loaders=[])):
                for prompt in ('设计容器 UI，右侧放玩家背包', '交易菜单只显示快捷栏供玩家取物'):
                    text = mc_hook.inject(dict(prompt=prompt, cwd=str(ROOT), host='dsh', ttl=0))
                    self.assertEqual('容器 UI 中玩家区' in text, minecraft, prompt)

    def test_ingame_regression_entry_keeps_non_game_checks_quiet(self):
        for minecraft in (False, True):
            with patch.object(mc_hook.env, 'detect', return_value=dict(minecraft=minecraft, versions=[], loaders=[])):
                for prompt, expected in [('为 Minecraft 法杖编写游戏内测试脚本', True),
                                         ('修复 NeoForge 联机容器后快速复测并保存游戏内测试脚本', True),
                                         ('准备游戏内回归入口', minecraft),
                                         ('给 MC 模组写不进游戏的单元测试脚本', False),
                                         ('只复测 Minecraft 模组文档链接', False),
                                         ('MC 项目仅复测伤害公式，别开游戏', False),
                                         ('给网页构建写测试脚本', False),
                                         ('只用单元测试验证 Minecraft 伤害公式', False)]:
                    trace = {}
                    text = mc_hook.inject(dict(prompt=prompt, cwd=str(ROOT), host='dsh', ttl=0), trace)
                    domains = {card['domain'] for card in trace['selected']}
                    self.assertEqual('ingame_regression' in domains, expected, (prompt, text))
                    if expected:
                        self.assertIn('有复用价值的随工程保存', text)

    def test_verification_uses_only_affected_results_on_both_hosts(self):
        cases = [
            ('仅补全下蹲动画的注释', set(), {'*'}),
            ('只翻译带粒子效果的剑的物品名', set(), {'*'}),
            ('只把药水名称从“冰”改成“霜”', set(), {'*'}),
            ('修改物品名称，注册 ID 不变', set(), {'*'}),
            ('只复测模组文档链接', set(), {'*'}),
            ('仅把 API 方法重命名，行为不变', {'rename'}, {'ai', 'client_setup', 'ingame_regression'}),
            ('等价重构动画控制器', {'rename'}, {'animation', 'architecture', 'ai'}),
            ('改注册 ID 并迁移存档字段', {'registry', 'migration', 'save'}, {'client_setup'}),
            ('修改存档字段名，旧存档继续可用', {'rename', 'save'}, {'client_setup'}),
            ('仅修改位移公式，补上单元测试，别开测试端', {'test'}, {'client_setup', 'ingame_regression', 'save'}),
            ('变更取整算法，补单测，禁止启动客户端', {'test'}, {'client_setup', 'ingame_regression', 'save'}),
            ('只为服务端配方结算写 GameTest 回归入口', {'test', 'recipe'}, {'client_setup', 'ingame_regression'}),
            ('用 GameTest 验证游戏内方块的服务端逻辑', {'test'}, {'client_setup', 'ingame_regression'}),
            ('在游戏里验证按键触发和取消，保存测试脚本', {'ingame_regression'}, {'save', 'vfx_review', 'asset_review'}),
            ('只改模型注释，另做游戏内复测', {'ingame_regression'}, {'model'}),
            ('只改物品显示名，同时修复法杖粒子特效', {'particle'}, {'item', 'registry'}),
            ('新增一个物品和翻译', {'item'}, {'ingame_regression'}),
            ('更新 Guide 的验证策略，另外修复模组的配方注册', {'recipe'}, {'ingame_regression', 'test'}),
        ]
        for host in ('codex', 'dsh'):
            for prompt, want, avoid in cases:
                trace = {}
                text = mc_hook.inject(dict(prompt='Minecraft ' + prompt, host=host, ttl=0), trace)
                domains = {card['domain'] for card in trace['selected']}
                self.assertNotIn('error', trace, prompt)
                self.assertTrue(want <= domains, (host, prompt, domains, text))
                if '*' in avoid:
                    self.assertFalse(text, (host, prompt, text))
                else:
                    self.assertFalse(avoid & domains, (host, prompt, domains, text))
                if 'test' in want:
                    self.assertIn('足以覆盖时就停', text)
                if 'ingame_regression' in want:
                    self.assertIn('不默认取画面', text)

    def test_explicit_opt_out_skips_automatic_recall(self):
        for host in ('codex', 'dsh'):
            self.assertTrue(mc_hook.inject(dict(prompt='MC 技能特效不要使用技能图标，改用粒子拖尾', host=host, ttl=0)))
            for limit in ('建模不许参考该 Skill', '不要使用这个技能', '建模禁止参考 $minecraft-modding-guide', '建模不允许参考该技能',
                          '请勿使用 minecraft-modding-guide', '排除该技能'):
                with patch.object(mc_hook.env, 'detect') as detect:
                    self.assertEqual(mc_hook.inject(dict(prompt='Minecraft 负重步态，' + limit, host=host, cwd=str(ROOT))), '')
                    detect.assert_not_called()

    def test_skill_maintenance_is_not_mod_development(self):
        for host in ('codex', 'dsh'):
            for prompt in ('修改当前工作区的 minecraft-modding-guide 技能，恢复 Minecraft 离屏测试端启动。用例包括 Fabric、NeoForge 和旧服务。',
                           '优化 Minecraft Guide 的验证范围。举例：修改物品名不启动游戏，新增交互用真实输入测试。',
                           '维护 MC 开发向导，修改客户端验收策略，修复测试端误触发。',
                           '审查 Guide 的自动检索与验证策略，按风险选择 GameTest 或实机。',
                           '我怀疑模型指导，建模指导中混入了降质模型，导致严重误导了智能体，我要求你对MC开发 参考相关，指导相关的内容进行审查',
                           'MC 建模指南里的贴图和动画规则有问题，检查检索代码',
                            '请审查 MC 开发参考和特效指导，找出误导性描述',
                            '审查该skill对MC建模和特效制作的指导',
                           '修复 Minecraft 建模指导的自动推荐，反例是“制作一把武器模型”',
                           '审查 Minecraft modding skill 的特效和建模指导，修复自动注入'):
                trace = {}
                with patch.object(mc_hook.env, 'detect') as detect:
                    self.assertEqual(mc_hook.inject(dict(prompt=prompt, host=host, cwd=str(ROOT)), trace), '')
                    detect.assert_not_called()
            for prompt in ('根据 minecraft-modding-guide 给 Minecraft 模组做魔法特效',
                           '按建模指导给 Minecraft 模组制作魔法特效',
                           '给 Minecraft 模组制作魔法特效，另外审查建模指导',
                           '更新 minecraft-modding-guide，同时在模组里制作魔法特效'):
                self.assertIn('独特变化', mc_hook.inject(dict(prompt=prompt, host=host)), prompt)
            mixed = '维护 MC 技能文档，另外修改生物模型的夹角问题'
            self.assertTrue(mc_hook.inject(dict(prompt=mixed, host=host)))

    def test_model_creation_does_not_imply_attachment_or_form_feedback(self):
        for phrase in ('建模：做一把华丽的双手战斧', '做一个高精度的怀表模型', '制作精细的望远镜模型',
                       '不要低模而要做一把立体双手战斧模型', '给模型做一套 UV 展开'):
            text, trace = self.run_prompt('MC ' + phrase)
            self.assertTrue(text, phrase)
            self.assertFalse({'attachment', 'form_context', 'corolla'} & trace['direct'].keys(), phrase)
            self.assertNotIn('积雪屋顶', text)
            self.assertNotIn('暂遮花头', text)
            self.assertFalse(any(c['source'].endswith('.tsv') for c in trace['selected']), phrase)

    def test_decisions_not_medium_or_word_fragments(self):
        for phrase in ('磨粉机只在有电时保留加工进度', '机器菜单显示库存数量', '玩家悬停显示语言文件的翻译键',
                       '物品配方的输出数量', '注册动画控制器', '挥击只触发音效，不改动画'):
            _, trace = self.run_prompt('Minecraft 模组 ' + phrase)
            media = [c['domain'] for c in trace['selected'] if c['source'].endswith('/media.md')]
            self.assertFalse(set(media) - {'sound'}, (phrase, media))

    def test_short_game_context_survives_pruning_but_does_not_drive_ranking(self):
        for host in ('codex', 'dsh'):
            for phrase, relevant in (('MC 机器菜单显示库存数量', 'gui'), ('MC 药水状态效果持续时间', 'effect')):
                trace = {}
                mc_hook.inject(dict(prompt=phrase, host=host), trace)
                self.assertEqual([c['domain'] for c in trace['selected']], [relevant], (host, phrase))
            self.assertFalse(mc_hook.inject(dict(prompt='制作普通网页菜单显示库存数量', host=host)))

    def test_specific_mechanisms_beat_neighbouring_subjects(self):
        for phrase, required, unrelated in (
            ('制作一个青铜天文仪模型，支架连接很突兀', 'attachment', 'form_context'),
            ('模型同色涂装，面板接缝太抢眼', 'paint', 'gui'),
            ('机械模型的表盘匀速旋转', 'transmission', 'gui'),
            ('挥击动画提前减速，打中像棉花', 'easing', 'effect'),
            ('手持物品动画切槽后手臂拉伸', 'held_motion', 'storage'),
            ('机器人待机动画僵硬', 'pose', 'machine'),
            ('药水状态效果会不会互相覆盖', 'effect', 'particle'),
            ('给地牢箱子增加随机奖励', 'loot', 'storage'),
            ('服务端命令怎样区分查询和修改权限', 'command', 'gui'),
        ):
            _, trace = self.run_prompt('Minecraft 模组 ' + phrase)
            domains = {c['domain'] for c in trace['selected']}
            self.assertIn(required, domains, phrase)
            self.assertNotIn(unrelated, domains, phrase)

    def test_excluded_assets_do_not_expand_a_text_edit(self):
        for host in ('codex', 'dsh'):
            for scope in ('不调整动画和音效', '音效、动画都不调整', '不调整动作和音效'):
                self.assertFalse(mc_hook.inject(dict(host=host, prompt='Minecraft 只改物品显示名，' + scope)))
        _, trace = self.run_prompt('MC 不调整音效，制作挥击动画')
        self.assertIn('animation', trace['direct'])
        self.assertNotIn('sound', trace['direct'])
        _, trace = self.run_prompt('MC 不调整动画，就会跳帧，请排查')
        self.assertIn('animation', trace['direct'])

    def test_postposed_exclusions_distinguish_preservation_from_no_edit(self):
        for suffix in ('动画不要动', '动画先别改', '动画禁止修改', '模型和动画都不用调整'):
            _, trace = self.run_prompt('MC 模组修改弓箭的伤害倍率，' + suffix)
            self.assertIn('animation', trace['exclusions'], suffix)
            self.assertNotIn('animation', trace['direct'], suffix)
        _, trace = self.run_prompt('MC 制作挥击动画，动画不要简化')
        self.assertIn('animation', trace['direct'])

    def test_project_does_not_resolve_explicit_comparison_or_merge_migration_endpoints(self):
        environment = dict(minecraft=True, versions=['1.21.1'], loaders=['fabric'])
        with patch.object(mc_hook.env, 'detect', return_value=environment):
            _, trace = self.run_prompt('MC 模组对比 Fabric 1.21.1 和 NeoForge 26.4 的注册', cwd=str(ROOT))
            self.assertEqual(trace['scope'], {'versions': [], 'loaders': []})
            _, trace = self.run_prompt('把 Fabric 1.21.1 模组迁移到 26.4', cwd=str(ROOT))
            self.assertEqual(trace['scope'], {'versions': ['26.4'], 'loaders': []})

    def test_visual_evidence_without_magic_keywords(self):
        for host in ('codex', 'dsh'):
            for phrase in ('霜冻光环效果，有冰晶从地面向外蔓延', '霜冻光环特效，有冰晶从地面向外蔓延',
                           '冰晶护盾，命中时盾面出现一圈扩散的涟漪', '岩壁上浮现一圈向外扩散的光纹'):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt='MC 做一个' + phrase), trace)
                self.assertIn('独特变化', text, (host, phrase))
                self.assertNotIn('effect', trace['direct'])
                self.assertFalse(any(c['source'].endswith('.tsv') for c in trace['selected']))
                if '护盾' in phrase:
                    self.assertIn('世界锚定与观察者反馈', [c['title'] for c in trace['selected']])
        for phrase in ('冰晶护盾抵扣伤害', '霜冻光环效果给附近生物减速十秒', '药水效果可叠加', '挥击的伤害判定'):
            _, trace = self.run_prompt('MC 模组 ' + phrase)
            self.assertFalse(set(mc_hook.VFX).intersection(trace['direct']), phrase)

    def test_visible_relationships_and_nonvisual_neighbors(self):
        for host in ('codex', 'dsh'):
            for phrase in ('射线转身时和枪口方向对不上', '移动时黑洞乱飘', '急停时车顶的投影偏离底座',
                           '副手拿着法杖飘在背后', '自定义摄像头的时候看不见着色器的内容'):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt='MC ' + phrase), trace)
                self.assertIn('位置、方向、作用与切换分项', text, (host, phrase))
            for phrase in ('射线伤害判定对不上', '只改副手武器的冷却', '画一张光束错位的图标', '漂移赛车的合成表',
                           '只改副手的按键映射，方向对不上'):
                trace = {}
                mc_hook.inject(dict(host=host, prompt='MC ' + phrase), trace)
                self.assertNotIn('relation', trace['direct'], phrase)

    def test_crouch_review_needs_an_animation_or_a_visible_fault(self):
        for host in ('codex', 'dsh'):
            for phrase in ('游戏内动画审查要新增效果\n1. 蹲下时的动画 直接飞了', '检查玩家下蹲时的空手施法动作',
                           '游戏内玩家动画审查', '实机验收玩家空手施法动作',
                           '第三人称动画审查，蹲着举盾', '玩家潜行时手臂错位，副手持盾起身时飞出',
                           '玩家下蹲时背包浮空', '玩家蹲下时整个身体浮空', '玩家下蹲时手臂飞出去了',
                           '检查玩家潜行触发的拔刀动画', '检查游戏内蹲下的动画', '站着正常，蹲下动画飞了'):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt='MC ' + phrase), trace)
                self.assertIn('先蹲再做、动作中蹲下和起身', text, (host, phrase))
                self.assertIn('肩与躯干，有持物再查掌与握点', text)
                self.assertTrue(all(t in phrase for t in trace['direct']['relation']))
                self.assertNotIn('loaded_ammo', trace['direct'])
            for phrase in ('玩家潜行只改移速', '给狐狸做蹲下起跳动画', '给骷髅做蹲下瞄准玩家的动画', '实机检查骷髅攻击玩家的动画',
                           '第三人称看骷髅蹲下射击动画', '狐狸蹲下起跳动画错位', '玩家下蹲时背包容量不一致',
                           '玩家下蹲动作只修改贴图', '玩家下蹲动画只改脚步声', '画一张玩家蹲姿动作图标', '玩家下蹲时触发粒子动画'):
                text = mc_hook.inject(dict(host=host, prompt='MC ' + phrase))
                self.assertNotIn('先蹲再做', text, (host, phrase))

    def test_crouching_without_an_item_does_not_require_grip_calibration(self):
        for phrase in ('玩家下蹲时的空手手臂动作', '玩家蹲下时的双手结印动画，不拿物品'):
            text, trace = self.run_prompt('MC ' + phrase)
            self.assertIn('先蹲再做', text)
            self.assertNotIn('held_motion', trace['direct'], phrase)
        self.assertIn('held_motion', mc_hook.analyze('玩家换到空手时持物动画残留')[0])

    def test_motion_cues_beat_incidental_animation(self):
        for phrase in ('给长枪做有打击感的挥击动画', '挥击动画怎么做', '设计火铳开火动画，表现明显的后坐力'):
            _, trace = self.run_prompt('MC ' + phrase)
            first = trace['selected'][0]
            self.assertEqual(first['title'], '动画的节奏与爆发力', phrase)
            self.assertTrue(first['matched'] and all(t in phrase for t in first['matched']))
            self.assertFalse({'micro_motion', 'particle', 'model'} & {c['domain'] for c in trace['selected']})

    def test_work_surface_is_not_block_facing_or_point_only_motion(self):
        for host in ('codex', 'dsh'):
            for prompt in ('骨骼约束动画：出拳 IK 腕部到位但拳面朝向不对', '机械臂动画，夹具换向后夹持面贴平工件',
                           '机械臂的托盘要保持水平', '检查 lock_ik_target_rotation', '动画：握把姿态正确但刀刃朝向错了'):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt='MC ' + prompt), trace)
                self.assertEqual(trace['selected'][0]['domain'], 'orientation', prompt)
                self.assertNotIn('区分方块定义', str(trace['selected']))
                self.assertIn('方向无关', text)
        for prompt in ('IK 只要求球心到位，方向无关', '按方块朝向放置', '相机锁定目标', '画拳面朝下的图标',
                       '机械臂方块朝向的放置逻辑', '托盘水平移动到终点', '给球形关节做IK，只要求球心到位',
                       '机械臂的 IK 动画，末端朝向不限', '出拳时生成贴地特效', '齿轮旋转动画',
                       '旋转机械臂方块的放置方向', 'IK 动画，只要求球心到位，方向无关', '特效：沿刃口方向流动的粒子'):
            self.assertNotIn('orientation', mc_hook.analyze(prompt)[0], prompt)
        direct = mc_hook.analyze('夹具朝向不对，另查方块放置朝向')[0]
        self.assertTrue({'interaction', 'orientation'} <= direct.keys())
        self.assertTrue({'particle', 'orientation'} <= mc_hook.analyze('给刀刃做特效和转腕动画')[0].keys())

    def test_player_arm_binding_is_not_a_version_mapping(self):
        for host in ('codex', 'dsh'):
            for prompt in ('手臂映射，渲染时隐藏预览臂', '把模型轨道映射到玩家真手', '把动画映射到玩家双手',
                           '玩家双手手持提灯挥舞，特效不做', '双手操作测量仪的动画', '给玩家做左手托举、右手检视提灯的动画',
                           '给玩家做提灯换握动画', '做玩家手持长矛攻击怪物的动画',
                           '怪物模型，另给玩家做双手持物动画', '怪物模型。双手持物动画'):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt='MC ' + prompt), trace)
                self.assertNotIn('migration', trace['direct'], prompt)
                self.assertNotIn('migrate', trace['intents'], prompt)
                self.assertIn('正式工程与游戏导出', text, prompt)
                self.assertIn('只跳过预览臂几何', text, prompt)
                self.assertIn('同源采样', text, prompt)
        for phrase in ('双手提灯的静态模型', '手持武器的按键映射', '给怪物做手臂挥动动画', '画一张手持火把的图标',
                       '给非玩家怪物手持斧头的攻击动作建模', '给骷髅做双手持物的攻击动画', '双手持物的静态雕像模型',
                       '给骷髅做双手持物攻击玩家的动画', '怪物模型，双手持物的攻击动画',
                        '第三人称观战时骷髅双手持物攻击动画不对',
                        '玩家视角下骷髅双手持物攻击动画不对', '玩家被骷髅双手持物攻击时动画不对',
                        '给僵尸做动画，换弹时手臂拉伸',
                       '画一个双手握持树枝的图标', '双手持物模型，只改贴图', '机械手臂映射到操作杆'):
            _, trace = self.run_prompt('MC ' + phrase)
            self.assertNotIn('held_motion', trace['direct'], phrase)
        for phrase in ('校对手臂映射，同时升级 Yarn 映射', '校准预览臂，另查版本映射', '提灯手臂映射与版本映射也要核对'):
            _, trace = self.run_prompt('MC ' + phrase)
            self.assertTrue({'held_motion', 'migration'} <= trace['direct'].keys(), phrase)
        _, trace = self.run_prompt('MC 画双手握持的图标，另做玩家双手挥动提灯的动作')
        self.assertIn('held_motion', trace['direct'])
        self.assertNotIn('双手握持', trace['direct']['held_motion'])

    def test_ammo_and_player_motion_have_separate_scopes(self):
        for host in ('codex', 'dsh'):
            for prompt, hands in (('做一把弓的模型', False), ('审查弩模型，空载时还有箭', False), ('弓，待机也有箭', False),
                                  ('弹弓装填石子动画', False), ('投石机装填石块的动画', False),
                                  ('给骷髅做拉弓动画', False), ('骷髅模型，拉弓动作不对', False),
                                  ('自动弩炮锁弦后延时装填', False), ('给自动弩炮做换弹动画', False),
                                  ('弩装填时弩箭怎么显示', False), ('给猪灵做拉弓动画', False),
                                  ('拉弓时箭杆变长', False), ('弓弦自己拉了', False),
                                  ('玩家给自动弩炮换弹动画', True), ('给玩家做拉弦动画', True),
                                  ('第一人称拉弓动作', True), ('给玩家做拉弓动画和特效', True)):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt='MC ' + prompt), trace)
                self.assertIn('空载不挂箭', text, prompt)
                self.assertIn('父骨缩放', text, prompt)
                self.assertIn('手拉弓用双手', text, prompt)
                self.assertEqual('只跳过预览臂几何' in text, hands, prompt)
                self.assertTrue(all(t in prompt for t in trace['direct']['loaded_ammo']))
            for prompt in ('给映射手臂做 UV', '映射臂灰模参与 UV', '只改预览手臂映射的贴图'):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt='MC ' + prompt), trace)
                self.assertIn('不占正式图集', text, prompt)
                self.assertFalse({'migration', 'proportions'} & trace['direct'].keys(), prompt)
            for prompt in ('只改弓模型的贴图', '弓箭图标', '长弓附魔伤害', '给拉弓配音效', '弩箭配方',
                           '制作弓形石桥模型', '鞠躬动画', '鼠标箭头动画', '给怀表做上弦动画',
                           '单手手枪模型，弹匣能看到顶弹', '弩装填进度条动画', '不要做拉弓动画，只改配方',
                           '给小提琴做拉弦动画', '火箭尾翼模型', '只给拉弓动画配音效', '只做拉弓时的粒子动画'):
                text = mc_hook.inject(dict(host=host, prompt='MC ' + prompt))
                self.assertNotIn('空载不挂箭', text, prompt)
                self.assertNotIn('只跳过预览臂几何', text, prompt)

    def test_actual_view_faults_are_not_item_or_sync_requests(self):
        for host in ('codex', 'dsh'):
            for prompt in ('检视时前臂挡住表盘', '手持测量仪被袖口挡住', '检视时手臂和道具比例不对'):
                text = mc_hook.inject(dict(host=host, prompt='MC ' + prompt))
                self.assertIn('关键部件遮挡', text, prompt)
            for prompt in ('拉弦时没有另一只手', '拉弦时箭杆方向和准星不一致', '第三人称弓的方向反了'):
                text = mc_hook.inject(dict(host=host, prompt='MC ' + prompt))
                self.assertIn('实际出射方向', text, prompt)
            for prompt in ('修拉弓准星的动画', '只改箭的弹道偏转', '第三人称弹丸飞行判定', '检视图标上手臂太大'):
                text = mc_hook.inject(dict(host=host, prompt='MC ' + prompt))
                self.assertNotIn('实际出射方向', text, prompt)
                self.assertNotIn('关键部件遮挡', text, prompt)

    def test_blockbench_delivery_is_not_mixin_interception(self):
        for host in ('codex', 'dsh'):
            for prompt in ('从 Blockbench 工程交付原贴图并核对工程，宿主拦截写入', '保存 bbmodel 时直接写入已拦截',
                           '没有 BlockbenchMCP，能用脚本修改这个模型吗', 'Blockbench MCP 被拦截，直接写入 bbmodel',
                           'BlockbenchMCP 断线了，保存工程', 'Blockbench MCP 没有 PNG 导出功能',
                           'Blockbench MCP 用不了，能否用 Python 生成模型？', '把 bbmodel 导出为 Geo JSON',
                           'MC 当前环境无 Blockbench MCP，脚本可以生成模型吗',
                           'MC 用 Python 生成水晶模型，环境未提供 Blockbench MCP',
                           '工程是 bbmodel，只有 Minecraft MCP，能直接修改吗', '没提供 Blockbench MCP，需要生成一个 bbmodel 并导出贴图'):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt=prompt), trace)
                self.assertIn('提供 Blockbench MCP 时必须用它', text, prompt)
                self.assertIn('未提供时可用脚本', text, prompt)
                self.assertIn('不换入口重试', text, prompt)
                self.assertIn('仍须走 MCP', text, prompt)
                for line in text.splitlines():
                    if '禁止脚本代建' in line:
                        self.assertIn('未提供时', line, prompt)
                self.assertFalse({'mixin', 'save'} & trace['direct'].keys(), prompt)
        self.assertIn('mixin', mc_hook.analyze('MC 导出 Blockbench 模型，同时用 Mixin 拦截攻击事件')[0])
        self.assertIn('save', mc_hook.analyze('保存 bbmodel，同时保存玩家的物品数据')[0])
        for prompt in ('Blockbench 导出的模型缺了一块纹理，检查 UV', 'MC 检查导出的bbmodel，同时直接修改粒子特效',
                       'MC 直接修改配置；审查导出的 bbmodel', 'MC 直接生成数据包，核对 bbmodel',
                       'MC 只读检查 bbmodel，用脚本修改模型配置'):
            self.assertNotIn('bb_io', mc_hook.analyze(prompt)[0], prompt)

    def test_effect_trigger_alone_is_not_an_edit_to_its_source(self):
        for prompt in ('MC 检查导出的bbmodel，同时直接修改粒子动画', 'MC 只给玩家换弹动作加粒子特效',
                       'MC 只给弓模型加粒子特效', 'MC 只在切槽时播放粒子特效', 'MC 查导出的bbmodel后直接修改粒子配置 JSON'):
            for phrase in {prompt, prompt.replace('只','')}:
                direct = mc_hook.analyze(phrase)[0]
                self.assertIn('particle', direct, phrase)
                self.assertFalse({'bb_io','held_motion','loaded_ammo'} & direct.keys(), phrase)
        self.assertIn('held_motion', mc_hook.analyze('MC 给玩家做换弹动画和粒子特效')[0])

    def test_world_effects_need_visual_evidence_not_gameplay_nouns(self):
        for host in ('dsh', 'codex'):
            for phrase in ('做个火球术', '做一道激光', '做个魔法阵', '发射一道射线', '做个魔法球', '做一道光束', '做一圈发光符文', '让符文发光', '制作法阵模型并让符文发光', '优化火球碰撞时的亮芯特效'):
                text = mc_hook.inject(dict(host=host, prompt='MC ' + phrase), {})
                self.assertIn('默认加适量泛光', text, (host, phrase))
            for phrase in ('做射线检测', '画魔法阵图标', '只改火球伤害', '做个不发光的魔法阵', '做个魔法球模型', '做魔法阵的音效', '做一道激光，禁止泛光', '只改火球碰撞'):
                trace = {}
                mc_hook.inject(dict(host=host, prompt='MC ' + phrase), trace)
                self.assertNotIn('vfx_light', trace['direct'], (host, phrase))
            for phrase in ('验收游戏内的着色器', '穿过云时特效不对', '激光透过玻璃后把水面盖掉了'):
                self.assertIn('玻璃、水、云各作前景和背景', mc_hook.inject(dict(host=host, prompt='MC ' + phrase), {}), phrase)
        for prompt, domain, expected in (
                ('从环境中充能的效果太差了', 'vfx_light', '实际来源'),
                ('跨越山谷的激光要有泛光', 'vfx_light', '横向衰减'),
                ('体积雾太工整了', 'vfx_volume', '可见轮廓'),
                ('烟云，太工整了', 'vfx_volume', '留空'),
                ('黑洞吸积盘，只剩同心圆', 'vfx_volume', '局部物质'),
                ('能量流，太暗了', 'vfx_light', '亮芯'),
                ('旋流特效像一叠圆环', 'vfx_volume', '局部物质'),
                ('地面在冲击时变黑白', 'impact_frame', '可见点'),
                ('移动时插值仍然抽搐', 'vfx_review', '位置和展示时间'),
                ('做缆绳缠绕绞盘的模型', 'attachment', '绕过背面'),
                ('模型的木头质感不对', 'material', '木纹与切面')):
            for host in ('codex', 'dsh'):
                trace = {}
                text = mc_hook.inject(dict(host=host, prompt='MC ' + prompt), trace)
                self.assertIn(domain, {c['domain'] for c in trace['selected']}, (host, prompt))
                self.assertIn(expected, text, prompt)
                self.assertNotIn('energy', trace['direct'], prompt)
        for phrase in ('光束只改伤害判定', '只改激光器合成表', '激光炮只调整爆发伤害', '冲击波冷却时间', '画光束图标',
                       '只改粒子炮的冷却，不做特效', '修改粒子枪模型，不做特效', '做粒子弓的物品图标',
                       '缠绕技能消耗数值', '体积雾的减速判定', '常驻黑白漫画风格', '常驻风格化武器命中时增加伤害',
                       '激光发射器模型修改外观', '画一个光柱闪烁的图标', '只改激光枪模型的外观，不做特效'):
            _, trace = self.run_prompt('MC ' + phrase)
            self.assertFalse({*mc_hook.VFX, 'attachment'} & trace['direct'].keys(), phrase)
        _, trace = self.run_prompt('MC 环绕粒子缺乏缠绕感')
        self.assertNotIn('attachment', trace['direct'])
        _, trace = self.run_prompt('MC 给粒子炮做一圈粒子')
        self.assertIn('particle', trace['direct'])
        _, trace = self.run_prompt('MC 光束只改伤害，另做激光的泛光与能量消耗')
        self.assertEqual(trace['direct']['vfx_light'], ['激光'])
        self.assertIn('energy', trace['direct'])
        self.assertNotIn('光束', trace['direct'].get('vfx_space', []))
        _, trace = self.run_prompt('MC 光柱图标闪烁，世界里还有烟雾逐渐消散')
        self.assertEqual(trace['direct']['particle'], ['烟雾', '消散'])
        _, trace = self.run_prompt('MC 水塘浮现一片涟漪，向外扩散')
        self.assertIn('particle', trace['direct'])

    def test_disjoint_decisions_can_share_a_domain(self):
        _, trace = self.run_prompt('Minecraft 模组优化空闲轮询和缓存失效，减小每刻开销')
        titles = [c['title'] for c in trace['selected'] if c['domain'] == 'tick']
        self.assertCountEqual(titles, ['控制空闲开销之前先找唤醒来源', '缓存必须能解释命中和失效'])
        _, trace = self.run_prompt('Minecraft 模组优化性能')
        self.assertLessEqual(sum(c['domain'] == 'tick' for c in trace['selected']), 1)

    def test_feedback_is_opt_in_bounded_and_cannot_bypass_scope(self):
        from mc_ideas import experience_hits
        prompt = 'MC 建模：做一把华丽的双手战斧'
        with patch.dict(os.environ, MC_HOOK_FEEDBACK=''):
            _, plain = self.run_prompt(prompt)
            _, alternative = self.run_prompt('MC 模型的叶柄连接突兀')
        model = next(c for c in plain['selected'] if c['domain'] == 'model')
        self.assertEqual(model['bias'], 0)
        self.assertEqual(model['score'], model['relevance'])
        unrelated = next(c['id'] for c in alternative['selected'] if c['domain'] == 'attachment')
        feedback = {model['id']: [1, 3], unrelated: [100000, 0]}
        with patch.dict(os.environ, MC_HOOK_FEEDBACK=json.dumps(feedback)):
            _, trace = self.run_prompt(prompt)
            manual = [c for _, c in experience_hits(ROOT/'references/experience', prompt)]
            for cards in (trace['selected'], manual):
                self.assertNotIn(unrelated, {c['id'] for c in cards})
                card = next(c for c in cards if c['id'] == model['id'])
                self.assertAlmostEqual(card['bias'], -1/3, places=4)
                self.assertEqual(card['score'], round(model['relevance'] - 2/3, 2))
            self.assertLessEqual(abs(mc_hook.preferences()[unrelated]), 1)
            self.assertFalse(self.run_prompt('审查 MC 建模指导中的误导案例')[0])
        for invalid in ('not-json', '[]', '{"k":[true,1]}', '{"k":[2,-1]}', 'x'*17000):
            with patch.dict(os.environ, MC_HOOK_FEEDBACK=invalid):
                self.assertEqual(mc_hook.preferences(), {})

    def test_feedback_only_breaks_close_rankings(self):
        prompt = 'Minecraft 模组分析轮询和缓存'
        with patch.dict(os.environ, MC_HOOK_FEEDBACK=''):
            _, trace = self.run_prompt(prompt)
        close = [c for c in trace['selected'] if c['domain'] == 'tick']
        self.assertEqual(len(close), 2)
        feedback = {close[0]['id']: [0, 4], close[1]['id']: [4, 0]}
        with patch.dict(os.environ, MC_HOOK_FEEDBACK=json.dumps(feedback)):
            _, trace = self.run_prompt(prompt)
        self.assertEqual([c['id'] for c in trace['selected'] if c['domain'] == 'tick'], [c['id'] for c in reversed(close)])

    def test_restricting_an_action_does_not_exclude_its_objects(self):
        for prompt in ('不要简化模型和特效', '不要过度压缩模型，也不要牺牲粒子表现',
                       '制作一只冰龙模型，不要删掉火焰特效', '模型与特效不要省略细节',
                       '建模要完整，特效不要简化', 'do not simplify the model and VFX'):
            _, trace = self.run_prompt('Minecraft ' + prompt)
            self.assertTrue({'model', 'particle'} <= {c['domain'] for c in trace['selected']}, prompt)
            self.assertFalse({'model', 'particle'}.intersection(trace['exclusions']), prompt)
        for prompt, keep, skip in (('不要模型，只做特效', 'particle', 'model'),
                                   ('不做特效，只改模型', 'model', 'particle'),
                                   ('建模与动画不要省略细节，特效不做', 'model', 'particle'),
                                   ('模型和动画都不改，只做特效', 'particle', 'model'),
                                   ('不要用粒子替代模型', 'model', 'particle'),
                                   ('做武器特效，不用音效', 'particle', 'sound')):
            _, trace = self.run_prompt('Minecraft 模组 ' + prompt)
            self.assertIn(keep, {c['domain'] for c in trace['selected']}, prompt)
            self.assertIn(skip, trace['exclusions'], prompt)
            self.assertNotIn(skip, trace['direct'], prompt)

    def test_vfx_selects_the_actual_decision_not_a_shared_word(self):
        for prompt, section in (
            ('制作黑洞特效', '着色器试作与效果验证'), ('热浪画面折射', '着色器试作与效果验证'),
            ('热浪折射保护前景', '着色器试作与效果验证'), ('修复半透明遮挡', '着色器试作与效果验证'),
            ('黑洞吸积盘特效', '世界锚定与观察者反馈'),
            ('三维护盾特效', '世界锚定与观察者反馈'), ('穿过光束时柱身翻面', '世界锚定与观察者反馈'),
            ('设计冲击帧', '瞬时画风突变与冲击帧设计'), ('爆炸后余烟消散', '动画的节奏与爆发力'),
            ('爆炸特效穿帮', '特效交付与连续性'), ('给武器做粒子特效', '特效力度与焦点'),
            ('做一只发光水母模型和触须特效', '特效力度与焦点'), ('制作一只冰龙模型和火焰特效', '特效力度与焦点'),
        ):
            for host in ('codex', 'dsh'):
                trace = {}
                mc_hook.inject(dict(host=host, prompt='Minecraft ' + prompt), trace)
                cards = trace['selected']
                self.assertIn(section, [c['title'] for c in cards[:3]], (host, prompt))
                self.assertFalse(any('迁移时' in c['title'] or '可见穿模' in c['title'] or '寒冷' in c['title']
                                     for c in cards), (host, prompt))
        _, trace = self.run_prompt('Minecraft 给武器做粒子特效和击中音效，还需同步到附近玩家')
        self.assertTrue({'particle', 'sound', 'sync'} <= {c['domain'] for c in trace['selected']})
        for prompt in ('护盾抵扣伤害', '药水状态效果', '黑洞吞噬物品判定', '风帆模型有纸片感', '火焰只扰动自身纹理'):
            _, trace = self.run_prompt('Minecraft 模组 ' + prompt)
            self.assertFalse(set(mc_hook.VFX).intersection(trace['direct']), prompt)

    def test_asset_experience_by_subject(self):
        for subject, expected in [('驮兽灰模', '承力路径'), ('负重步态', '支撑足'),
                                  ('飞鸟振翅', '翼尖轨迹'), ('加工进度', '空行程'),
                                  ('覆漆金属', '代表面'), ('交叉图案', '主辅线'),
                                  ('花瓣模型', '单片厚度'), ('翼膜厚薄比例', '同截面片宽'),
                                  ('雕像装饰抢焦', '有无对照'), ('模型验收', '玩家距离可读性')]:
            with self.subTest(subject=subject):
                text, _ = self.run_prompt('Minecraft 模组 ' + subject)
                self.assertIn(expected, text)

    def test_visible_clipping_is_separate_from_parallel_faces(self):
        for prompt in ('模型审查', '花瓣互穿', '施法时护甲穿模，完全内藏的部分不改'):
            text, _ = self.run_prompt('Minecraft ' + prompt)
            self.assertIn('零重面时仍须查斜穿', text, prompt)
            self.assertIn('始终完全不可见可保留', text, prompt)
            self.assertIn('同骨邻件不能跳过', text, prompt)

    def test_cutout_is_not_a_replacement_for_depth_or_clipping_checks(self):
        for subject in ('花瓣边缘像方齿', '披风破口用透明裁边', '翼膜收尖'):
            text, _ = self.run_prompt('Minecraft ' + subject)
            self.assertIn('面内收尖先试透明裁边', text, subject)
            self.assertIn('离面翻折保留几何', text, subject)
        text, _ = self.run_prompt('Minecraft 调整屏幕抗锯齿')
        self.assertNotIn('面内收尖', text)

    def test_cutout_box_thickness_is_conditional_and_visible_before_copy(self):
        for subject in ('树叶建模', '花瓣扁片纹理', '帆布透明裁切', '薄片侧面中空'):
            text, _ = self.run_prompt('Minecraft 建模 ' + subject)
            self.assertIn('透明裁轮廓且无需可见侧壁的薄盒', text, subject)
            self.assertIn('0.01 模型单位', text, subject)
            self.assertIn('同片裁口双边中空', text, subject)
        for subject in ('悬挂硬质标牌的接点', '固定嵌板建模', '树叶掉落配方',
                        '树叶飘落粒子特效', '画一个树叶图标', '只改树叶贴图颜色', '树叶模型只改色',
                        '替换树叶模型贴图，不改几何', '树叶模型，只改颜色', '树叶模型，只改贴图颜色', '只改贴图，树叶模型'):
            text, _ = self.run_prompt('Minecraft ' + subject)
            self.assertNotIn('0.01 模型单位', text, subject)
        text, _ = self.run_prompt('Minecraft 树叶建模，画一个树叶图标')
        self.assertIn('0.01 模型单位', text)
        _, trace = self.run_prompt('Minecraft 树叶模型，只改颜色，另做翼膜建模')
        self.assertEqual(trace['direct']['thin_form'], ['翼膜'])

    def test_switching_to_cutout_retains_required_effective_thickness(self):
        for phrase in ('把树叶模型替换成薄片纹理', '树叶模型只换贴图，改用透明裁切',
                       '树叶薄片重绘贴图，并调整法向厚度', '制作透明裁轮廓的薄盒', '树叶模型，只改厚度'):
            for host in ('dsh', 'codex'):
                text = mc_hook.inject(dict(host=host, prompt='Minecraft ' + phrase, budget=300))
                for required in ('局部法向有效厚度必须为 0.01 模型单位', '计入膨胀和缩放', '改用裁切时重定', '复制前和导出后回读厚度'):
                    self.assertIn(required, text, (host, phrase))

    def test_form_context_is_about_shape_not_object_names(self):
        for prompt in ('Minecraft 盆栽建模', 'Blockbench 制作提起来的布袋模型', 'Minecraft 屋檐模型太有拼装感'):
            text, _ = self.run_prompt(prompt)
            self.assertIn('按整体走势辨认状态', text, prompt)
            self.assertIn('保留该有的刚性', text, prompt)
        for prompt in ('Minecraft 只改硬箱模型贴图颜色', 'Minecraft 配置模型路径', 'Minecraft 写植物生长代码',
                       'Minecraft 画一张盆栽图标', 'Minecraft 数据建模'):
            _, trace = self.run_prompt(prompt)
            self.assertNotIn('form_context', trace.get('direct', {}), prompt)

    def test_revision_preserves_each_objects_strengths(self):
        for prompt in ('花瓣越做越丑了', '返工披风模型', '机械甲造型退步'):
            text, _ = self.run_prompt('Minecraft ' + prompt)
            self.assertIn('逐件选基准', text, prompt)
            self.assertIn('同镜位对照缺陷与原有优点', text, prompt)
        for prompt in ('返工机器接口代码', '模型加载失败需要返工', '返工数据建模'):
            _, trace = self.run_prompt('Minecraft ' + prompt)
            self.assertNotIn('form_context', trace.get('direct', {}), prompt)

    def test_select_surface_scope_before_splitting(self):
        for prompt in ('盛开的花如何建模', '制作花冠模型', '花瓣太碎', '做一丛花丛模型', '绘制花朵贴图', '花卉建模'):
            text, _ = self.run_prompt('Minecraft ' + prompt)
            self.assertIn('先看整朵花冠', text, prompt)
            self.assertIn('侧影、遮挡与动作分件', text, prompt)
            self.assertIn('杯状包合', text, prompt)
            self.assertIn('按层或按瓣保留真实几何', text, prompt)
        for prompt in ('翼膜收尖', '风帆的帆布厚薄比例', '制作带金属风扇叶片的机械模型', '制作厚重的铸铁花瓣模型'):
            text, trace = self.run_prompt('Minecraft ' + prompt)
            self.assertIn('单片厚度', text, prompt)
            self.assertNotIn('整朵花', text, prompt)
            self.assertNotIn('corolla', trace['direct'], prompt)
        for prompt in ('圆盘合成配方', '花朵掉落配方'):
            text, _ = self.run_prompt('Minecraft ' + prompt)
            self.assertNotIn('整朵花', text)

    def test_attachment_before_feedback_and_after_local_revision(self):
        for prompt in ('制作一把花杖模型', '建模，做有叶片的花盆', '叶子像纸片插在根茎上面',
                       '模型的翅膀像贴上去的', '设计折叠风车模型与启停动画', '只改叶柄的位置'):
            text, _ = self.run_prompt('Minecraft ' + prompt)
            self.assertIn('连主体试一处接点', text, prompt)
            if '叶片' in prompt:
                self.assertIn('单片厚度', text)
        for prompt in ('给叶柄模型只改色', '画一个叶柄图标', '注册嵌板模型加载器', '插在槽里的物品配方', '数据建模'):
            _, trace = self.run_prompt('Minecraft ' + prompt)
            self.assertNotIn('attachment', trace.get('direct', {}), prompt)

    def test_mixed_asset_request_keeps_both_subjects(self):
        text, _ = self.run_prompt('Minecraft 机械动画和跨面衔接')
        self.assertIn('工作行程', text)
        self.assertIn('主辅线', text)
        text, trace = self.run_prompt('Minecraft 画一个背包图标，背包增加一行')
        self.assertIn('一句话起稿', text)
        self.assertIn('storage', trace['direct'])

    def test_short_asset_request_without_mod_build_files(self):
        with TemporaryDirectory() as empty:
            for host, prompt, target in (
                ('codex', 'Minecraft 陶罐开裂后等待', '独立冻结'),
                ('codex', 'Minecraft 模型动作关节活动范围怎么设', '支撑足'),
                ('dsh', 'Blockbench MCP 让负重猛禽振翅起飞', '翼尖轨迹'),
                ('dsh', 'Blockbench 不要扑翼只做滑翔', '固定翼滑翔'),
                ('dsh', 'Minecraft 玩家眨眼效果', '微动作'),
                ('codex', 'Minecraft 调整飞行动作', '实际发力面'),
            ):
                text = mc_hook.inject(dict(prompt=prompt, host=host, cwd=empty))
                self.assertIn(target, text)

    def test_visual_brief_includes_static_art_but_not_code_only(self):
        with TemporaryDirectory() as empty:
            for host in ('codex', 'dsh'):
                for prompt in ('Minecraft 画一个可爱的静态点心物品图标', 'Minecraft 极简风格双色图标',
                               'Minecraft 制作轻巧的折叠风车模型和启停动画'):
                    text = mc_hook.inject(dict(prompt=prompt, host=host, cwd=empty))
                    self.assertIn('气质与力度', text, prompt)
                    self.assertIn('尊重指定极简', text, prompt)
                    self.assertNotIn('生物制作经验', text, prompt)
                for prompt in ('Minecraft 注册动画控制器', 'Minecraft 不做模型，只改库存', '画一个静态图标'):
                    self.assertNotIn('气质与力度', mc_hook.inject(dict(prompt=prompt, host=host, cwd=empty)))

    def test_one_sentence_theme_includes_its_visual_first_draft(self):
        with TemporaryDirectory() as empty:
            for host in ('codex', 'dsh'):
                for prompt in ('Minecraft 想做一个会唱歌的风铃模组',
                               'Minecraft 画个铜怀表', 'Minecraft 画一把带流苏的细长竹笛物品图标',
                               'Minecraft 做个轻巧的风筝背包图标，带银杏纹',
                               'Minecraft 只做一张背包图标',
                               'Minecraft 素面的路牌图标',
                               'Minecraft 设计一枚厚重的铸铜怀表物品图标'):
                    trace = {}
                    text = mc_hook.inject(dict(prompt=prompt, host=host, cwd=empty), trace)
                    self.assertIn('一句话起稿', text, prompt)
                    self.assertIn('从空白重排', text, prompt)
                    self.assertIn('附件是否挤掉主体', text, prompt)
                    self.assertIn('整件落点', text, prompt)
                    self.assertIn('素面不加花', text, prompt)
                    self.assertFalse({'storage', 'item'} & trace['direct'].keys(), prompt)
                for prompt in ('Minecraft 注册配方序列器', 'Minecraft 调整物品库存但不改图标',
                               'Minecraft 注册物品图标加载器', 'Minecraft 图标路径怎么配置', 'Minecraft 画一个流程图',
                               'Minecraft 做一个提高性能的模组', 'Minecraft 物品图标不显示', '画一个静态图标'):
                    self.assertNotIn('一句话起稿', mc_hook.inject(dict(prompt=prompt, host=host, cwd=empty)), prompt)
                text = mc_hook.inject(dict(prompt='Minecraft 物品图标只换色，保留轮廓', host=host, cwd=empty))
                self.assertIn('指定区域外不动', text)
                self.assertNotIn('一句话起稿', text)
                self.assertNotIn('从空白重排', text)
                self.assertNotIn('附件是否挤掉主体', text)
                with patch.object(mc_hook.env, 'detect', return_value=dict(minecraft=True, versions=[], loaders=[])):
                    text = mc_hook.inject(dict(prompt='画一把折纸伞，带鹤纹', host=host, cwd=empty))
                    self.assertIn('一句话起稿', text)

    def test_motion_does_not_imply_an_unstated_structure(self):
        for request, specific, absent in (
            ('机械臂惯性', '传动比', '起跳'),
            ('闸门急停', '相对速度', '肩胯'),
            ('固定翼滑翔机起飞', '固定翼滑翔', '翼尖轨迹'),
        ):
            text, _ = self.run_prompt('Blockbench ' + request)
            self.assertIn(specific, text)
            self.assertNotIn(absent, text)

    def test_surface_review_uses_asset_context_on_both_hosts(self):
        with TemporaryDirectory() as folder:
            for host in ('codex', 'dsh'):
                for prompt in ('Blockbench 抬头后露出来的部分没有龙鳞纹理', 'Minecraft 抽屉拉开时内壁贴图太粗糙',
                               'Blockbench 只改贴图，从下方看底面有色带', 'Blockbench 给箱子做模型、开盖动画和贴图',
                               'Minecraft 模型平时看不见的地方纹理太粗糙'):
                    text = mc_hook.inject(dict(prompt=prompt, host=host, cwd=folder))
                    self.assertIn('同材质延续纹路', text, prompt)
                    self.assertIn('始终封闭', text)
                for prompt in ('Minecraft 背面显示库存数量', 'Minecraft 不要改内壁贴图，只调整库存',
                               'Minecraft 平面图标贴图看不见了'):
                    self.assertNotIn('同材质延续纹路', mc_hook.inject(dict(prompt=prompt, host=host, cwd=folder)))
            request = dict(prompt='侧盖内侧的纹理需要重画', host='dsh', cwd=folder)
            self.assertFalse(mc_hook.inject(request))
            (Path(folder)/'fixture.bbmodel').touch()
            self.assertIn('同材质延续纹路', mc_hook.inject(request))

    def test_creature_brief_excludes_generic_models_and_code_only_work(self):
        for host in ('dsh', 'codex'):
            for prompt in ('Minecraft 做一只驮兽', 'Blockbench 给一条飞龙做全套动画'):
                self.assertIn('生物制作经验', mc_hook.inject(dict(prompt=prompt, host=host)), prompt)
            for prompt in ('Blockbench 做一套家具模型', 'Minecraft 给一只动物注册动画控制器',
                           'Minecraft 制作一条铁轨模型', 'Minecraft 只改贴图，动物模型的内侧有断纹'):
                self.assertNotIn('生物制作经验', mc_hook.inject(dict(prompt=prompt, host=host)), prompt)

    def test_mob_family_is_about_shape_not_style_or_mechanics(self):
        for host in ('dsh', 'codex'):
            for prompt in ('做一只寒冰幻翼', '烈焰苦力怕', 'Minecraft 照着原版的模型做扩展',
                           'Minecraft 给原版守卫者做个深渊变种', 'Minecraft 做个冰霜骷髅的模型',
                           'Minecraft 照着原版的狼做一只冰狼', 'Minecraft 给树蛙做个荒原亚种',
                           'Minecraft 原版幻翼的模型不像了', 'Minecraft 一眼看不出是同一个家族的生物',
                           'Minecraft 做烈焰苦力怕的模型，给它配爆炸音效', '制作一只穿盔甲的苦力怕模型',
                           '做个冰霜苦力怕和它的全套动作', 'Minecraft 给狼做一个极地变体',
                           'Minecraft 按原版狼做冰狼', 'Minecraft 外形主要参考原版蝙蝠',
                           '做一只寒冰幻翼，另外给火龙，只做动画', '按原版的模型做扩展，比如寒冰幻翼、烈焰苦力怕'):
                trace = {}
                text = mc_hook.inject(dict(prompt=prompt, host=host, ttl=0), trace)
                self.assertIn('先查原模型', text, prompt)
                self.assertIn('认不出家族就返工', text, prompt)
                self.assertTrue(all(t in prompt.casefold() for t in trace['direct']['mob_family']))
                if '扩展' in prompt:
                    self.assertNotIn('api', trace['direct'])
            for prompt in ('做一个原版风格的原创飞行生物模型', '只改烈焰苦力怕的爆炸半径',
                           '给幻翼模型加粒子', '制作苦力怕图标', '只修原版模型的注册代码',
                           '只改寒冰幻翼模型的贴图', '给潜影贝制作音效', '查模型扩展名是什么',
                           '只借幻翼的行为设计新生物', '制作原版物品模型变体', '召唤一只苦力怕',
                           '制作一套脚步声变体', '给玩家制作一套烈焰苦力怕盔甲模型',
                           '做个原版箱子模型', '制作一个水晶剑模型变体', '只改苦力怕模型的动画',
                           '只改苦力怕模型上的发光特效', '什么是幻翼', '介绍一下苦力怕', '如何防止苦力怕', '制作村民交易表',
                           '做个烈焰苦力怕，但是只借自爆机制，造型完全原创', '给原版狼做个冰霜变体，只需要改贴图'):
                text = mc_hook.inject(dict(prompt='Minecraft ' + prompt, host=host, ttl=0))
                self.assertNotIn('先查原模型', text, prompt)

    def test_bare_asset_mechanism_requires_minecraft_context(self):
        with patch.object(mc_hook.env, 'detect', return_value=dict(minecraft=True, versions=[], loaders=[])):
            for phrase, expected in [('年龄比例', '归一化尺度'), ('地面接触', '支撑足'), ('脚滑', '接触点')]:
                request = dict(prompt=phrase, host='dsh')
                self.assertEqual(mc_hook.inject(request), '')
                self.assertIn(expected, mc_hook.inject(dict(request, cwd=str(ROOT))))

    def test_gameplay_progress_does_not_imply_pose_or_material_work(self):
        for prompt, absent in (
            ('Minecraft 修复盾牌破裂时战利品', '独立冻结'),
            ('Minecraft 角色游泳时降低耐力', '实际发力面'),
            ('Minecraft 攀爬消耗耐力', '抓点可达性'),
            ('Minecraft 新增齿轮合成配方', '连杆长度'),
            ('Minecraft 添加翅膀物品，让玩家起飞', '翼尖轨迹'),
            ('Minecraft 显示玩家成年等级', '归一化尺度'),
            ('Minecraft 破裂音效', '独立冻结'),
        ):
            text, _ = self.run_prompt(prompt)
            self.assertNotIn(absent, text)

    def test_return_ticket_is_not_machine_motion(self):
        text, _ = self.run_prompt('Minecraft 添加回程车票物品')
        self.assertNotIn('工作行程', text)

    def test_bilingual_intent_and_direct_context(self):
        text, trace = self.run_prompt('请在 Fabric 模组里给机器添加 ItemStack 存储并右键打开 Screen。')
        self.assertIn('[Minecraft Modding Knowledge]', text)
        self.assertIn('add', trace['intents'])
        self.assertTrue(trace['selected'])
        self.assertTrue(all(entry['source'].startswith(('references/', 'SKILL.md')) for entry in trace['selected']))

    def test_implicit_relations_and_explanations(self):
        text, trace = self.run_prompt('Minecraft 模组里做能存储物品、右键打开界面的机器。')
        self.assertTrue(trace['selected'])
        for item in trace['selected']:
            self.assertIn(item['summary'], text)
        self.assertTrue(all('score' in item and 'matched' in item for item in trace['candidates']))
        self.assertIn('来源：references/', text)
        self.assertTrue(trace['timings_ms']['total'] >= 0)

    def test_budget_and_session_deduplication(self):
        with TemporaryDirectory() as cache, patch.dict(os.environ, MC_HOOK_CACHE=cache):
            request = dict(prompt='Minecraft BlockEntity Tick 存储 GUI 网络同步', host='codex',
                           cwd=str(ROOT), session_id='same-session', budget=140)
            first = mc_hook.inject(request)
            second = mc_hook.inject(request)
            self.assertLessEqual(mc_hook.env.cost(first), request['budget'])
            self.assertTrue(first)
            self.assertNotEqual(second, first)
            self.assertLessEqual(mc_hook.env.cost(second), request['budget'])

    def test_version_filter_respects_project_and_target(self):
        environment = dict(minecraft=True, root='fixture', fingerprint='x', versions=['1.21.1'],
                           loaders=['neoforge'], java=[], mappings=[], libraries=[], modules=[])
        with patch.object(mc_hook.env, 'detect', return_value=environment):
            text, trace = self.run_prompt('Minecraft 26.4 NeoForge BlockEntity 注册迁移', cwd=str(ROOT))
        self.assertTrue(text)
        self.assertEqual(trace['environment']['versions'], ['1.21.1'])

    def test_migration_target_does_not_depend_on_last_mention(self):
        for query in ('从 Fabric 1.21.1 迁移至 26.4 NeoForge，旧工程是 Fabric 1.21.1',
                      '迁移到 NeoForge 26.4，原工程用 Fabric 1.21.1',
                      'Fabric 1.21.1 → NeoForge 26.4，保留 Fabric 1.21.1 的行为',
                      'port to NeoForge 26.4 from Fabric 1.21.1'):
            _, trace = self.run_prompt('Minecraft 模组迁移 ' + query)
            self.assertEqual(trace['targets'], {'versions': ['26.4'], 'loaders': ['neoforge']}, query)
        _, trace = self.run_prompt('Minecraft 模组对比 Fabric 1.21.1 和 NeoForge 26.4 的注册')
        self.assertEqual(trace['targets'], {'versions': [], 'loaders': []})

    def test_actual_jsonl_process_fail_open_and_stdout(self):
        completed = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(ROOT / 'scripts/mc_hook.py')],
                                   input=json.dumps({'prompt': 'Python CSV parser', 'host': 'codex'}),
                                   encoding='utf8', capture_output=True, cwd=ROOT, timeout=5)
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(completed.stdout, '')
        self.assertEqual(completed.stderr, '')
        invalid = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(ROOT / 'scripts/mc_hook.py')],
                                 input='{', encoding='utf8', capture_output=True, cwd=ROOT, timeout=5)
        self.assertEqual(invalid.returncode, 0)
        self.assertEqual(invalid.stdout, '')


if __name__ == '__main__':
    unittest.main()
