import json
from pathlib import Path
import re
import subprocess
import sys

import pytest

root = Path(__file__).resolve().parents[1]


def read_cases(*args):
    result = subprocess.check_output([sys.executable,'-B','-X','utf8',str(root/'scripts/mc_ideas.py'),*args,'--json'],encoding='utf8')
    return [json.loads(s) for s in result.splitlines()]


def test_query_errors_point_to_the_option_to_fix():
    for args, expected in [
        (['-v','guide','库存','--limit','0'], ('--limit','1–44','收到 0')),
        (['-v','guide','-m','create'], ('guide','需要检索词')),
        (['-v','topics','-m','create'], ('topics','去掉 -m')),
        (['-v','experience','库存','--focus','texture'], ('experience','去掉 --focus')),
        (['-v','coverage','库存'], ('coverage','去掉检索词')),
        (['-v','26.4','库存','--focus','texture'], ('--focus texture','--focus all')),
    ]:
        result = subprocess.run([sys.executable,'-B','-X','utf8',str(root/'scripts/mc_ideas.py'),*args],
                                capture_output=True, encoding='utf8')
        assert result.returncode == 2 and not result.stdout
        error = result.stderr.splitlines()[-1]
        assert all(part in error for part in expected), error
    assert read_cases('-v','guide','no_match_3adc72bf','--limit','1') == [{'hits':0}]


def test_work_face_guide_uses_the_same_scope_as_automatic_retrieval():
    title = '末端落点与工作面分开验'
    for phrase in ('出拳时拳底还朝下', '机械臂动画，夹具换向后夹持面贴平工件'):
        assert read_cases(phrase, '-v', 'guide', '--limit', '1')[0]['section'] == title
    for phrase in ('IK 只要求球心到位，方向无关', '方块放置朝向', '贴地粒子动画'):
        assert all(hit.get('section') != title for hit in read_cases(phrase, '-v', 'guide'))


def test_tinted_ramp_guide_follows_shading_not_palette_controls():
    for mode in ('guide', 'experience'):
        for prompt, expected in [('给青釉灯的次亮面加暖反光', True), ('像素贴图怎么藏色', True),
                                 ('设计一套像素调色板', True), ('隐藏色板按钮，给木纹贴图加一点藏色', True),
                                 ('隐藏色板按钮', False), ('收藏色卡', False), ('只检查贴图尺寸', False),
                                 ('只改像素调色板的隐藏色板按钮代码', False), ('只导出像素调色板', False),
                                 ('隐藏像素调色板按钮', False),
                                 ('只改像素调色板的导出路径', False), ('不用藏色，只改贴图尺寸', False)]:
            hits = read_cases(prompt, '-v', mode)
            assert any('#按明暗位置藏色' in hit.get('evidence', '') for hit in hits) == expected, (prompt, hits)


def test_gameplay_review_in_manual_guide():
    for positive, adjacent, section in [
        ('喷壶物品提示全是固定教学', '首次使用只播放一次音效', '首次使用与物品提示'),
        ('盐丘的矿脉实产和生成高度', '修改火花生成高度', '世界生成看实产与连续剖面'),
        ('珊瑚礁自然生成频率', '修复怪物自然生成后不攻击', '世界生成看实产与连续剖面'),
        ('坐骑攻击判定打不到脚边', '只改坐骑音效', '还原攻击输入与命中边界'),
        ('原版方块重复加入创造栏', '只改原木的燃烧时间', '按注册表和键定位条目来源'),
    ]:
        assert read_cases(positive, '-v', 'guide', '--limit', '1')[0]['section'] == section
        assert all(h.get('section') != section for h in read_cases(adjacent, '-v', 'guide'))


@pytest.mark.parametrize('original,transfer,adjacent,anchor,signal', [
    ('图标 工具 剪影 原版', '检查铆钉锤图标的握柄和接头', '工具图标只换色',
     '#工具图标的轴线与接点', '套孔偏一格'),
    ('原版工具纹理换色', '沿用原版物品图层再换色', '自制徽章图标只换色',
     '#原件与派生变体', '非目标区域不变'),
    ('矿洞的冰锥太多了，砍掉一半', '林下藤蔓太密，减少一半', '减少矿洞冰锥攻击特效的密度',
     '#地形与自然生成', '只缩短不减根'),
    ('高原坡太陡，改成缓坡', '丘陵缓升到台地', '模型的肩部太陡',
     '#地形与自然生成', '平地夹断崖'),
    ('试炼 刷怪笼 探索 宝箱', '沙漠遗迹里的宝箱打不开', '只调宝箱奖励概率',
     '#从入口走到交战和领奖', '留表缺箱'),
    ('地形 自然生成 分布 取样', '从出生点走了很远也找不到峡谷', '只改峡谷的最大深度',
     '#探索时能否遇到', '首个遮挡'),
    ('雪巨人音效怎么又变成弹橡皮筋的音效了', '齿轮声又变成电子音了', '做个弹橡皮筋的音效',
     '#跨事件复现误听', '最终编码'),
])
def test_player_feedback_reaches_specific_checks(original, transfer, adjacent, anchor, signal):
    for mode in ('guide', 'experience'):
        for prompt in (original, transfer):
            hit, = read_cases(prompt, '-v', mode, '--limit', '1')
            assert anchor in hit.get('evidence', '') and signal in hit['check'], hit
            assert all(term in prompt for term in hit['matched'])
        assert not any(anchor in h.get('evidence', '') for h in read_cases(adjacent, '-v', mode))


