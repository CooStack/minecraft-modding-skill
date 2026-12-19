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

    def test_explicit_opt_out_skips_automatic_recall(self):
        for host in ('codex', 'dsh'):
            for limit in ('建模不许参考该 Skill', '不要使用这个技能', '建模禁止参考 $minecraft-modding-guide', '建模不允许参考该技能'):
                with patch.object(mc_hook.env, 'detect') as detect:
                    self.assertEqual(mc_hook.inject(dict(prompt='Minecraft 负重步态，' + limit, host=host, cwd=str(ROOT))), '')
                    detect.assert_not_called()

    def test_skill_maintenance_is_not_mod_development(self):
        for host in ('codex', 'dsh'):
            for prompt in ('修改当前工作区的 minecraft-modding-guide 技能，恢复 Minecraft 离屏测试端启动。用例包括 Fabric、NeoForge 和旧服务。',
                           '我怀疑模型指导，建模指导中混入了降质模型，导致严重误导了智能体，我要求你对MC开发 参考相关，指导相关的内容进行审查',
                           'MC 建模指南里的贴图和动画规则有问题，检查检索代码',
                           '请审查 MC 开发参考和特效指导，找出误导性描述',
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

    def test_motion_cues_beat_incidental_animation(self):
        for phrase in ('给长枪做有打击感的挥击动画', '挥击动画怎么做', '设计火铳开火动画，表现明显的后坐力'):
            _, trace = self.run_prompt('MC ' + phrase)
            first = trace['selected'][0]
            self.assertEqual(first['title'], '动画的节奏与爆发力', phrase)
            self.assertTrue(first['matched'] and all(t in phrase for t in first['matched']))
            self.assertFalse({'micro_motion', 'particle', 'model'} & {c['domain'] for c in trace['selected']})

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
            self.assertIn('零重面不能排除斜穿', text, prompt)
            self.assertIn('始终完全不可见可保留', text, prompt)
            self.assertIn('同骨邻件不能跳过', text, prompt)

    def test_cutout_is_not_a_replacement_for_depth_or_clipping_checks(self):
        for subject in ('花瓣边缘像方齿', '披风破口用透明裁边', '翼膜收尖'):
            text, _ = self.run_prompt('Minecraft ' + subject)
            self.assertIn('面内收尖先试透明裁边', text, subject)
            self.assertIn('离面翻折保留几何', text, subject)
        text, _ = self.run_prompt('Minecraft 调整屏幕抗锯齿')
        self.assertNotIn('面内收尖', text)

    def test_form_context_is_about_shape_not_object_names(self):
        for prompt in ('Minecraft 盆栽建模', 'Blockbench 制作提起来的布袋模型', 'Minecraft 屋檐模型太有拼装感'):
            text, _ = self.run_prompt(prompt)
            self.assertIn('部件齐全也可能读错状态', text, prompt)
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
            self.assertIn('不把整朵花等同于单张平面', text, prompt)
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
            self.assertIn('单件比例不代替接点', text, prompt)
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
                               'Minecraft 画个铜怀表',
                               'Minecraft 做个轻巧的风筝背包图标，带银杏纹',
                               'Minecraft 只做一张背包图标',
                               'Minecraft 素面的路牌图标',
                               'Minecraft 设计一枚厚重的铸铜怀表物品图标'):
                    trace = {}
                    text = mc_hook.inject(dict(prompt=prompt, host=host, cwd=empty), trace)
                    self.assertIn('一句话起稿', text, prompt)
                    self.assertIn('素面不加花', text, prompt)
                    self.assertFalse({'storage', 'item'} & trace['direct'].keys(), prompt)
                for prompt in ('Minecraft 注册配方序列器', 'Minecraft 调整物品库存但不改图标',
                               'Minecraft 注册物品图标加载器', 'Minecraft 图标路径怎么配置', 'Minecraft 画一个流程图',
                               'Minecraft 做一个提高性能的模组', 'Minecraft 物品图标不显示', '画一个静态图标'):
                    self.assertNotIn('一句话起稿', mc_hook.inject(dict(prompt=prompt, host=host, cwd=empty)), prompt)
                text = mc_hook.inject(dict(prompt='Minecraft 物品图标只换色，保留轮廓', host=host, cwd=empty))
                self.assertIn('指定区域外不动', text)
                self.assertNotIn('一句话起稿', text)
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
