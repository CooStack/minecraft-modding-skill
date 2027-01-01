"""玩家持物、施动者、接触与节奏。只由实际动作关系补充表现证据。"""
import re

from .media_scope import surface_edit
from .terms import DOMAINS, FLAT_ART, matches


AMMO_AXIS = re.compile(r'(?:箭[头杆身尾羽矢]|弩矢|弓身|弩身|弓臂|弹丸|弓|弩)的?(?:朝向|方向|指向|偏转|反了|歪了|对不上)')
GRIP_FAULT = re.compile(r'遮挡|挡住|遮住|盖住|只能?看[到见]|太[大小]|比例不对|朝向|方向反|方向错')


def loaded_ammo_cues(part):
    """装填物的外观、运动或交接；排除只借题材的图标、音效与数值。"""
    if FLAT_ART.search(part) or surface_edit(part) or re.search(r'进度条|上弦月|鞠躬|提琴|乐器|琴弓|弓弦乐', part):
        return []
    # 区分“给动作配音/做粒子动画”和“制作动作和特效”。
    if (re.search(r'配音|音效|声音|粒子|特效|\bvfx\b', part) and not
            re.search(r'建模|模型|骨骼|(?:动画|动作)[和与及、]|[和与及、](?:动画|动作)', part)):
        return []
    weapon = re.search(r'弹弓|弓弩|弓箭|(?<!琴)(?<!鞠)(?<!眉)弓(?!形|步|腰|背|着身)|弩|\b(?:bow|crossbow|longbow|shortbow|slingshot)\b', part)
    payload = re.search(r'(?<!火)箭(?:矢|杆|身|尾|羽)|弩矢|弹丸|装填物|外[露挂]弹药|\bnock\b|(?:空载|待机|射出后|放箭后).{0,6}有箭', part)
    draw = re.search(r'搭箭|放箭|离弦|拉弦|拉弓|开弓|撒放|弓弦', part)
    loading = re.search(r'装填|装弹|上弦', part)
    if not (weapon or payload or draw or (loading and re.search(r'弹药|石[子块]|投石|发射', part))):
        return []
    # 准星可用作显示轴的独立参照；只改准星或飞行判定不需要装填指导。
    axis = AMMO_AXIS.search(part)
    if '准星' in part and not axis:
        return []
    visual = re.search(r'建模|模型|造型|动画|动作|骨骼|挂点|渲染|装填表现|显隐|常驻|残留|留在弦|拉伸|伸长|变长|缩放|'
                       r'浮空|脱手|脱离|一直在|还在|[还仍也]有箭|自己拉|自己动|不像箭|\b(?:models?|animations?|bbmodel)\b', part)
    if not visual and not re.search(r'伤害|弹道计算|飞行判定|附魔|配方|数值', part):
        if draw or re.search(r'第[一三]人称|持握|手持|持物|视角|检视', part):
            visual = axis or re.search(r'(?:没有|缺少|缺了|看不见|看不到|只有).{0,5}手|(?:手|前臂|袖口|手臂).{0,4}挡', part)
    if not visual and weapon and not re.search(r'伤害|配方|冷却|附魔|数值|计时|逻辑|弹药数', part):
        visual = re.search(r'(?:做|制作|设计)一把|锁弦.{0,8}装[填弹]|(?:审查|检查).{0,8}(?:拉弓|空载|锁弦)|(?:箭|弹丸).{0,6}显示|显示.{0,6}(?:箭|弹丸)', part)
    if not visual:
        return []
    return list(dict.fromkeys(m[0] for m in (weapon, payload, draw, loading, visual) if m))


OTHER_ACTOR = re.compile(r'非玩家|不是玩家|生物|怪物|动物|骷髅|僵尸|村民|傀儡|机械手?臂|机器人|\b(?:mob|npc)\b', re.I)
CROUCH = re.compile(r'蹲下|下蹲|蹲姿|潜行|站蹲|蹲起|蹲着|一蹲')
RELATION_FAULT = re.compile(r'乱飘|飘[走飞在]|飞了|漂移|偏离|错位|脱离|脱手|浮空|悬空|折角|对不上|不对齐|不一致|跟不上|缺层|看不见着色器|重复起势|两次检视')


