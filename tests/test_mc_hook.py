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
            self.assertIn('连续色面先试整面表达', text, prompt)
            self.assertIn('花瓣默认先画整朵花冠', text, prompt)
            self.assertIn('浅展花优先用连续透明纹理', text, prompt)
            self.assertIn('杯状包合或独立运动仍分件', text, prompt)
        text, _ = self.run_prompt('Minecraft 圆盘合成配方')
        self.assertNotIn('盘状裁切', text)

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