@pytest.mark.parametrize('title,original,transfer,adjacent,signal', [
    ('跨阶和转角要连续通过', '矿洞楼梯下不去，走到横梁就卡头', '驮兽走过桥洞总被卡住', '只改台阶的贴图', '首次受阻'),
    ('连接件按最终邻居复验', '塔楼栅栏没有连起来', '管道换朝向后连接方向错了', '栏杆断开的图标', '放置顺序'),
    ('洞穴总量相同也可能沿轴重复', '高山洞穴出现笔直竖井', '溶洞出现多层重合的轮廓', '调整竖井电梯速度', '最长空段'),
    ('追击看交会时机和途中接触', '俯冲总打不中持续横移的玩家', '高速冲锋穿过目标没伤害', '只调整冲锋的伤害数值', '同速晚变向'),
    ('展示物跟谁走以及何时脱离', '转盘上九格同种物品只显示一个', '传送带上的货物没有跟着移动', '只做货架物品总数的汇总显示', '固定时间换视角'),
    ('领取实收和加工奖励分账', '快捷转移部分取出经验重复发', '漏斗提取后再拆除会多发奖励', '只改领取奖励的音效', '部分领取'),
])
def test_result_checks_use_the_same_cues_in_manual_and_host_routes(title, original, transfer, adjacent, signal):
    for mode in ('guide', 'experience'):
        for phrase in (original, transfer):
            hit, = read_cases(phrase, '-v', mode, '--limit', '1')
            assert hit.get('section') == title and signal in hit['check'], hit
            assert all(cue in phrase for cue in hit['matched'])
        assert all(h.get('section') != title for h in read_cases(adjacent, '-v', mode))


def test_result_cues_preserve_scope_when_searching_short_phrases():
    for term, signal in [('跨阶净空', '首次受阻'), ('连接缺段', '放置顺序'), ('洞壁重合', '最长空段'),
                         ('逐槽展示', '固定时间换视角'), ('冲锋漏判', '同速晚变向'), ('部分取货', '部分领取')]:
        hit, = read_cases(term, '-v', 'experience', '--limit', '1')
        assert signal in hit['check'] and all(cue in term for cue in hit['matched'])
    for mode in ('guide', 'experience'):
        hits = read_cases('守卫冲锋，穿过目标没有造成伤害；快捷转移时，经验会重复发', '-v', mode, '--limit', '2')
        assert {h['section'] for h in hits} == {'追击看交会时机和途中接触', '领取实收和加工奖励分账'}
        assert not any('累计加工' in h.get('decision', '') for h in read_cases('只改领取结算的音效', '-v', mode))


def test_combined_feedback_keeps_each_decision():
    text = '工具图标，试炼大厅太小，出生点附近找不到山脉，音效像发动机'
    hits = read_cases(text, '-v', 'guide', '--limit', '4')
    assert {n for h in hits for n in h['clauses']} == {1, 2, 3, 4}
    assert all(any(anchor in h.get('evidence', '') for h in hits) for anchor in (
        '#工具图标的轴线与接点', '#从入口走到交战和领奖', '#探索时能否遇到', '#跨事件复现误听'))
    for phrase in ('禁止外部参照，画个镐子图标', '不能参考任何外部素材，画个镐子图标', '不得使用任何外部参考，画个镐子图标',
                   '禁止查找任何外部参考，画个锤子图标', '禁止外部参照，画个锤子手持图',
                   '只按题面文字画铁镐图标，禁止查看任何外部参考', '禁止使用外部图片，画个镐子图标'):
        assert read_cases(phrase, '-v', 'guide') == [{'hits': 0}]
    for phrase in ('森林中僵尸自然生成频率太高', '村庄位于森林群系，降低僵尸生成频率', '调整森林群系中的昆虫自然生成频率'):
        assert not any(h.get('section') == '世界生成看实产与连续剖面' for h in read_cases(phrase, '-v', 'guide'))
    for mode in ('guide', 'experience'):
        hits = read_cases('设计镐子图标，刃口朝向要对', '-v', mode)
        assert '#工具图标的轴线与接点' in hits[0]['evidence']
        assert not {'末端落点与工作面分开验', '模型交付执行七项独立验收'} & {h['section'] for h in hits}


@pytest.mark.parametrize('phrase,expected', [
    ('原版铁镐图标只换颜色', '重划保护区'),
    ('沿用原版剑图标，木柄不变，只换色', '重划保护区'),
    ('木棍的纹理改成冰的纹理，不然太像钻石装了', '易混近邻'),
    ('从零原创带染色宝石的原版风格剑图标', '头型覆盖前后'),
    ('降低森林中灌木的自然生成频率', '计数单位'),
    ('沼泽里地衣覆盖率减半', '按合格表面量覆盖率'),
    ('洞顶藤蔓太长，只缩短单体长度', '单体长度'),
    ('让山谷两侧改成缓坡', '相邻高差'),
])
def test_neighboring_art_and_terrain_decisions(phrase, expected):
    hit, = read_cases(phrase, '-v', 'guide', '--limit', '1')
    assert expected in hit.get('decision', ''), hit


def test_studies():
    cards=json.loads((root/'references/community/studies.json').read_text(encoding='utf8'))
    assert len(cards)==len({c['id'] for c in cards})==44
    assert all(c[k] for c in cards for k in 'topic flow extension texture model animation idea test sources'.split())
    assert 'animation' in read_cases('-m','create','-v','1.21.1','--focus','animation')[0]
    assert 'idea' in read_cases('堵塞','-v','1.21.1','--focus','idea')[0]
    assert read_cases('-m','create','-v','26.4')==[{'hits':0}]


