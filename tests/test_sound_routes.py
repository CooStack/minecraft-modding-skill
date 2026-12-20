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
])
def test_sound_scope_through_actual_entries(prompt, expected):
    text = 'Minecraft ' + prompt
    for host in ('codex', 'dsh'):
        trace = {}
        mc_hook.inject(dict(host=host, prompt=text), trace)
        assert 'error' not in trace
        selected = {hit['title'] for hit in trace['selected']}
        assert selected & {DESIGN, REVIEW} == expected, (host, selected)
        if '粒子特效' in prompt:
            assert '特效力度与焦点' in selected
    raw = subprocess.check_output([sys.executable, '-B', '-X', 'utf8', ROOT/'scripts/mc_ideas.py',
                                   text, '-v', 'guide', '--limit', '4', '--json'], encoding='utf8')
    sections = {json.loads(line).get('section') for line in raw.splitlines()}
    assert sections & {DESIGN, REVIEW} == expected


def test_dsh_sound_scope_depends_on_actual_workspace(monkeypatch):
    for detected in (True, False):
        monkeypatch.setattr(mc_hook.env, 'detect', lambda cwd: dict(minecraft=detected, versions=[], loaders=[]))
        result = mc_hook.inject(dict(host='dsh', cwd=str(ROOT), prompt='做一个由弱变强的提示音'))
        assert bool(result) == detected
