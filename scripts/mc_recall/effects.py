"""特效按形态、可见变化和空间关系提取证据。"""
import re

from .media_scope import asset_parts
from .terms import DOMAINS, VFX, matches


def visual_effects(text):
    """按可见形态、运动与表现问题匹配特效。"""
    # 跳过装备名中的「粒子」，保留同句的发射表现。
    text = re.sub(r'粒子(?=炮|枪|剑|刀|弓|弩|发射器|武器)', '', text)
    result = matches(text.casefold(), {d: DOMAINS[d] for d in VFX})
    # 分句筛掉只作图标题材、数值或配方的名词，不给后面的视觉分句虚增命中。
    forms = {d: result.pop(d) for d in ('vfx_light', 'vfx_volume') if d in result}
    for term in result.pop('particle', []):
        target = forms if term in ('光束', '冲击波') else result
        target.setdefault('particle', []).append(term)
    scenes = []
    for part in asset_parts(text):
        if part == '。':
            scenes.append('。')
            continue
        if jitter := re.search(r'(?:插值|跨刻).{0,6}(?:抽搐|抖动|回跳|跳变)', part):
            result.setdefault('vfx_review', [jitter[0]])
        event = re.search(r'瞬间|命中时|落地时|冲击时|爆炸时|终爆时|击中时', part)
        style = re.search(r'变(?:成|为)?黑白|切换画风|明暗剪影|(?:瞬时|画面|场景)风格化', part)
        if event and style and '常驻' not in part:
            result.setdefault('impact_frame', [event[0], style[0]])
        visual = re.search(r'特效|粒子|画面|着色|泛光|亮芯|光晕|光效|遮挡|照亮|翻卷|散开|闪烁|\b(?:shader|vfx)\b', part, re.I)
        emission = re.search(r'(?:符文|纹路|光环|图案|阵纹|刀刃|晶体).{0,6}(?:发光|亮起)|发光(?:的)?(?:符文|纹路|轨迹|光环|图案|刀刃|晶体)', part)
        if not (visual or emission) and re.search(r'建模|模型|造型|贴图|纹理|伤害|判定|消耗|数值|配方|合成表|注册|掉落|冷却|能耗|吞噬|倍率|逻辑|接口|传输效率|音效|配音|声音|翻译', part):
            scenes.append('。')
            continue
        scenes.append(part)
        # 直接描述看到的形状、明暗或误读，不要求先说「特效」。
        luminous = emission or re.search(r'激光(?!器|炮|枪|剑|发射器)|火球|魔法阵|法阵|魔法球|法球|能量球|光球|电浆球|光刃|辉光|泛光(?!硬切)|(?:发射|射出|放出|施放|打出|做|生成|发光).{0,8}射线|射线(?:特效|光效)', part)
        if luminous and not re.search(r'不发光|无光|未激活|硬边警戒|只改声音|只改音效|只改名字|只改名称', part) and (visual or not re.search(r'检测|碰撞|求交|拾取|追踪算法|射线追踪|raycast', part, re.I)):
            result.setdefault('vfx_light', [luminous[0]])
        if re.search(r'玻璃|水面|水下|云层|穿过云|云前|云后', part) and re.search(r'遮挡|穿帮|穿透|盖住|盖掉|错序|翻转|特效不对|透射', part):
            result.setdefault('shader', ['半透明遮挡'])
        visual = visual or re.search(r'形态|轮廓|外观|表现|视觉|爆发|展开|同心[圆环]|亮度|硬边|泛白|像.{0,8}(?:带|环|塑料)|太像|看不[清见]|(?:太|过于|不够|偏|显得)(?:亮|暗|淡|刺眼|均匀|工整|规则|生硬|小|密|粗|细)', part)
        for domain, terms in forms.items():
            cues = [t for t in terms if t in part and (visual or t in {'体积雾', '雾团', '光束', '能量束', '光柱', '冲击波'})]
            if cues:
                result[domain] = list(dict.fromkeys([*result.get(domain, []), *cues]))
        source = re.search(r'(?:环境|周围|地表|地面|四周).{0,8}(?:取能|充能|抽取|吸取|汲取|汇聚)', part)
        if source and (visual or '效果' in part):
            result.setdefault('vfx_light', [source[0]])
    # 用同段的形态与变化识别隐含的视觉需求。
    scene = '，'.join(scenes)
    for part in scene.split('。'):
        shape = re.search(r'涟漪|波纹|光纹|光环|光晕|光柱|光带|流光|光斑|火花|冰晶|烟雾|辉光|残影|\b(?:ripples?|glow|aura)\b', part, re.I)
        change = re.search(r'浮现|闪烁|扩散|蔓延|荡开|泛起|消散|绽放|迸发|喷涌|环绕|折射|扭曲|\b(?:radiat\w+|spread\w*|expand\w*|fade\w*)\b', part, re.I)
        if shape and change and abs(shape.start() - change.start()) <= 45:
            result['particle'] = list(dict.fromkeys([*result.get('particle', []), shape[0], change[0]]))
            break
    if 'vfx_timing' in result and not re.search(r'动画|动作|运动|挥击|\banimations?\b', text, re.I):
        if set(result['vfx_timing']) <= {'后坐力', '爆发力', '重量感'} and not result.keys() & {'particle', 'shader'}:
            result.pop('vfx_timing')
    if result.keys() & {'particle', 'shader', 'vfx_light', 'vfx_volume'}:
        for domain, pattern in (
            ('vfx_space', r'三维|立体|空间|体积|穿越|绕行|光束|光柱|激光|护盾|盾面|地面|表面|墙面|岩壁|结界|屏障|黑洞|吸积盘|像纸片|翻面|3d'),
            ('shader', r'扭曲|折射|透镜|黑洞|吸积盘|热浪'),
            ('vfx_review', r'穿帮|流畅|连续性|验收|返工'),
        ):
            if cue := re.search(pattern, scene, re.I):
                result.setdefault(domain, [cue[0]])
    elif set(result.get('vfx_space', ())) <= {'纸片感', '面片感'} and re.search('模型|建模|贴图|叶片|翼膜', text):
        result.pop('vfx_space', None)
    return result
