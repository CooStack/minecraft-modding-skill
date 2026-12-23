from pathlib import Path
import json
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import mc_hook

DESIGN = '从听觉动作制作一段音效'
REVIEW = '音效验收从误听与遮蔽定位'


@pytest.mark.parametrize('prompt,expected', [
    ('制作一段雷电音效', {DESIGN}), ('给弹簧做一段拟音', {DESIGN}),
    ('为潜行设计脚步声', {DESIGN}), ('设计门铃提示音', {DESIGN}),
    ('验收风扇循环音的接缝', {REVIEW}), ('音效混在脚步里听不清', {REVIEW}),
    ('给风扇循环音做验收', {REVIEW}), ('声音太薄没有力度，修一下', {REVIEW}),
    ('给折叠伞配上收束时的摩擦声', {DESIGN}), ('只设计地形噪声', set()),
    ('制作开门音效并在开门时播放', {DESIGN}), ('做一段岩层断裂的低沉脆响', {DESIGN}),
    ('只设计粒子效果，声音不动', set()), ('验收配方变更的影响', set()),
    ('调整音效的起音和尾音', {DESIGN}), ('修改声音的节奏和质感', {DESIGN}),
    ('只改混音配置文件路径', set()), ('只更新混音文件路径', set()),
    ('制作一段声音并验收', {DESIGN, REVIEW}), ('设计烟花的音效和粒子特效', {DESIGN}),
    ('只修声音事件注册路径，不改音效', set()), ('只改音效字幕', set()),
    ('制作噪声贴图', set()), ('只做特效，不做音效', set()), ('配置音效的音量', set()),
    ('修复音效播放两次', set()), ('完善音效设计指导', set()),
    ('音效都像同一种声音', {REVIEW}), ('爆炸声的音色没有低音', {REVIEW}),
    ('脚步声听不出材质', {REVIEW}), ('机器音效同质化', {REVIEW}),
    ('设计一组复古芯片提示音', {DESIGN}), ('只改音效事件映射', set()),
    ('音效文件名一模一样', set()), ('只修复音效字幕没有低音字样的问题', set()),
    ('提示音都一样', {REVIEW}), ('只改声音一样的两个事件的注册名', set()),
    ('只改音效像素图标', set()), ('只改音效像素图标，脚步声听不出重量', {REVIEW}),
    ('只改音效的声像', {DESIGN}), ('为远近距离做同一提示音的轻重变化', {DESIGN}),
    ('只调声音的左右声像和立体声宽度', {DESIGN}), ('制作一张音效图标', set()),
    ('火焰喷射声，听起来像打字机', {REVIEW}), ('给风扇做一段循环音，结尾直接没声了', {DESIGN, REVIEW}),
    ('制作打开机器时触发的音效', {DESIGN}), ('制作打开机器时触发音效的代码', set()),
    ('音效注册后，画面像素感太强了', set()), ('制作离开传送门时播放的提示音', {DESIGN}),
    ('爆炸声太闷了', {REVIEW}), ('爆炸声像素感太强了', {REVIEW}),
    ('循环音结尾怎么直接没声了', {REVIEW}), ('雨棚滴水声不好听', {REVIEW}),
    ('弓箭的外观像素感太强了', set()), ('只更新音效字幕里不好听三个字', set()),
    ('音效图标像素感太强，只改图标', set()),
    ('雷声太闷', {REVIEW}), ('风声听不出方向', {REVIEW}), ('爆炸声完全没有低音', {REVIEW}),
    ('做一套脚步声变体', {DESIGN}), ('调整脚步声的音高', {DESIGN}),
    ('给传送门做进入和离开时播放的两段音效', {DESIGN}), ('制作喷火音效并设置播放条件', {DESIGN}),
    ('只改噪声贴图的质感', set()), ('制作播放音效的控制器', set()),
    ('水车声没有距离感', {REVIEW}), ('脚步声合成感太明显了', {REVIEW}),
    ('雨声跟画面不搭', {REVIEW}), ('关门声回声太大', {REVIEW}),
    ('链条声，但是合成感太强', {REVIEW}), ('音效的混响太长', {REVIEW}),
    ('只修声音事件的衰减距离', set()), ('音效图标没有距离感', set()),
    ('只改模型，画面没有空间感', set()), ('查看合成表配方', set()),
    ('音效跟画面不匹配', {REVIEW}), ('合成感应器', set()),
    ('脚步声刺耳', {REVIEW}), ('风声，缺少距离感', {REVIEW}),
    ('脚步声同质化', {REVIEW}), ('水流声有塑料感', {REVIEW}),
    ('制作脚步声的图标', set()), ('风声，画面没有空间感', set()),
    ('制作雷声的贴图，齿轮声刺耳', {REVIEW}),
    ('设计有拨弦感的音效', {DESIGN}), ('希望音效像发动机', {DESIGN}),
    ('脚步声又像敲鼓了', {REVIEW}), ('风声，像发动机', {REVIEW}),
    ('这个音效有橡皮筋弹的声音', {REVIEW}), ('水泵声里有橡皮筋味', {REVIEW}),
    ('音效 橡皮筋弹响', {REVIEW}), ('帮我听一下这段音效', {REVIEW}),
    ('给玩具弓做个弹橡皮筋的音效', {DESIGN}), ('保留橡皮筋弹响的音效', {DESIGN}),
    ('验收有意模仿橡皮筋的音效', {REVIEW}), ('只改橡皮筋音效的字幕', set()),
    ('先上网找冰裂的音效', {DESIGN}), ('找合适的脚步声素材', {DESIGN}),
    ('上网查找声音事件的注册接口', set()), ('只调整橡皮筋弹力上限', set()),
    ('听一下雷声怎么样', {REVIEW}), ('请帮忙听评一下风声是否自然', {REVIEW}),
    ('替换原来的脚步声', {DESIGN}), ('给它补个泄压声', {DESIGN}),
    ('只做音效试听，不找素材', {REVIEW}), ('只调橡皮筋音效的播放距离', set()),
    ('制作动态合成音效', {DESIGN}), ('听听我做的弹橡皮筋音效', {REVIEW}),
    ('给新的齿轮做个咬合声并听一下', {DESIGN, REVIEW}),
])
def test_sound_scope_through_actual_entries(prompt, expected):
    text = 'Minecraft ' + prompt
    for host in ('codex', 'dsh'):
        trace = {}
        mc_hook.inject(dict(host=host, prompt=text), trace)
        assert 'error' not in trace
        selected = {hit['title'] for hit in trace['selected']}
        assert selected & {DESIGN, REVIEW} == expected, (host, selected)
        if prompt in ('脚步声合成感太明显了', '制作动态合成音效'):
            assert 'recipe' not in trace['direct']
        if prompt == '合成感应器':
            assert '合成' in trace['direct']['recipe']
        if '粒子特效' in prompt:
            assert '特效力度与焦点' in selected
    raw = subprocess.check_output([sys.executable, '-B', '-X', 'utf8', ROOT/'scripts/mc_ideas.py',
                                   text, '-v', 'guide', '--limit', '4', '--json'], encoding='utf8')
    sections = {json.loads(line).get('section') for line in raw.splitlines()}
    assert sections & {DESIGN, REVIEW} == expected