def motion_actor(context):
    # 观战者和被攻击的目标不决定动作发起者。
    actor = re.split(r'攻击(?!动画|动作)|击中|命中|打中|挥向|瞄准|指向', context, maxsplit=1)[0]
    actor = re.sub(r'玩家(?:的)?(?:视角|视野|镜头|观战|看到|看见|被)', '', actor)
    return actor, re.search(r'(?<!非)(?<!不是)玩家|真手', actor)


def held_motion_cues(part, previous, ammo):
    """只匹配玩家的持物动作。"""
    if FLAT_ART.search(part) or re.search('静态|雕像', part) or (surface_edit(part) and not re.search('映射|动作轨道', part)):
        return []
    # 省略持物者的动作续句沿用上句主体。被攻击的目标和观察视角都不决定持物者。
    context = part
    if previous and re.match(r'(?:(?:它|他|她|其)的?)?(?:[单双左右]手|手持|持物|换握|检视|换弹|切槽|手臂|拉弓|开弓|搭箭|拉弦)', part):
        context = previous + '，' + part
    actor, player = motion_actor(context)
    if not player and OTHER_ACTOR.search(actor):
        return []
    # 空手动作也有手臂轨道；只有实际持物、交接或明确要求映射时才查握姿。
    if re.search(r'空手|徒手|结印|不拿物品', context) and not (ammo or re.search(
            r'手持|持物|握[持点姿]|换握|切槽|换弹|映射|预览臂', context)):
        return []
    if ammo and not player and not re.search(r'真手|预览臂|手臂映射|映射臂|第一人称', actor):
        # 装填卡已说明手拉动作。持物者不明时，不预设使用玩家骨架。
        return []
    if direct := matches(part, {'held_motion': DOMAINS['held_motion']}):
        return direct['held_motion']
    if ammo and re.search(r'动画|动作|拉弓|开弓|拉弦|撒放|弓弦自己拉', part):
        return ammo
    view = re.search(r'第[一三]人称|手持|持物|检视|持握', part)
    limb = re.search(r'前臂|手臂|袖口|袖层|手掌|握柄|弓身|弓臂', part)
    fault = GRIP_FAULT.search(part)
    if view and limb and fault:
        return [view[0], limb[0], fault[0]]
    arm = re.search(r'双手手持|双手操作|双手(?=挥)|预览臂|真手', part)
    if not arm and (player or re.search(r'第一人称|第三人称|映射|握姿|换握|检视|持物', part)):
        arm = re.search(r'手臂|双臂|左右臂|手持|持物|[左右双]手', part)
    if not arm and player and re.search(r'换握|握姿|握点|检视', part):
        arm = player
    motion = re.search(r'(?<!键位)(?<!按键)映射|握姿|挥动|挥舞|挥扫|双手挥|换握|检视|动画|动作|轴滚|轨道', part)
    return [arm[0], motion[0]] if arm and motion else []


def player_pose_cues(context, fault):
    """蹲起时的最终动作；区分动作主体、观察者和仅借动作触发的其他效果。"""
    pose = CROUCH.search(context)
    motion = re.search(r'动画|动作', context)
    review = re.search(r'审查|检查|验收|回看', context)
    if not pose and not (motion and review):
        return []
    if surface_edit(context) or re.search(
            r'脚步声|音效|移速|容量|数量|静态|雕像|(?:烟雾|药水|粒子|镜头)动画', context):
        return []
    actor, player = motion_actor(context)
    if not player and OTHER_ACTOR.search(actor):
        return []
    identified = player or re.search(r'第[一三]人称|[主副]手', actor)
    # 主动审查玩家动画也要提醒，不能等到使用者先报告蹲姿故障。
    if not pose:
        return [identified[0], motion[0], review[0]] if identified else []
    # 列表项或追述故障时常省略主语；有其他明确动作主体时不推断为玩家。
    implicit = re.search(r'(?:^|[，:：.、])\s*(?:(?:mc|minecraft|我的世界|游戏内|实机|检查|回看|审查|验收)\s*)*$',
                         context[:pose.start()])
    if not (identified or implicit):
        return []
    target = re.search(r'身[体子]|躯干|肩膀?|袖层|披风|挂件|背包|持物|拉弓|举盾|手臂|武器', context)
    fault = fault or re.search(r'飞出去了|飞走了|偏了|腾空', context)
    if fault and target:
        return [pose[0], target[0], fault[0]]
    if motion and (identified or fault or review):
        return [pose[0], motion[0]]
    return []


