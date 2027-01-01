"""按造型、材质和生物派生关系判断适用经验。"""
import re

from .media_scope import surface_edit
from .terms import DOMAINS, FLAT_ART, LOCAL_EDIT, TECHNICAL, matches
if '.' in __package__:
    from ..mc_prompt_scope import MC_MOB
else:
    from mc_prompt_scope import MC_MOB


# 专名帮助识别只有名字的短委托；有派生关系时不依赖词表。通用物种名不能单独证明是 MC 委托。
MOB_NAME = re.compile(r'村民|爬行者|骷髅|僵尸|恶魂|恼鬼|掠夺者|守卫者|史莱姆|\b(?:phantom|zombie|skeleton|villager|guardian)\b')
FAMILY = re.compile(r'变种|变体|亚种|同族|家族|近亲|派生|衍生|扩展(?!名|插件|工具|点|包)|保形|\b(?:variant|subspecies)\b')
BODY_ART = re.compile(r'模型|建模|造型|体型|灰模|轮廓|外形|外观|剪影|不像|认不出|看不出|\bmodel(?:ing)?\b')


def mob_family_cues(part):
    """生物本身是造型对象；贴图、装备、特效等只把它作为载体时不派发。"""
    # “做某个变种和它的动作”与“给某个变种做动作”分开判断。
    original = part
    part = re.split(r'(?:和|与|以及|及|并|还有|、)(?=(?:给它|它的|其|配套|全套|一套|战斗|爆炸|添加|设计|制作|做)*(?:动作|动画|贴图|音效|特效|技能|行为))', part, maxsplit=1)[0]
    base = re.search(r'原版(?!的?(?:风|画风|像素|方块风|质感|校准|配色))|原模型|原生物|\bvanilla\b(?![ -]style)', part)
    family = FAMILY.search(part)
    mob = MC_MOB.search(part) or MOB_NAME.search(part)
    if not (mob or family or base):
        return []
    if surface_edit(original) or re.search(r'(?:只|仅)(?:借|参考.{0,8}(?:画风|机制|玩法|行为)|(?:需要?|要)?(?:改|换|画|做)?(?:贴图|动画|特效|音效)$)|独立物种|全新物种|无关|(?:模型|变体)切换|加载(?:失败|错误)|扩展名|召唤|生成指令|模型文件|群系', original):
        return []
    if TECHNICAL.search(part) and not re.search(r'建模|造型|灰模|轮廓|体型|不像|(?:做|设计|制作).{0,16}模型', part):
        return []
    form = BODY_ART.search(part)
    subject = mob or re.search(r'生物|动物|怪物|实体|一[只头匹]|\b(?:mob|creature)\b', part)
    create = re.search(r'制作|创建|设计|做(?:一[只头匹个]|个)?|添加|新增|改成|改为|\b(?:make|create|design)\b', part)
    tail = part[mob.end():] if mob else part
    if FLAT_ART.search(tail) or re.search(r'方块(?!风)|物品|武器|盔甲|护甲|帽子|装备|家具|工具|建筑|载具|机器|雕像|玩偶|手办|箱子|之星|刷怪蛋|数据模型', tail):
        return []
    if re.search(r'贴图|纹理|材质包|动画|动作|音效|声音|特效|粒子|技能|爆炸|半径|数值|伤害|行为|掉落|生成|刷怪|机制|寻路|配方|属性|攻击|翻译|怎么打|\bai\b', tail) and not re.search(r'建模|造型|灰模|模型[和与及、]|[和与及、]模型', tail):
        return []
    # 仅名称容许主题修饰；问题句、执行命令或“给某生物做另一件东西”不靠结尾猜任务。
    named = (mob and not tail.strip() and re.fullmatch(r'(?:minecraft|我的世界|mc)?\s*(?:[一-鿿]{0,5}|[a-z-]+ )', part[:mob.start()])
             and not re.search(r'介绍|解释|如何|怎么|什么|能否|哪|谁|对付|击杀|杀死|消灭|防止|找到|生成|寻找|攻击|禁止|关闭|传送', part))
    derived = family and (subject or base or family[0] in ('同族', '家族', '近亲') and form or
                          create and re.search(r'变种|亚种|(?:给|为).{1,12}(?:做|制作|设计).{0,12}变体', part))
    reference = base and (subject and (create or form) or re.search(r'原版的?模型|不像原版|(?:外形|轮廓|体型).{0,6}原版|(?:参考|参照|按照?|仿照|照着|基于)原版.{1,12}(?:做|设计|改成)|原版.{1,8}的.{1,8}版$', part))
    commissioned = (mob and create and create.start() < mob.start() and
                    re.match(r'\s*(?:$|[、和与及]|的?(?:生物|怪物|亚种|变种|变体|模组|boss))', tail))
    if derived or reference or mob and (named or form or commissioned):
        return list(dict.fromkeys(hit[0] for hit in (subject, base, family, form, create) if hit))
    return []