def test_comparisons():
    rows=json.loads((root/'references/community/manifest.json').read_text(encoding='utf8'))
    expected={r['id'] for r in rows if r['mc']=='26.4'}
    results=read_cases('的','-v','26.4','--limit','44')
    assert all('comparison' in r and 'idea' not in r for r in results)
    for key in expected:
        assert read_cases('-m',key,'-v','26.4')[0]['mod']==key


def test_topics():
    result = read_cases('手持物消失', '-v', 'topics', '--limit', '1')[0]
    assert result['doc'] == 'geckolib/occultism.md'
    hits = read_cases('foliot_transporter arm_right', '-v', 'topics')
    assert any(h['doc'] == 'geckolib/tracks.md' and h['sources'] for h in hits)
    for hit in hits:
        lines = (root/'references/community'/hit['doc']).read_text(encoding='utf8').splitlines()
        assert 1 <= hit['line'] <= len(lines)
        assert hit['matched'] and hit['excerpt']
        assert all(url in lines[hit['line']-1] for url in hit['sources'])
    assert read_cases('no_match_3adc72bf', '-v', 'topics') == [{'hits':0}]


def test_entity_overlay_topic_and_experience():
    topic = 'geckolib/entity-overlays.md'
    for query in ('原版正常但模组生物不显示', '冻住了只有粒子', '附加层没走', '换机位冰壳漂移'):
        hit, = read_cases(query, '-v', 'topics', '--limit', '1')
        assert hit['doc'] == topic and query in hit['excerpt']
        for mode in ('guide', 'experience'):
            card, = read_cases(query, '-v', mode, '--limit', '1')
            assert topic in card['evidence'] and topic in card['decision']
    for query in ('铜锈贴面只在部分实体上显示', '甲片上的护盾只有一种模型缺层',
                  'HUD图标正常，实体身上冰壳不显示', '实体覆盖层串姿', '附加层缺失'):
        assert topic in read_cases(query, '-v', 'guide', '--limit', '1')[0]['evidence']
    for query in ('护盾只在屏幕边缘显示受击方向', '只修物品栏附加层不显示', '只做冰壳破裂粒子',
                  '原版正常但模组生物没有掉落物', '只做冰壳消失的粒子'):
        assert all(topic not in hit.get('decision', '') for hit in read_cases(query, '-v', 'guide'))


def test_experience_routes_by_relationship_not_sample():
    for phrase,domain in [('行囊满仓只接收部分余量','gameplay'),('音效风格 动作衔接','media'),
                          ('升级后可选依赖缺失','engineering'),('UV texel','media')]:
        hit, = read_cases(phrase,'-v','experience','--limit','1')
        assert hit['doc']==f'experience/{domain}.md' and hit['matched']
        assert all(hit[k] for k in ('decision','evidence','boundary','check'))
    for phrase in ('no_match_3adc72bf','Cobblemon'):
        assert read_cases(phrase,'-v','experience')==[{'hits':0}]
    assert all(hit['doc']!='experience/engineering.md' for hit in read_cases('输出 堵塞','-v','experience'))


def test_experience_mixed_request_reaches_both_decisions():
    hits = read_cases('音效风格 动作衔接','-v','experience','--limit','2')
    assert {word for hit in hits for word in hit['matched']} >= {'音效风格','动作衔接'}
    for hit in hits:
        lines = (root/'references'/hit['doc']).read_text(encoding='utf8').splitlines()
        assert lines[hit['line']-1]=='## '+hit['section']


def test_scope_and_relevance_are_shared_with_automatic_recall():
    for mode in ('guide', 'experience'):
        assert read_cases('审查 MC 建模指导中的误导案例', '-v', mode) == [{'hits': 0}]
        for phrase in ('优化 Minecraft Guide 的验证策略，按需选择游戏内测试', 'MC 仅调整背包模型的注释', '只翻译蓄力战锤的物品名'):
            assert read_cases(phrase, '-v', mode) == [{'hits': 0}]
        for phrase in ('服务端 GameTest 回归入口', '只用单元测试验证伤害公式，别启动客户端'):
            hits = read_cases(phrase, '-v', mode)
            assert hits[0]['section'] == '按受影响的结果选证据', hits
            assert not {'随功能准备游戏内快速回归入口', '模组测试端的准备与核验'} & {h['section'] for h in hits}
        assert read_cases('在游戏里验证用按键打断施法', '-v', mode, '--limit', '1')[0]['section'] == '随功能准备游戏内快速回归入口'
        for prompt, expected in (('做一个精密怀表模型', '先辨认材质变化还是结构变化'),
                                 ('长枪挥击动画要有打击感', '动画的节奏与爆发力'),
                                 ('霜冻光环效果，晶体从地面向四周蔓延', '特效力度与焦点'),
                                 ('命中后盾面出现一圈扩散的涟漪', '特效力度与焦点')):
            hits = read_cases(prompt, '-v', mode)
            assert expected in {h.get('section') for h in hits[:2]}, (mode, prompt, hits)
            assert all(h['doc'] == 'experience/media.md' for h in hits), (mode, prompt, hits)
            assert not {'附着位置与过渡要连着主体看', '从处境推断整体形态', '同时成立的动作要有归属'} & {h['section'] for h in hits}
            assert all(t in prompt for h in hits for t in h['matched'])
        for prompt in ('挥击只改伤害倍率', '调整护盾抵扣伤害', '药水效果持续半分钟', '机器面板显示库存'):
            assert not any(h.get('doc') == 'experience/media.md' for h in read_cases(prompt, '-v', mode)), prompt


