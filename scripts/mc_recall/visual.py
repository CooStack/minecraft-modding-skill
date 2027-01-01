"""组合各视觉领域的证据；同一对象的前后关系不跨任务沿用。"""
import re

from . import form
from .effects import visual_effects
from .media_scope import asset_parts
from .motion import (AMMO_AXIS, CROUCH, GRIP_FAULT, POINT_ONLY, RELATION_FAULT,
                     held_motion_cues, loaded_ammo_cues, orientation_cues, player_pose_cues)
from .terms import ASSET_MECHANISMS, DOMAINS, FLAT_ART, MODEL_DOMAINS, TECHNICAL, VFX, matches
if '.' in __package__:
    from ..mc_prompt_scope import motion_in_task
else:
    from mc_prompt_scope import motion_in_task


def blockbench_io(part):
    """只匹配工程或其资源的读写，区分“导出的模型”和“导出模型”。"""
    target = r'(?:bbmodel|blockbench|模型|工程|贴图|纹理|原图|png|动画|geo(?:\.json)?\b|json\b)(?!配置|代码|插件)'
    return re.search(rf'(?:提取|交付|保存|直写|写入|导出(?!的|后|时的|品|件)).{{0,8}}?{target}|'
                     rf'(?:直接|脚本|python|javascript)\s*(?:可以|能否|能)?(?:建模|(?:生成|创建|修改|编辑|修复).{{0,6}}?{target})|'
                     r'(?:直写|写入|导出|直接(?:修改|编辑|生成))(?=\s*(?:$|吗|么|呢|已拦截|被拦截|功能|失败|受阻))', part)


def ramp_cues(part):
    """逐个核实取色线索，避免把管理色板的动作当作绘画技法。"""
    text = re.sub(r'(?<=[隐收])藏色', '藏 色', part)
    if TECHNICAL.search(text) or re.search(r'按钮|控件|菜单|导入|导出|加载|保存|隐藏|收藏', text):
        text = text.replace('像素调色板', '')
    return matches(text, {'tinted_ramp': DOMAINS['tinted_ramp']}).get('tinted_ramp')


def asset_briefs(positive, scene):
    """只返回有委托上下文支持的线索，自动提示和手动检索共用。"""
    result = visual_effects(scene) if scene else {}
    if cues := motion_in_task(scene):
        result['motion_review'] = cues
    # “只借机制”等补充只约束紧邻的对象，不抹掉另一项建模委托。
    parts = re.split(r'[。；;!?！？\n]|[，,](?!\s*(?:但是?)?(?:只|仅)(?:借|参考|需|要|改|换|画|做))', positive.casefold())
    for part in parts:
        if cues := form.mob_family_cues(part.strip()):
            result['mob_family'] = list(dict.fromkeys([*result.get('mob_family', []), *cues]))
    # 混合委托只留确实有动作或形体要求的分句，不能用题材词替代。
    previous = ''
    project = None
    for part in asset_parts(positive.casefold()):
        if part == '。':
            previous = ''
            project = None
            continue
        if cues := ramp_cues(part):
            result['tinted_ramp'] = list(dict.fromkeys([*result.get('tinted_ramp', []), *cues]))
        project = re.search(r'blockbench|bbmodel', part) or project
        # 动作只作触发条件、模型只作特效载体时，不派发工程修改、装填或手臂任务。
        effect_only = (re.search(r'(?:播放|触发|加|生成|做|改|调整|制作).{0,6}(?:粒子(?!炮|枪|剑|刀|弓|弩|发射器|武器)|特效|\bvfx\b)|'
                                 r'(?:粒子|特效)(?:动画|配置)', part) and not
                       re.search(r'(?:模型|建模|动画|动作)[和与及、]|[和与及、](?:模型|建模|动画|动作)', part))
        if not effect_only and project and 'bb_io' not in result:
            operation = blockbench_io(part)
            if not operation and re.search(r'blockbench[ -]?mcp', part):
                operation = blockbench_io(previous)
            if operation:
                result['bb_io'] = [project[0], operation[0]]
        # 刃口等也可只为粒子提供方向；同句另有骨骼或动作委托时保留两项。
        if not re.search(r'粒子|特效|\bvfx\b', part) or re.search(r'骨骼约束|转腕|逆向运动学|(?<![a-z])ik(?![a-z])|(?:模型|动画|动作)[和与及、]|[和与及、](?:模型|动画|动作)', part):
            if cues := orientation_cues(part):
                result['orientation'] = list(dict.fromkeys([*result.get('orientation', []), *cues]))
        if not effect_only:
            ammo = loaded_ammo_cues(part)
            if ammo:
                result['loaded_ammo'] = list(dict.fromkeys([*result.get('loaded_ammo', []), *ammo]))
            if cues := held_motion_cues(part, previous, ammo):
                result['held_motion'] = list(dict.fromkeys([*result.get('held_motion', []), *cues]))
        # 只接续同一操作中的姿态或运动，不靠动作名推断有视觉故障。
        fault = RELATION_FAULT.search(part)
        follow = re.match(r'(?:在)?(?:移动|走动|转身|急停|转头|转动|换手|切换|起身)', part) or CROUCH.match(part)
        context = previous + '，' + part if previous and (follow or (fault and CROUCH.search(previous))) else part
        logic = re.search(r'伤害|配方|冷却|判定|消耗|按键|数值', context)
        if not FLAT_ART.search(context) and (not logic or re.search(r'画面|位置|朝向|方向|束芯|视觉|渲染', context)):
            anchor = re.search(r'枪[口管]|发射口|束[根芯]|射线|光束|投影|底座|黑洞|特效|光环|贴花|光斑|阴影|主手|副手|持物|握点|手臂|检视|机位|摄像头|镜头|视角', context)
            if not effect_only and (cues := player_pose_cues(context, fault)):
                result.setdefault('relation', cues)
            if anchor and fault:
                result.setdefault('relation', [anchor[0], fault[0]])
        previous = part
        form.surface(part, result)
    return form.shape(positive, result)