@pytest.mark.parametrize('prompt,required', [
    ('制作一段雷电音效', ('先联网', '加工', '找不到合适素材才考虑自行合成')),
    ('给阀门做一段泄压声', ('先联网', '核许可', '记录原因')),
    ('审查水泵音效', ('橡皮筋弹响', '退回重做', '目标确需', '未验证')),
    ('帮我听一下这段音效', ('橡皮筋弹响', '退回重做', '按原条件复听')),
])
def test_sound_policy_reaches_unprompted_tasks(prompt, required):
    text = 'Minecraft ' + prompt
    for host in ('codex', 'dsh'):
        result = mc_hook.inject(dict(host=host, prompt=text))
        assert all(term in result for term in required), (host, result)
    result = subprocess.check_output([sys.executable, '-B', '-X', 'utf8', ROOT/'scripts/mc_ideas.py',
                                      text, '-v', 'guide', '--limit', '1'], encoding='utf8')
    assert all(term in result for term in required), result


def test_dsh_sound_scope_depends_on_actual_workspace(monkeypatch):
    for detected in (True, False):
        monkeypatch.setattr(mc_hook.env, 'detect', lambda cwd: dict(minecraft=detected, versions=[], loaders=[]))
        result = mc_hook.inject(dict(host='dsh', cwd=str(ROOT), prompt='做一个由弱变强的提示音'))
        assert bool(result) == detected