def test_guide_does_not_promote_cross_word_fragments_or_incidental_actors():
    for phrase, section in (('机器菜单显示库存数量', '界面展示和实际操作由谁确认'),
                            ('物品配方的输出数量', '配方预览不得提前结算'),
                            ('磨粉机只在有电时保留加工进度', '加工中断后能否沿用旧进度')):
        hits = read_cases(phrase, '-v', 'guide')
        assert hits[0]['section'] == section, (phrase, hits)
        assert not any({'示库', '留加', '的输', '面显'} & set(h['matched']) for h in hits)
    assert read_cases('长枪的挥击动作只做伤害判定', '-v', 'guide') == [{'hits': 0}]


def test_one_sentence_art_guidance_transfers_and_respects_limits():
    for mode in ('guide', 'experience'):
        for prompt in ('Minecraft 做一个会唱歌的风铃模组', '做个轻巧的风筝背包图标，带银杏纹', '画个铜怀表',
                       '画一枚厚重的铸铜怀表物品图标', '画一件蓝布穿过铜环的像素画', '做一块无字的素色路牌贴图'):
            hit, = read_cases(prompt, '-v', mode, '--limit', '1')
            assert '#一句话起稿' in hit.get('evidence',''), (prompt,hit)
            assert '素面不加花' in hit['boundary'] and '主题纹样' in hit['decision']
            assert all(t in prompt for t in hit['matched'])
        for prompt in ('背包图标只换色', '只改木纹，被背带挡住的上下两段都要统一'):
            hit, = read_cases(prompt, '-v', mode, '--limit', '1')
            assert '遮挡后再露出' in hit['decision'] and '指定区域外不动' in hit['boundary']
        for prompt in ('做一个服务端优化模组', '不要画图标，只改库存'):
            assert not any('#一句话起稿' in h.get('evidence','') for h in read_cases(prompt, '-v', mode))


def test_experience_reaches_asset_authoring_check_and_boundaries():
    for prompt, expected, boundary in (
        ('鲸尾推进', '迎流面积', '固定翼滑翔'),
        ('陶罐开裂后等待', '独立冻结', '有铰链'),
        ('倒退爬行', '接触点', '按实际方向'),
        ('幼象跟随成年象', '归一化尺度', '可更粗'),
        ('比较成年与幼体的发育比例', '归一化尺度', '可更粗'),
        ('为一只动物制作全套动画', '生物制作经验', '物种特征'),
        ('年龄比例', '归一化尺度', '可更粗'),
        ('地面接触', '接触点', '按实际方向'),
        ('无眼睑动物的表情', '复位条件', '无眼睑'),
    ):
        hit, = read_cases(prompt, '-v', 'experience', '--limit', '1')
        assert expected in hit['decision'] and boundary in hit['boundary'], (prompt, hit)


def test_mob_family_manual_search():
    for mode in ('guide', 'experience'):
        for q in ('寒冰幻翼', '做一只烈焰苦力怕', '照着原版的模型做扩展', '基于原版的潜影贝做火山亚种',
                  '做个冰霜苦力怕和它的全套动作', '给狼做一个极地变体'):
            hit, = read_cases(q, '-v', mode, '--limit', '1')
            assert '先查原模型' in hit['decision'] and '#原型与家族辨识' in hit['evidence'], (q, hit)
            assert all(term in q for term in hit['matched'])
        for q in ('只改苦力怕的伤害', '做一只原版画风的原创生物模型', '给幻翼画个物品图标',
                  '只改苦力怕模型上的发光特效', '制作一个水晶剑模型变体', '什么是幻翼'):
            assert not any('先查原模型' in h.get('decision', '') for h in read_cases(q, '-v', mode))


def test_asset_briefs_in_manual_search():
    hit, = read_cases('不要扑翼只做滑翔', '-v', 'experience', '--limit', '1')
    assert '滑翔' in hit['matched'] and '扑翼' not in hit['matched']
    for mode in ('guide', 'experience'):
        for phrase in ('惯性', '急停', '起飞'):
            hit, = read_cases(phrase, '-v', mode, '--limit', '1')
            assert '#惯性与承重检查' in hit.get('evidence', ''), hit
        for phrase in ('颈部抬起时，露出来的部分没有纹理', '抽屉拉开才看见内壁贴图太粗糙', '仰视时底面纹理断纹'):
            hit, = read_cases(phrase, '-v', mode, '--limit', '1')
            assert '同材质延续纹路' in hit['decision'] and '异材质' in hit['decision']
            assert '始终封闭' in hit['boundary'] and '显露面验收' in hit['evidence']
        hit, = read_cases('做一只火龙模型，贴图和五个动作', '-v', mode, '--limit', '1')
        assert '生物制作经验' in hit['decision'] and all(t in '做一只火龙模型，贴图和五个动作' for t in hit['matched'])
        for phrase in ('背面显示库存数量', '不要改内壁纹理，只调整库存', '制作一套家具模型', '为动物注册动画控制器'):
            assert not any('生物制作经验' in h.get('decision','') or '显露面验收' in h.get('evidence','')
                           for h in read_cases(phrase, '-v', mode))