def surface(part, result):
    # 工具是画面主体才查接点；工具提示、开发工具或只换色不重定形。
    icon = FLAT_ART.search(part)
    if not re.search(r'工具提示|工具栏|开发工具|编辑器|路径|注册|缺图|不显示|加载失败|翻译', part):
        tool = re.search(r'工具|握柄|柄[轴芯端]|[斜直弯长]柄|刃口|护手|剑|镐|斧|锄|铲|锹|锤|矛|长枪|刀|法杖|钓竿|鱼竿', part)
        base = re.search(r'原版(?!风|画风|像素风|质感)|原件|原图|沿用|已有|既有|原物品|图集', part)
        change = re.search(r'(?:更换|替换|换|改|调整)(?:颜?色|配色|材质)|染色|调色|色表|派生|paletted_permutations', part)
        if base and change and (tool or icon or re.search(r'物品|道具|图层|精灵', part)) and not re.search(r'实体|生物|模型|从零|原创|新轮廓|重画轮廓|改形', part):
            result['item_variant'] = [base[0], change[0]]
        elif icon and tool and not surface_edit(part):
            result['tool_icon'] = [icon[0], tool[0]]
        if icon and change and LOCAL_EDIT.search(part):
            result.setdefault('material', [change[0]])
        if (source := re.search(r'柄|握把|护手|刃面|木棍|背带|纹理|贴图', part)) and (
                swap := re.search(r'(?:改成|替换成|换成|改为|换为).{0,12}(?:纹理|贴图|材质|柄|握把)', part)):
            result.setdefault('material', [source[0], swap[0]])
    # 只换颜色不改形；换成裁切薄片或同时改厚时仍须重新核对有效厚度。
    if surface_edit(part) and not re.search(r'厚度|厚薄|几何|裁边|裁切|裁出?轮廓|中空|(?:换成|改成|改为|改用|做成|制成).{0,12}(?:薄片|薄盒|扁片)', part):
        return
    if (FLAT_ART.search(part) or re.search(r'粒子|特效|particles?|vfx', part)) and not re.search(r'建模|模型|薄盒|blockbench|bbmodel|\bmodels?\b', part):
        return
    if thin := matches(part, {'thin_form': DOMAINS['thin_form']}):
        result['thin_form'] = list(dict.fromkeys([*result.get('thin_form', []), *thin['thin_form']]))