POINT_ONLY = re.compile(r'(?:只|仅)(?:需要|要求|需|要|看|验|检查|关心)?(?:球心|位置|点位|落点)|(?:方向|朝向|姿态)(?:无关|不限|任意|不要求)')


def orientation_cues(part):
    # 单独的朝向、锁定、贴地也常指方块属性、相机或特效。只在末端关系里解释。
    if FLAT_ART.search(part) or POINT_ONLY.search(part) or re.search(r'只(?:改|换|画)(?:贴图|纹理|颜色)', part):
        return []
    cues = matches(part, {'orientation': DOMAINS['orientation']}).get('orientation', [])
    end = re.search(r'工作面|受力面|接触面|拳面|拳底|夹持面|夹爪|夹具|足底|脚底|脚掌|刀刃|剑刃|刃口|腕部|末端|机械臂|工具座|托盘|掌心|压板|吸盘', part)
    motion = re.sub(r'(?:方块(?:的)?(?:放置)?|放置)(?:朝向|方向)|水平方向|水平(?:移|滑|平移|运动)', '', part)
    direction = re.search(r'朝向|方向|朝[上下前后]|转向|扭转|翻转|偏转|倾斜|贴平|贴合|法向|水平|错面|对正|转角|旋转锁定|锁定旋转|orientation', motion)
    if end and direction:
        cues.extend([end[0], direction[0]])
    return cues