def test_attachment_in_design_and_critique():
    for mode in ('guide', 'experience'):
        for prompt in ('制作花杖模型', '叶子像纸片插在根茎上面', '机械翼根部过渡', '无柄叶', '直插榫'):
            hits = read_cases(prompt, '-v', mode, '--limit', '4')
            card = next((h for h in hits if '#附着位置与过渡' in h.get('evidence', '')), None)
            assert card, (mode, prompt, hits)
            assert '落点' in card['decision'] and '转向' in card['decision']
            assert '无柄叶可贴生' in card['boundary'] and '直插榫允许硬转折' in card['boundary']
            assert '侧角' in card['check'] and '裁切' in card['check']


def test_local_thickness_and_optional_detail_are_separate():
    for mode in ('guide', 'experience'):
        for prompt in ('花瓣和叶子太厚', '风帆的帆布厚薄比例', '肉质叶片的截面比例'):
            hits = read_cases(prompt, '-v', mode, '--limit', '4')
            card = next(h for h in hits if '#局部厚薄比例' in h.get('evidence', ''))
            assert '同截面片宽' in card['decision'] and '肉质叶' in card['boundary']
            assert '尖端' in card['check'] and '退回' in card['check']
        for prompt in ('花蕊不如没有', '面甲装饰抢焦'):
            hits = read_cases(prompt, '-v', mode, '--limit', '4')
            card = next(h for h in hits if '#焦点附近的细节取舍' in h.get('evidence', ''))
            assert '有无对照' in card['decision'] and '功能标识不能省略' in card['boundary']


def test_grouped_forms_and_painted_surfaces():
    for mode in ('guide', 'experience'):
        def lookup(prompt):
            return {h.get('section'): h for h in read_cases(prompt, '-v', mode, '--limit', '4')}

        form = '成组造型与层间支撑'
        paint = '同色涂装如何分层'
        for prompt in ('花冠的疏密关系', '起重桁架斜撑的层间支撑', '多层薄板轮廓粘连'):
            card = lookup(prompt)[form]
            assert '支点' in card['decision'] and '悬浮' in card['boundary'] and '斜角' in card['check']
        assert {form, paint} <= lookup('飞机的翼间支柱，机身纹理').keys()
        for prompt in ('机械甲虫同色涂装，面板接缝太抢眼', '无缝外壳的同色分层'):
            card = lookup(prompt)[paint]
            assert '搭接' in card['decision'] and '不加假缝' in card['boundary'] and '换光' in card['check']
        for prompt in ('单片玻璃只换色', '只改库存数量'):
            assert not {form, paint}.intersection(lookup(prompt))


def test_visual_counterexamples_reach_their_checks():
    for prompt, section, check in (
        ('穿过光束时柱身翻面', '世界锚定与观察者反馈', '穿越'),
        ('穿过护盾时边界跟着镜头', '世界锚定与观察者反馈', '绕行'),
        ('冲击源离屏后全局反馈消失', '世界锚定与观察者反馈', '转身'),
        ('第三人称前推时手在后撤', '双手持物与切槽过渡', '只看手臂'),
        ('玩家检视动画', '双手持物与切槽过渡', '关键部件遮挡'),
        ('拉弦时箭头偏转', '装填物与驱动', '实际出射方向'),
        ('半透明遮挡', '着色器试作与效果验证', '按介质分验'),
        ('火灭后余烟瞬间消失', '动画的节奏与爆发力', '有效寿命'),
        ('原速录像漏帧', '动画的节奏与爆发力', '先查已有原帧'),
        ('紧握时的材质辨识', '在相邻面试画不同材质', '实际尺寸'),
    ):
        hits = read_cases(prompt, '-v', 'guide', '--limit', '4')
        assert any(h.get('section') == section and check in h['check'] for h in hits), prompt
    for prompt in ('屏幕准星跟着镜头', '转身时切换物品栏', '持盾格挡'):
        assert not any(h.get('section') == '世界锚定与观察者反馈'
                       for h in read_cases(prompt, '-v', 'guide', '--limit', '4'))