def shape(positive, result):
    flat = FLAT_ART.search(positive)
    flat_only = (flat or 'item_variant' in result) and not re.search(r'建模|模型|骨骼|动画|转腕|工作面|机械臂|约束|\bik\b|blockbench|bbmodel', positive, re.I)
    if flat_only:
        # “画个图标，刃口朝上”中的续句描述平面投影，不是骨骼定向。
        result.pop('orientation', None)
    art = flat or re.search(r'造型|贴图|纹理|建模|模型|动画|\b(?:model|texture|animation)s?\b', positive, re.I)
    draw = re.search(r'绘制|(?<!动)画一|(?<!动)画个|重画|\bdraw\b', positive, re.I)
    create = draw or re.search(r'制作|创作|设计|做一|做个|\b(?:design|create)\b', positive, re.I)
    local = LOCAL_EDIT.search(positive)
    troubleshooting = re.search(r'报错|缺图|不显示|看不见|加载失败|只写|仅写', positive)
    technical = TECHNICAL.search(positive)
    if not (technical or troubleshooting or flat_only):
        result.update(matches(positive, {'asset_review': DOMAINS['asset_review']}))
        if art and not local and (create or re.search(r'气质|气势|风格|建模', positive)):
            result.setdefault('asset_review', [art[0]])
    for part in re.split(r'[，。；,;\n]|[和与及](?=盛开|浅展|盘状|自然)', positive.casefold()):
        if re.search(r'铸造|铸铁|铸铜|金属|锻造|厚重|承压|浮雕|雕刻|机械|装甲|合成|配方|掉落|注册', part):
            continue
        result.update(matches(part, {'corolla': DOMAINS['corolla']}))
    if not (flat or technical or troubleshooting):
        # 接点、受力和形态返工各自匹配结构或问题线索。
        joint = matches(positive, {'attachment': DOMAINS['attachment']})
        shaping = re.search(r'建模|模型|造型|blockbench|bbmodel|\bmodel(?:s|ing)?\b', positive, re.I)
        if joint.get('attachment') == ['缠绕感'] and not (shaping or re.search('绳|藤|绑带|缆|线圈', positive)):
            joint.clear()
        if not local or re.search(r'位置|角度|朝向|接法|形状|造型|几何', positive):
            if joint and (shaping or 'vfx_space' not in result or joint['attachment'] != ['像纸片']):
                result.update(joint)
            elif shaping and (mount := re.search(r'附属件|连接处|(?:连接|衔接|过渡)(?:看起来|显得|很|太|有点|不够)?(?:突兀|生硬|不自然|自然度不足)|接合|铰接|折叠|拼接|镶嵌|缠绕|绕过背面|叶片|[花藤羽]杖', positive)):
                result['attachment'] = [mount[0]]
            if shaping or joint or matches(positive, {'thin_form': DOMAINS['thin_form']}):
                result.update(matches(positive, {'form_context': DOMAINS['form_context']}))
                if load := re.search(r'悬挂|提起|下垂|承重|受力|拉伸|挤压|生长|盆栽', positive):
                    result.setdefault('form_context', [load[0]])
    if not local and not troubleshooting:
        brief = flat if draw or not technical else None
        if not brief and create and not technical and not re.search(r'建模|模型|骨骼|动画|流程图|架构图|示意图|\bmodels?\b', positive, re.I):
            brief = re.search(r'贴图|纹理|\btextures?\b', positive, re.I) or draw
        if not brief and not re.search(r'代码|注册|接口|控制器|修复|优化|性能|兼容|移植|服务端|插件|配方', positive):
            brief = re.search(r'(?:做|制作|创作|开发|设计)(?:一个|个)?[^，。；,;\n]{1,24}模组', positive)
        if brief:
            result['one_sentence_art'] = [brief[0]]
    texture = re.search(r'显露面|漏画|断纹|贴图|纹理|材质|花纹|像素|色带|uv|textures?', positive, re.I)
    if texture and not flat:
        result.update(matches(positive, {'surface': DOMAINS['surface']}))
        motion = re.search(r'动作|动画|开合|伸缩|翻转|animations?', positive, re.I)
        if motion and re.search(r'建模|模型|骨骼|blockbench|bbmodel|\bmodel\b', positive, re.I):
            result.setdefault('surface', [texture[0], motion[0]])
    if flat or re.search(r'静态|雕像|只画|只改贴图|插件管理|插件安装|工具注册|工具列表|加载失败|模型切换|\b(?:dsh|hook)\b', positive, re.I):
        return result
    subject = re.search(r'生物(?!群系)|动物|怪物|坐骑|宠物|成[年体]|幼[年体崽]|一[只头匹]|\b(?:creature|mob|animal|juvenile)\b', positive, re.I)
    production = re.search(r'建模|模型|生物制作|(?:整套|成套|全套|基础)动[作画]|\bmodel(?:ing)?\b', positive, re.I)
    if not production and re.search(r'注册|控制器|接口|报错|配方|音效|寻路|掉落', positive):
        return result
    if not subject and not re.search(r'机器|设备|方块|载具|物品|建筑', positive):
        subject = re.search(r'一条(?=.{1,20}动[作画])', positive)
    commission = production or re.search(r'制作|设计|创建|做一|动画|动作|成[年体].*幼|幼.*成[年体]|blockbench|bbmodel|animations?', positive, re.I)
    if subject and commission and (production or not re.search(r'成[年体].*幼|幼.*成[年体]', positive)):
        result['creature_art'] = [subject[0], commission[0]]
    return result