def action_briefs(positive, scope):
    """从用途补查传力和传播；提示候选，不替作者选择动作或媒介。"""
    result = {}
    no_motion = scope.motion_excluded
    no_effect = re.search(r'特效|粒子|vfx|particle', scope.excluded, re.I)
    for sentence in re.split(r'[。；;!?！？\n]', positive.casefold()):
        # 不让独立的配音、数值等分句屏蔽同题中的动作。
        part = '，'.join(p for p in re.split(r'[，,]', sentence) if not re.search(
            r'配方|掉落|翻译|贴图|图标|音效|声音|字幕|指令|日志|配置|冷却|倍率|数值|判定|半径|伤害|概率|注册|报错|崩溃|服务端|同步包', p) or re.search(
            r'动作|动画|画面|特效|粒子|(?:做|新增|添加|实现|设计).{0,5}(?:一把|一柄|一件|一个|一只|一头)', p))
        if not part or FLAT_ART.search(part) or re.search(r'静态|(?:只|仅)(?:改|要|做|调整)?(?:模型(?!动画)|造型|外观|逻辑|属性|机制|伤害|判定|数值|音效|声音|配方|翻译|冷却)', part):
            continue
        actor, player = motion_actor(part)
        other_actor = not player and (OTHER_ACTOR.search(actor) or re.search(r'巨人|首领|boss|炮台|发射器', actor))
        effect_only = ('粒子' in part or '特效' in part) and (re.search(r'(?:只|仅)(?:要|改|做|加)(?:粒子|特效)', part) or (not re.search(
            r'动作和|动画和|[与和及、](?:动画|动作)|(?:新增|添加|制作|做|实现|设计|加)(?:一把|一柄|一件|一个|一只|一头)', part) and re.search(
            r'(?:制作|做|加|配|调整)(?:点|个|上|一下)?(?:粒子|特效)|(?:施法|挥击|发射)(?:时|的)?(?:特效|粒子)', part)))
        animate = not no_motion and not effect_only
        tool = re.search(r'法杖|魔杖|权杖|长杖|战锤|大锤|巨锤|长柄锤|长枪|长矛|回旋镖|大剑|巨剑|镰刀|手持|手里|握住|(?:一把|一柄|挥动|挥舞|挥出|甩出).{0,10}[剑杖锤刀斧弓弩枪矛]', part)
        implement = re.search(r'锄头|[铁石木金钻]锄|铁锹|镐子|铁镐|锤子|斧头|镰刀|鞭子|长鞭|软鞭|皮鞭|链锤|步枪|手枪|霰弹枪|冲锋枪|枪械|弩弓|挥[剑刀斧锄鞭镐]|甩鞭|举枪|端枪|开枪', part)
        tool = tool or implement or re.search(r'拔刀|拔剑|收刀|收剑', part)
        swing = re.search(r'挥[击动舞出扫砍剑刀斧锄鞭镐]|甩[动出开]?|抡起|横扫|劈砍|斩击|砸地|重砸|跃砸|猛击|投掷|掷出|拔刀|抽打|鞭打|翻地|耕地|锄地|劈柴|挖掘|砍树|扔出|扔石头', part)
        flight_only = re.search(r'(?:只|仅)(?:做|改|调整|要)?(?:飞行|离手后|脱手后|弹道|抛物线)|(?:离手后|脱手后).{0,12}(?:飞行|弹道|自旋|抛物线)|投掷物', part) and not re.search(r'离手前|出手前|从蓄力|抛出到|投掷到|玩家投掷动作|投掷(?:长矛|标枪|飞斧|手雷|三叉戟)[，,]|(?:投掷|掷出|扔出).{0,8}[，,].{0,4}离手后', part)
        player_motion = animate and not other_actor and not flight_only
        if player_motion:
            handling = re.search(r'举枪|端枪|开枪|拉栓|上膛|换弹|开火|射击|复瞄|后坐|瞄准|拔剑|收剑|收刀', part)
            throwing = re.search(r'投掷动作|投掷动画|投掷(?:长矛|标枪|飞斧|石头|手雷|三叉戟)|扔石头|掷出|扔出', part)
            if throwing or (handling and tool and not re.search(r'(?:只|仅).*(?:枪机|滑套|扳机)', part)):
                result['held_motion'] = [(throwing or handling)[0]]
        use = swing or re.search(r'施法|蓄力|发射|喷射|射出|放出|释放|持续放|引导|召唤', part)
        burst = re.search(r'炸开|炸出|炸裂|爆裂|爆开|迸裂|崩裂|爆炸|引爆|爆破|喷发|碎开|破壳而出|破(?:碎|裂|掉|的时候)', part)
        visible = re.search(r'动画|动作|画面|表现|像平移|挥不动', part)
        effect = re.search(r'粒子|特效|碎片|碎屑|碎石|电弧|烟雾|光环|光束|射线|冰束|火柱|冲击波', part)
        create = re.search(r'做|制作|实现|新增|添加|设计|加个|加入|加一|右键|长按', part)
        if player_motion and not re.search(r'徒手|空手|裸手|赤手', positive) and (arm_cast := re.search(r'甩(?:动|起|出)?手?臂.{0,8}施法|施法.{0,8}甩手?臂|手腕.{0,6}代替手臂', part)):
            result['held_motion'] = [arm_cast[0]]
        if tool and use and animate and (visible or create or swing):
            if player_motion:
                result['held_motion'] = [tool[0], use[0]]
            if not re.search(r'稳持|保持不动|静止|匀速', part):
                result['vfx_timing'] = [use[0]]
        if swing and animate and (visible or other_actor or re.search(r'太轻|慢半拍', part)):
            result['vfx_timing'] = [swing[0]]
        if animate:
            for domain, subject, action in (
                ('stroke', r'冲床|压头|车床|锻压机|活塞', r'压平|抬起|抬到|压下|回程|切削'),
                ('propulsion', r'游动|游泳|游起来|游过|潜游', r'转弯|摆动|传到|扭动|摆尾|尾鳍'),
                ('locomotion', r'脚|足|蹄|爪', r'打滑|滑动|踩空|走跑|着地'),
                ('held_motion', r'副手|主手|左手|右手|掌心', r'拉满|离弦|脱柄|拉弦'),
                ('response', r'挂在|挂件|悬挂|吊坠', r'晃动|跟着晃|摆动|晃荡'),
                ('easing', r'上下浮动|上下起伏|来回摆动', r'换向|折返|停顿|生硬'),
            ):
                if domain == 'held_motion' and other_actor:
                    continue
                if (a := re.search(subject, part)) and (b := re.search(action, part)):
                    result[domain] = [a[0], b[0]]
        if not no_effect and (fog := re.search(r'雾气|烟雾|云雾|的雾', part)) and (flow := re.search(r'翻卷|往[里外]卷|涌出|翻涌', part)):
            result['vfx_volume'] = [fog[0], flow[0]]
        if burst and animate and visible:
            result['vfx_timing'] = [burst[0]]
        if not no_effect and burst and (effect or re.search(r'召唤|现身|出现|从中|向外|冲出|飞出|四散', part)):
            result['vfx_timing'] = [burst[0]]
            result['particle'] = [burst[0]]
        elif not no_effect and effect and use and tool and create:
            result['particle'] = [effect[0]]
    return result