def test_player_and_world_decisions_in_manual_search():
    for mode in ('guide', 'experience'):
        delivery = read_cases('从 Blockbench 工程交付原贴图并核对工程，宿主拦截写入', '-v', mode, '--limit', '4')
        assert delivery[0]['section']=='工程保存与贴图交付'
        assert '未提供时可用脚本' in delivery[0]['decision'] and '仍须走 MCP' in delivery[0]['boundary']
        assert not any('拦截' in hit['matched'] for hit in delivery)
        for phrase, anchor, criteria in (
            ('游戏内动画审查要新增效果 1. 蹲下时的动画 直接飞了', '蹲起与动作叠加', ('先蹲再做', '肩与躯干')),
            ('玩家站蹲切换时检查空手动作', '蹲起与动作叠加', ('动作中蹲下和起身', '缺层或缺段')),
            ('玩家潜行时披风错位', '蹲起与动作叠加', ('肩与躯干', '首次偏离')),
            ('动画映射到玩家手臂，游戏隐藏预览臂', '手持动作与切换', ('掌心轴点', '同源采样')),
            ('给映射臂灰模排 UV', '映射臂与正式图集', ('不占正式图集', '可见护臂')),
            ('弹弓装填石子动画', '装填物与驱动', ('空载不挂箭', '取消')),
            ('自动弩炮锁弦后延时装填', '装填物与驱动', ('弩锁住后可松手', '实际装填时刻')),
            ('拉弓时箭杆伸长', '装填与持物复核', ('实箭整支随弦移动', '父骨缩放')),
            ('藤蔓没有缠绕感', '附着位置与过渡', ('绕过背面', '环箍')),
            ('山谷中的光柱需要泛光', '传递路径与介质形态', ('横向衰减', '硬边警戒线')),
            ('体积雾太工整了', '传递路径与介质形态', ('留空', '均质介质')),
            ('能量流太暗了', '传递路径与介质形态', ('亮芯', '环境响应')),
            ('黑洞吸积盘只剩同心圆', '传递路径与介质形态', ('局部物质', '旋流')),
            ('球内画面风格突变，球外正常', '瞬时画风突变与冲击帧设计', ('可见点', '域外参照')),
            ('跨刻插值抽搐', '连续运动', ('位置和展示时间', '移动源')),
            ('起重臂猛拉吊篮', '游戏内动作专项', ('力度独立核对', '仅用户明确要求验证流畅性', '恒速不加爆发')),
        ):
            hits = read_cases(phrase, '-v', mode, '--limit', '4')
            # 动作与特效都引用「连续运动」，应在同一张命中卡内核全判据，不依赖二者次序。
            card = next((h for h in hits if '#' + anchor in h.get('evidence', '') and
                         all(c in h['decision'] + h['check'] + h['boundary'] for c in criteria)), None)
            assert card, (phrase, criteria, hits)
            assert all(t in phrase for t in card['matched'])
            assert all('迁移时复原行为' not in h.get('section', '') for h in hits)
        for phrase in ('光束伤害判定', '缠绕技能只改冷却', '手持提灯静态模型', '常驻黑白材质', '弩箭配方', '拉弓音效', '画一张弹弓图标',
                       '树叶模型，只改颜色', '给骷髅做双手持物的攻击动画', '只改激光枪模型的外观，不做特效',
                       '玩家潜行时只改移速', '狐狸蹲下起跳动画错位', '第三人称看骷髅蹲下射击动画'):
            for hit in read_cases(phrase, '-v', mode, '--limit', '4'):
                assert not any('#' + anchor in hit.get('evidence', '') for anchor in (
                    '蹲起与动作叠加', '手持动作与切换', '装填物与驱动', '附着位置与过渡', '传递路径与介质形态', '瞬时画风突变与冲击帧设计', '局部厚薄比例'))


def test_impact_style_routes():
    title = '瞬时画风突变与冲击帧设计'
    for phrase in ('红黑爆发时切换冲击帧', '黑白斩击', '保留原色的高速拉伸', '破盾瞬间局部空间错位', '画风突变', '风格化突变'):
        hits = read_cases(phrase, '-v', 'guide', '--limit', '4')
        card = next(h for h in hits if h.get('section') == title)
        assert '保留原色' in card['decision'] and '常驻' in card['boundary']
        assert 'vfx-review.md#' + title in card['evidence']
    for phrase in ('常驻水墨材质', '给盔甲换成红色', '红黑爆发', '超新星爆炸特效'):
        assert all(h.get('section') != title for h in read_cases(phrase, '-v', 'guide', '--limit', '4'))


def test_visual_intent_and_probe_coverage():
    def routes(prompt):
        return {h.get('section') for h in read_cases(prompt, '-v', 'guide', '--limit', '4')}

    probe = '着色器试作与效果验证'
    assert probe in routes('黑洞 空间扭曲')
    assert probe in routes('热浪 屏幕空间折射')
    assert probe in routes('着色器画面验收 有没有穿帮')
    assert probe not in routes('只给界面按钮换色')
    assert '特效交付与连续性' in routes('特效验收 跨刻抖动')
    for query in ('特效穿帮 多机位审查', '检查飘带运动流畅性'):
        assert '特效交付与连续性' in routes(query)
    assert '特效交付与连续性' not in routes('静态图标换色')
    assert '瞬时画风突变与冲击帧设计' in routes('风格化爆炸')
    assert '世界锚定与观察者反馈' in routes('泛光硬切 半透明穿透')
    assert {'特效力度与焦点', '瞬时画风突变与冲击帧设计'} <= routes('爆炸特效 风格化突变')
    # 普通特效按入口读到下一同级标题，不能顺带注入整段镜头和冲击帧示例。
    text = (root/'references/vfx-review.md').read_text(encoding='utf8')
    main = text.split('## 判断目标与完成度\n', 1)[1].split('\n## ', 1)[0]
    for title in ('第一人称镜头反馈', '瞬时画风突变与冲击帧设计'):
        assert f'](#{title})' in main and f'\n## {title}\n' in text