def _art_requested(task, facts):
    if FLAT_ART.search(task.positive) or facts.keys() & {
            'material', 'model', 'animation', 'render', 'creature_art', 'mob_family',
            'one_sentence_art', 'tool_icon', 'item_variant', 'particle', 'shader', 'paint', 'density'}:
        return True
    if re.search(r'贴图|纹理|动作|姿态|\btextures?\b', task.positive, re.I):
        return True
    return not (facts.keys() & {'item', 'gui', 'loot', 'recipe', 'effect', 'sync', 'ai', 'sound', 'energy', 'storage'} or
                re.search(r'等级|耐力|体力|移速|掉血|伤害|判定|倍率|数值|翻译|本地化|悬停显示|stamina|孵化时间|孵化概率|孵化条件', task.normalized))


def exclusions(task):
    """用户硬排除的分支在推断前移除；保留独立的平面作品、声音、动画和特效。"""
    blocked = set()
    if task.request.model_excluded:
        blocked.update(MODEL_DOMAINS)
        if task.request.motion_excluded:
            blocked.update(('held_motion', 'loaded_ammo'))
    if re.search(r'(?:不要|不加|不用|禁用|禁止|去掉|关闭|不需要|取消|不做)(?:加|做|使用|开启)?(?:泛光|辉光|bloom)', task.raw, re.I):
        blocked.add('vfx_light')
    return blocked


def attribute_only(task, domain):
    if not task.scene and FLAT_ART.search(task.positive) and domain in ('model', 'animation', 'asset_review'):
        return True
    if domain not in ('animation', 'held_motion', 'vfx_timing') or len(task.clauses) != 1:
        return False
    text = task.positive
    if domain == 'held_motion' and re.search(r'预览臂|映射臂|手臂映射|预览手臂', text):
        return False
    return re.search(r'(?:仅|只)(?:需|要)?(?:改|调整|修改|换|做).{0,30}(?:配方|贴图|图标|翻译|声音|音效|数值|倍率|伤害判定)\s*$', text) and not re.search(r'(?:动画|动作)(?:和|与|及|、|以及)', text)


def applicable(task, facts, domain):
    text = task.positive
    terms = facts[domain]
    if domain == 'gui' and terms == ['面板'] and 'paint' in facts and not re.search(r'菜单|显示|数据|按钮', text):
        return False
    if domain == 'orientation' and set(terms) <= {'ik', '骨骼约束', '逆向运动学'} and POINT_ONLY.search(text):
        return False
    if domain == 'proportions' and 'held_motion' in facts and terms == ['灰模']:
        if all(re.search('手臂映射|映射(?:用的?)?手臂|映射臂|预览臂|预览手臂', part)
               for part in task.clauses if '灰模' in part):
            return False
    if domain == 'clipping' and facts.keys() & {'shader', 'vfx_review'} and terms == ['穿帮'] and '模型穿帮' not in text:
        return False
    if domain == 'stroke' and terms == ['加工进度'] and not re.search(r'动画|动作|运动|行程|姿态|模型', text):
        return not ('energy' in facts or re.search(r'保留|清零|存档|保存|暂停|断线|同步|结算|重启|恢复|重置|消耗', text))
    if domain == 'vfx_timing' and re.search(r'伤害|数值|判定|倍率|消耗|冷却', text) and not re.search(
            r'动画|表现|打击感|节奏|\banimations?\b', text, re.I):
        return False
    if attribute_only(task, domain):
        return False
    if domain not in ASSET_MECHANISMS or domain in VFX and domain != 'vfx_timing':
        return True
    if _art_requested(task, facts) or domain == 'relation' and CROUCH.fullmatch(terms[0]):
        return True
    return domain in ('held_motion', 'loaded_ammo') and any(
        GRIP_FAULT.fullmatch(t) or AMMO_AXIS.fullmatch(t) for t in terms)