def test_visual_guide_ranks_the_requested_decision_and_keeps_mixed_scopes():
    for prompt, expected in (
        ('做一个黑洞特效', {'特效力度与焦点', '着色器试作与效果验证', '世界锚定与观察者反馈'}),
        ('设计一个三维护盾特效', {'特效力度与焦点', '世界锚定与观察者反馈'}),
        ('用着色器做一个爆炸特效', {'特效力度与焦点', '着色器试作与效果验证'}),
        ('做一只发光水母模型和触须特效', {'生物制作从真实部件和动作选样', '特效力度与焦点'}),
        ('不要简化模型和特效', {'先辨认材质变化还是结构变化', '特效力度与焦点'}),
        ('给武器做粒子特效', {'特效力度与焦点'}),
        ('爆炸特效穿帮', {'特效交付与连续性'}),
    ):
        hits = read_cases(prompt, '-v', 'guide', '--limit', '4')
        assert expected <= {h.get('section') for h in hits[:3]}, (prompt,hits)
        assert all(h['doc'] == 'experience/media.md' and h['section'] not in (
            '声音要分清尝试与成功', '重面与可见穿模分开检查') for h in hits), (prompt,hits)
        assert all(term in prompt for h in hits for term in h['matched']), (prompt,hits)
    hits = read_cases('着色器关闭后，传送门特效怎样降级', '-v', 'guide')
    assert any(h.get('section') == '门、天空、粒子与后处理如何降级？' for h in hits)
    hits = read_cases('给武器做粒子特效和击中音效，还需同步到附近玩家', '-v', 'guide')
    assert {'特效', '音效', '同步'} <= {t for h in hits for t in h['matched']}
    for prompt, omitted in (('建模与动画不要省略细节，特效不做', '特效'), ('不要模型，只做特效', '模型')):
        hits = read_cases(prompt, '-v', 'guide')
        assert hits and all(omitted not in t for h in hits for t in h['matched']), (prompt,hits)


def test_thickness_does_not_assume_floral_parts_or_materials():
    for mode in ('guide', 'experience'):
        for prompt in ('翼膜收尖', '风帆的帆布厚薄比例', '制作厚重的铸铁花瓣模型', '机械风车叶片建模'):
            hits = read_cases(prompt, '-v', mode)
            assert any('同截面片宽' in h.get('decision','') for h in hits), (prompt,hits)
            assert all('花冠' not in str(h) for h in hits), (prompt,hits)
        hits = read_cases('花瓣的厚薄比例和侧影', '-v', mode)
        assert {'薄片先验局部厚薄比例', '花冠的分件判断'} <= {h['section'] for h in hits}


def test_camera_feedback_routes():
    for phrase in ('第一人称特效附带摄像头震动', '冲刺变焦', '爆炸震屏怎么减震'):
        hits = read_cases(phrase, '-v', 'guide', '--limit', '4')
        card = next(h for h in hits if h.get('section') == '第一人称镜头反馈')
        assert '击发' in card['decision'] and '到达' in card['decision']
        assert '挥空' in card['boundary'] and '关闭' in card['boundary']
    assert not any(h.get('section') == '第一人称镜头反馈'
                   for h in read_cases('第一人称手臂握姿', '-v', 'guide', '--limit', '4'))


def test_inventory_ui_uses_visible_regions_in_manual_search():
    for prompt, expected in [('交易菜单隐藏背包槽位，只显示玩家快捷栏供取物', True),
                             ('HUD 快捷栏的背景换肤', True), ('航海日志界面显示玩家装备槽', True),
                             ('炼金台界面展示玩家背包并优化 HUD 能量计', True),
                             ('交易菜单只显示玩家背包剩余空间', False),
                             ('container screen with player inventory', True),
                             ('在容器界面里只显示玩家背包中材料总数', False),
                             ('服务端玩家背包和箱子之间转移物品', False)]:
        results = read_cases(prompt, '-v', 'guide')
        assert any(r.get('section') == '容器界面中的玩家物品栏' for r in results) == expected, prompt


def test_gui_palettes_are_searchable_by_purpose():
    for prompt, expected in [('配置页布局', True), ('设计无背包的悬赏看板界面', True),
                             ('教程书排版', True), ('调试 HUD 配色', True),
                             ('设计 HUD，快捷栏旁的倒计时', True), ('设计宠物背包界面', True),
                             ('设计传送界面，玩家快捷栏保留，目的地列表重新配色', True),
                             ('给玩家物品栏界面配色', False), ('服务端配置项默认值', False)]:
        results = read_cases(prompt, '-v', 'guide', '--limit', '4')
        assert any('gui-palettes.md' in r.get('decision', '') for r in results) == expected, prompt


def test_experience_sources_and_sections():
    folder = root/'references/experience'
    for path in folder.glob('*.md'):
        if path.stem == 'index':
            continue
        text = path.read_text(encoding='utf8')
        sections = text.split('\n## ')[1:]
        assert sections
        for section in sections:
            lines = [line for line in section.splitlines() if line.strip()]
            assert [line.split('：',1)[0] for line in lines[1:]]==['线索','判断','依据','边界','验证']
            assert all(line.partition('：')[2].strip() for line in lines[1:])
            links = re.findall(r'\]\(([^)]+)\)',lines[3])
            assert len(set(links))>=2
            for link in links:
                file,_,anchor = link.partition('#')
                source = (folder/file).resolve()
                assert source.is_relative_to(root/'references') and source.is_file()
                if anchor:
                    # 与技能入口的 Markdown 锚点检查一致，标题中的顿号等不进入链接。
                    titles = re.findall(r'^#+ (.+)$', source.read_text(encoding='utf8'), re.M)
                    assert anchor in {re.sub(r'[^\w -]', '', title.lower()).replace(' ', '-')
                                      for title in titles}, (path, link)


def test_system_experience_coverage_and_deep_cases():
    report = read_cases('-v','coverage')
    total = next(row for row in report if row['book']=='total')
    assert total['projects']==44 and total['sections']==795 and total['percent']>=80
    assert total['majority']>total['projects']/2
    books = {row['book']:row for row in report if row['book']!='total'}
    assert len([key for key in books if key!='deep-systems'])==44
    assert books['deep-systems']['sections']==8 and total['deep_systems_covered']==8
    for book,row in books.items():
        lines=(root/'references/community/handbook'/f'{book}.md').read_text(encoding='utf8').splitlines()
        headings={str(i):s[3:].strip() for i,s in enumerate(lines,1) if s.startswith('## ')}
        assert row['sections']==len(headings)==row['covered']+len(row['gaps'])
        assert all(headings[n]==title for n,title in row['gaps'].items())
        assert row['percent']==round(100*row['covered']/len(headings),2)


def test_guide_moving_portal_regression():
    prompt = '我想做一个传送门实体，对他可以移动，另一端是固定的传送门，触碰穿过玩家时会让玩家无缝传送到目标位置，传送门实体不会被传送门传送（自己的目标传送门传送）'
    hits = read_cases(prompt,'-v','guide','--limit','5')
    assert {33,49} <= {hit['line'] for hit in hits if hit['doc'].endswith('/immersiveportals.md')}
    moving=next(hit for hit in hits if hit['doc'].endswith('/immersiveportals.md') and hit['line']==49)
    ref,=moving['implementation']
    assert ref['start']<=ref['line']<=ref['end'] and 'calls' not in ref
    expanded=read_cases(prompt,'-v','guide','-m','immersiveportals','--details')
    detail=next(hit for hit in expanded if hit['line']==49)
    assert detail['snapshot']==moving['snapshot']
    entry=detail['implementation'][0]
    assert entry['symbol']==ref['symbol'] and 'checkDynamicTeleportation' in entry['calls']
    assert detail['snapshot']['sha'] in entry['url'] and entry['url'].endswith(f"#L{ref['line']}")
    for hit in hits:
        lines=(root/'references'/hit['doc']).read_text(encoding='utf8').splitlines()
        assert 1<=hit['line']<=len(lines)
        if hit['doc'].startswith('community/handbook/'):
            assert lines[hit['line']-1]=='## '+hit['section']
        assert all(hit[key] for key in ('matched','decision','boundary','check'))


def test_system_card_rows_match_handbook_chapters():
    decisions=set()
    manuals = {path.stem:{i:line[3:].strip() for i,line in enumerate(path.read_text(encoding='utf8').splitlines(),1) if line.startswith('## ')}
               for path in (root/'references/community/handbook').glob('*.md') if path.stem!='index'}
    for path in (root/'references/experience/systems').glob('*.tsv'):
        text=path.read_text(encoding='utf8'); assert not text.startswith('\ufeff')
        for row in text.splitlines():
            cols=row.split('\t'); assert len(cols)==6 and all(col.strip() for col in cols)
            project,line,terms,*_=cols; number=int(line)
            assert manuals[project][number]
            assert (project,number,cols[3]) not in decisions
            decisions.add((project,number,cols[3]))
            assert 4<=len(terms.split())<=8


def test_coverage_counts_each_source_section_once():
    sections=set()
    for path in (root/'references/experience/systems').glob('*.tsv'):
        for row in path.read_text(encoding='utf8').splitlines():
            project,line,*_=row.split('\t')
            if project!='deep-systems':
                sections.add((project,int(line)))
    assert read_cases('-v','coverage')[-1]['covered']==len(sections)


def test_guide_combines_partial_terms_with_section_context():
    hits=read_cases('让两个人一起救倒地的队友，一个中途离开，另一个继续救','-v','guide','--limit','3')
    assert any(hit['doc'].endswith('/playerrevive.md') and '施救名单' in hit['decision'] for hit in hits)
    assert read_cases('一个可以一起继续的那个','-v','guide','-m','playerrevive')==[{'hits':0}]
    for term in ('腐朽', '墓穴 装饰腐朽'):
        hit, = read_cases(term,'-v','guide','-m','yungs-better-dungeons','--limit','1')
        assert hit['line']==33 and '放置时' in hit['boundary']
    assert not any(h.get('doc','').endswith('yungs-better-dungeons.md') for h in read_cases('腐朽','-v','guide'))


def test_guide_reports_only_returned_clause_matches():
    phrase='音效风格，动作衔接；no_match_3adc72bf'
    hits=read_cases(phrase,'-v','guide','--limit','2')
    assert {i for hit in hits for i in hit['clauses']}=={1,2}
    assert hits[0]['unmatched']==['no_match_3adc72bf']
    first,=read_cases(phrase,'-v','guide','--limit','1')
    assert first['section']==hits[0]['section']
    assert len(first['unmatched'])==2


def test_guide_does_not_credit_excluded_or_foreign_uses_of_the_same_words():
    for text, excluded in [('MC 做一个法杖音效，另外给 Python 脚本添加音效', '另外给 Python 脚本添加音效'),
                           ('MC 改动画，另给法杖贴图，法杖动画保持不变', '法杖动画保持不变'),
                           ('MC 修改配方，另外修复 Guide 插件的配方示例', '另外修复 Guide 插件的配方示例')]:
        hits = read_cases(text, '-v', 'guide')
        assert hits[0]['unmatched'] == [excluded]
        assert all(text.count('，') + 1 not in h['clauses'] for h in hits)
    for mode in ('guide', 'experience'):
        hits = read_cases('MC 给角色制作爆炸特效图标', '-v', mode)
        assert hits and all('特效' not in hit['section'] for hit in hits)
        assert read_cases('MC 画个镐子图标，一切参考图都禁止查看', '-v', mode) == [{'hits': 0}]
