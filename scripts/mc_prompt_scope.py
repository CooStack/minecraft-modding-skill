"""请求的语段边界和范围。检索和审查可采用不同策略，但先确定同一组委托。"""
import json
from pathlib import Path
import re


_GRAMMAR = json.loads(Path(__file__).with_name('dsh').joinpath('task-contract.json').read_bytes())
OPT_OUT = re.compile(_GRAMMAR['optOut'], re.I)
NO_REFERENCE = re.compile('|'.join(_GRAMMAR['noReference']), re.I)
MC_MOB = re.compile(_GRAMMAR['mob'], re.I)
GAME = re.compile(_GRAMMAR['minecraft'], re.I | re.ASCII)
_OTHER = re.compile(_GRAMMAR['otherTask'], re.I | re.ASCII)
_FOREIGN_TARGET = re.compile(_GRAMMAR['foreignTarget'], re.I | re.ASCII)
_PLATFORM = re.compile(_GRAMMAR['otherPlatform'], re.I | re.ASCII)
_NAMED = _GRAMMAR['named']
_SUBJECT = re.compile(_GRAMMAR['localSubject'], re.I | re.ASCII)
_SEPARATE = re.compile(_GRAMMAR['separate'], re.I | re.ASCII)
_COORDINATED = re.compile(_GRAMMAR['coordinated'], re.I | re.ASCII)
_NEW_ACTOR = re.compile(_GRAMMAR['newActor'].removeprefix('^'), re.I)
_ACTION = _GRAMMAR['action']
_TARGET_START = re.compile(_GRAMMAR['targetStart'], re.I | re.ASCII)
_RESTRICTION = _GRAMMAR['restriction'].replace('{action}', _ACTION)
_QUOTED = re.compile(_GRAMMAR['quotation'], re.M)
# 先消费引用，避免标题、路径或示例里的标点成为新指令。普通逗号仍可接条件、症状和省略主语的结果。
_BOUNDARY = (rf'(?P<quoted>{_QUOTED.pattern})|(?P<hard>{_GRAMMAR["hardBreak"]})|'
             rf'(?P<next>{_GRAMMAR["handoff"]}|{_SEPARATE.pattern})|(?P<comma>[，,])')
_PREFIX = re.compile(r'\s*' + _GRAMMAR['prefix'], re.I | re.ASCII)
_VERB = re.compile(_ACTION, re.I | re.ASCII)
_ELLIPSIS = re.compile(r'\s*(?:一下|它|之|it\b)?\s*(?:[，,。；;！？!?\n]|$)', re.I)
_OBJECT_BREAK = re.compile(_GRAMMAR['objectBreak'], re.I | re.ASCII)
FLAT_ART = re.compile(r'图标|像素[画图]|物品贴图|手持图|持握图|\b(?:icons?|sprites?|pixel art)\b', re.I)
_OTHER_OUTPUT = re.compile(r'(?:只|仅)(?:需|要)?(?:修改|调整|改|换|做|调[高低]|优化|替换|修复|制作|绘制|画)'
                           r'[^，,。；;\n]*(?:声音|音效|声效|音量|配方|冷却|消耗|概率|数值|倍率|伤害|判定|配置)(?:值|项|参数|时间)?\s*$')


def scene_text(text):
    """分出实际要表现的对象；被画出的题材、纯数值或声音改动不启动对应场景。"""
    if not FLAT_ART.search(text) and '只' not in text and '仅' not in text:
        return text
    parts = []
    for clause in re.split(r'[，,。；;!?！？\n]', text):
        if _OTHER_OUTPUT.search(clause) and not _OBJECT_BREAK.search(clause):
            continue
        if not FLAT_ART.search(clause):
            parts.append(clause)
            continue
        for obj in _OBJECT_BREAK.split(clause):
            picture = FLAT_ART.search(obj)
            if not picture:
                parts.append(obj)
            elif action := _VERB.search(obj, picture.end()):
                parts.append(obj[action.start():])
    return '，'.join(parts)


def _object(text):
    """动词有后置宾语或结果才视为新目标。单独的操作词沿用所在语段。"""
    verb = _VERB.search(text)
    return bool(verb and text[verb.end():].strip(' \t:：。！？!?') not in ('', '一下'))


def other_task(text):
    """无关工程的对象不能单凭同轮其他委托或目录获得游戏语境。"""
    return bool(_PLATFORM.search(text) or not GAME.search(text) and (
        _FOREIGN_TARGET.search(text) or _OTHER.search(text) and not (_SUBJECT.search(text) or re.search('贴图|纹理', text))))


def _parts(text: str):
    """连词可开启另一项操作而仍指向同一环境；另行委托与完整句默认断开。"""
    start, continued = 0, False
    for match in re.finditer(_BOUNDARY, text, re.I | re.M | re.ASCII):
        if match.lastgroup == 'quoted':
            continue
        if match.lastgroup != 'hard':
            pos = _PREFIX.match(text, match.end()).end()
            verb = _VERB.match(text, pos)
            if not verb and not (_SEPARATE.search(match[0]) or _TARGET_START.match(text, pos) and match.lastgroup == 'next'):
                continue
            # “制作并验收”是同一交付物的两个动作；不能把验收从被验对象上拆走。
            if verb and _ELLIPSIS.match(text, verb.end()):
                continue
        part = text[start:match.start()].strip(' \t，,')
        if match.lastgroup != 'hard':
            if match.lastgroup == 'comma' and not _object(part):
                continue
            if (_COORDINATED.search(match[0]) and not _NEW_ACTOR.match(text, match.end())
                    and re.search(_RESTRICTION, _QUOTED.sub('…', re.split('[，,]', part)[-1]), re.I | re.ASCII)):
                continue  # 并列谓语共用否定范围；独立换人或另行委托重新判定。
        if part:
            yield part, continued
        continued = bool(part and match.lastgroup != 'hard' and not _SEPARATE.search(match[0]))
        start = match.end()
    if tail := text[start:].strip(' \t，,'):
        yield tail, continued


def task_parts(text: str):
    for part, _ in _parts(text):
        yield part


ASSET_NOUN = r'(?:模型|建模|动画|动作|贴图|纹理|特效|粒子|着色器|音效|声音|音频|拟音|混音|声效|图标)'
# 否定退化、删减等操作仍在讨论该对象；只有排除委托范围时才移除整段及其并列项。
_EXCLUDE = (rf"{_GRAMMAR['attributeExclusion']}|"
    r'(?:不用|无需|不要|不必|别|禁止|不需要|不)(?:再|自动|主动)?(?:进(?:入)?|启(?:动)?|打开|开|跑|做|用)?(?:游戏内(?:测试|回归|验证|实测)|游戏|测试端|客户端(?:测试|实测|验收)?|实机(?:测试|复测|验证|验收)?|runclient)|'
    rf'(?:禁止|不得|不许|不准)\s*(?:使用|制作|添加|修改|做|改|用)?{ASSET_NOUN}(?:[、和与及]{ASSET_NOUN})*(?=\s*(?:[，。；！？,;!?\n]|$))|'
    rf'{ASSET_NOUN}(?:[、和与及]{ASSET_NOUN})*\s*(?:都|暂时|先|暂时都)?(?:保持)?(?:不变|不做|不改动?|不动|不需要|不涉及|不碰|不要|无需|(?:请?不要|别|无需|不能|禁止|不用)(?:再)?(?:做|动|改动?|修改|调整|碰))(?=\s*(?:[，。；！？,;!?\n]|$))|'
    r'(?:(?:不要|不用|不需要|无需)(?!\s*(?:再|随意|擅自|过度|直接|继续|随便|刻意)*'
    r'(?:把|将|让|删|减|简化|省|降|丢|损|破坏|压|牺牲|忽略|遗漏|跳过|去掉|砍|弱化|扁平|缩|改成|替换))'
    r'|不(?:涉及|修改|改动?|做|使用|碰|动|考虑|包含|含|绘制|重绘|创建|制作|新增|添加)|别(?:做|改|动|碰|用)|排除|(?<!不要)(?<!不得)(?<!别)忽略'
    r'|\b(?:without|no)\b(?!\s+(?:simplif|reduc|remov|discard|los|degrad|skipp|sacrific))|\b(?:do not|don\'t)\s+(?:change|touch|make|add|update|modify|create|design|use|edit|include)\b)'
    r'(?:(?!只[做要改需]|仅[做需改]|但[要需]|而[是要需做]|改为|代替|替代|取代|\b(?:but|only)\b)[^，。；！？,;!?\n]){0,40}')


_ASSETS = rf'{ASSET_NOUN}(?:\s*(?:[、和与及]|以及)\s*{ASSET_NOUN})*'
# 仅排除独立的范围声明，保留“不调整动画就会跳帧”等问题描述和另行委托的验收。
_NO_ADJUST = (
    r'(^(?:\s*(?:minecraft|mc|我的世界)(?:\s*模组)?[:：]?)?|(?<=[，。；,;!?！？\n]))[ \t]*'
    rf'(?:不调整\s*{_ASSETS}|{_ASSETS}\s*都?不调整)[ \t]*'
    r'(?=[，。；,;!?！？\n]|$)(?![，,]\s*(?:就|则|会|导致|仍然|还是))')
_GUIDE = (r'minecraft[- ]modding[- ]guide|我的世界模组开发向导|(?<![a-z0-9_])(?:skill|guide)(?![a-z0-9_])|技能文档|'
          r'(?:建模|模型|动画|特效|贴图|音效(?:设计)?|声音设计|模组开发|mc\s*开发)\s*(?:相关的?)?(?:向导|指导|指南(?!针)|参考|规范|教程)|'
          r'(?:自动)?(?:检索|召回|推荐|注入)(?:代码|逻辑|机制|规则|脚本)')
_MAINTAIN = r'修改|修复|审查|审计|检查|排查|维护|更新|优化|完善|调整|重构|编辑|评估|清理|纠正|改进|改写|修订|review|update|maintain|improve'
_GAME_TASK = (r'制作|绘制|实现|新增|添加|建模|做一|做个|(?:做|修改|修复|调整|优化).{0,20}'
              r'(?:模组|物品|方块|怪物|生物|配方|注册|存档|伤害|模型|建模|动画|贴图|纹理|特效|粒子|着色器|音效|声音|音频|拟音|混音|声效|图标)|'
              r'[在给为].{0,20}(?:工程|项目|模组)|(?:进游戏|游戏内|实机)(?:测试|验证|复测|检查)|(?:implement|create|fix)\b')


def guide_tasks(prompt: str) -> str:
    """维护指南时只保留另行委托的开发任务；按指南制作仍是开发。"""
    if '不调整' in prompt:
        prompt = re.sub(_NO_ADJUST, r'\1', prompt, flags=re.I)
    if not re.search(_GUIDE, prompt, re.I):
        return prompt
    if not re.search(rf'(?:{_MAINTAIN})[^，。；,;\n]{{0,32}}(?:{_GUIDE})|'
                     rf'(?:{_GUIDE})[\s\S]{{0,80}}?(?:误导|污染|有问题|混入|进行(?:审查|审计|检查)|是否合理|'
                     rf'(?:需要|应该|应当|必须|要|请|帮我)(?:{_MAINTAIN})|(?:测试|验证|验收|检索|注入|审查)(?:策略|流程|范围|规则|逻辑|机制))', prompt, re.I):
        return prompt
    bare = _QUOTED.sub('…', prompt)
    # 先界定另行委托，再消去维护用例；冒号后的换行和用例内部的并列项仍是引述。
    groups = (re.sub(_GRAMMAR['example'], '…', group, flags=re.I) for group in _SEPARATE.split(bare))
    parts = re.split(r'[；。;\n]|(?:[，,]\s*)?(?:同时|还要|再帮我|并在|以及)', '；'.join(groups))
    return '；'.join(part for part in parts if not re.search(_GUIDE, part, re.I) and
                    not re.search(r'用例|示例|反例|举例|例如|比如|example|检索|注入规则|门禁|验收规则|验证策略', part, re.I)
                    and (re.search(_GAME_TASK, part, re.I) or re.search(_ACTION, part, re.I) and
                         (GAME.search(part) or _SUBJECT.search(part) or re.search(_GRAMMAR['modelWork'], part, re.I))))


def _remaining_work(text):
    """整项退出时没有剩余工作。仅排除建模时按受托对象保留独立工作，不能凭“测试”放行。"""
    parts = re.split(_GRAMMAR['scopeBreak'], text, flags=re.I | re.ASCII)
    if any(OPT_OUT.search(p) and not re.search(_GRAMMAR['modelScope'], p, re.I | re.ASCII) for p in parts):
        return ''
    kept = []
    for part in parts:
        if OPT_OUT.search(part):
            continue
        objects = _OBJECT_BREAK.split(part) if re.search(_GRAMMAR['modelWork'], part, re.I | re.ASCII) else [part]
        verb = _VERB.search(part)
        for obj in objects:
            if re.search(_GRAMMAR['modelWork'], obj, re.I | re.ASCII):
                if not re.search(_GRAMMAR['nonModelObject'], obj, re.I | re.ASCII):
                    continue
                obj = re.sub(_GRAMMAR['modelWork'], ' ', obj, flags=re.I | re.ASCII)
            elif not (_SUBJECT.search(obj) or _PAGE.search(obj) or re.search(_GRAMMAR['localMechanism'], obj, re.I | re.ASCII)
                      or re.search(_GRAMMAR['nonModelObject'], obj, re.I | re.ASCII)):
                continue
            kept.append(verb[0] + obj if verb and not _VERB.search(obj) else obj)
    return '；'.join(kept)


class Scope:
    """同一项委托的事实；原文只用于核实限制，候选规则默认消费正向内容。"""
    __slots__ = ('raw', 'positive', 'excluded', 'unrelated', 'continued', 'model_excluded')

    def __init__(self, raw, continued=False, model_excluded=False):
        self.raw = raw
        self.continued = continued
        self.model_excluded = model_excluded
        excluded = []

        def collect(match):
            excluded.append(match[0])
            return ' '

        self.positive = raw
        if re.search(r'不|无|别|禁|排除|忽略|\b(?:without|no|do|don)\b', raw, re.I):
            self.positive = re.sub(_EXCLUDE, collect, raw, flags=re.I).strip(' ，,')
        self.excluded = ' '.join(excluded)
        self.unrelated = other_task(self.positive)

    @property
    def motion_excluded(self):
        return bool(re.search(r'动画|动作|手臂|持物|animation', self.excluded, re.I) or
                    self.model_excluded and not re.search(r'动画|动作|animation', self.positive, re.I))


def scoped_tasks(prompt):
    """独立限制句跟随被限定的委托。局部排除不传播到另行提出的肯定委托。"""
    excluded = False
    if OPT_OUT.search(prompt):
        bare = _QUOTED.sub('…', prompt)
        if OPT_OUT.search(bare):
            prompt, excluded = _remaining_work(bare), True
    text = guide_tasks(prompt)
    if not text:
        return
    # 屏蔽名称内的标点和伪指令；不隐藏作为问题对象的 API 引文。
    if re.search(r'名|叫|\b(?:called|named)\b', text, re.I):
        text = re.sub(rf'(?:名为|命名为|叫(?:做|作)?|\b(?:called|named)\s+)(?:{_QUOTED.pattern})', lambda m: m[0][:2] + '…', text, flags=re.I)
        text = re.sub(_NAMED, lambda m: '名为…' if m[0].startswith('名为') else '…', text, flags=re.I | re.ASCII)
    current, restrictions = None, []
    for part, continued in _parts(text):
        scope = Scope(part, continued, excluded)
        if scope.excluded and not GAME.sub('', scope.positive).strip(' ，,：:'):
            restrictions.append(part)
            continue
        if current is not None:
            yield Scope('，'.join([current.raw, *restrictions]), current.continued, excluded) if restrictions else current
            restrictions.clear()
        current = Scope('，'.join([*restrictions, part]), continued, excluded) if restrictions else scope
        restrictions.clear()
    if current is not None:
        yield Scope('，'.join([current.raw, *restrictions]), current.continued, excluded) if restrictions else current


EXTERNAL_KEY = re.compile(r'注册(?:表)?\s*(?:名|键|id|标识)|命名空间|资源(?:位置|路径|名|键)|(?:翻译|本地化|配置|网络|存档|序列化)(?:字段|键)|'
                          r'(?<![a-z])(?:id|modid|registryid|identifier|namespace|resource\s*location)(?![a-z])', re.I)
_CONTRACT = re.compile(r'存档|序列化|持久化|协议|映射|迁移|反射|(?<![a-z])(?:nbt|codec|mixin|registry)(?![a-z])', re.I)
_TEXT = r'翻译(?!键)|本地化(?!键)|译文|文案|提示文字|显示名(?:称)?|中文名(?:称)?|英文名(?:称)?|名称|名字|物品名|方块名|生物名|模组名|字幕|\b(?:display names?|translations?)\b'
_COMMENT = r'注释|文档说明|文档链接|\b(?:comments?|javadoc|kdoc)\b'
_SYMBOL = r'方法|函数|变量|参数|类名|接口|\b(?:api|methods?|functions?|variables?|classes?)\b'
_CHANGE = r'修改|改动?|更改|调整|修正|修复|更新|补充|补上|补全|补齐|添加|加上?|换|完善|润色|修订|重写|翻译|重命名|改名|\b(?:edit|change|update|rename|translate|add)\b'


def narrow_edit(clause: str) -> str:
    """只认单项文字或等价改动。关键词是被讨论的对象时，不推定其功能要变。"""
    text = clause.strip(' ，。；,;！!\n')
    if not text or not re.search(rf'{_TEXT}|{_COMMENT}|{_SYMBOL}|重构|refactor', text, re.I) or re.search(r'并|同时|另外|还要|以及|顺便|\band\b', text, re.I):
        return ''
    # “给物品和方块补翻译”只改文字；“新增物品和翻译”还交付物品。
    if re.search(rf'(?:和|与|、)\s*(?:{_CHANGE})?(?:{_TEXT}|{_COMMENT})$', text, re.I) and not re.search(
            rf'(?:{_TEXT}|{_COMMENT})(?:和|与|、)', text, re.I):
        return ''
    if re.search(rf'(?:只|仅)(?:需|要)?(?:{_CHANGE}|复测|检查|核对)(?:{_COMMENT})|\bcomments? only$', text, re.I) or (
            re.search(rf'(?:{_COMMENT})$', text, re.I) and re.search(rf'{_CHANGE}|复测|检查|核对', text, re.I)):
        return 'comment'
    if EXTERNAL_KEY.search(text) or _CONTRACT.search(text):
        return ''
    if re.search(_CHANGE, text, re.I):
        if re.search(_SYMBOL, text, re.I) and re.search(r'改名|重命名|rename|(?:方法|函数|变量|参数|类)名(?:称)?$', text, re.I):
            return 'refactor'
        if re.search(rf'(?:{_TEXT})$|(?:显示名(?:称)?|中文名|英文名|名称|名字)(?:从.+?)?(?:改为|改成|换成|改叫|为)|(?:只|仅)(?:需|要)?翻译', text, re.I):
            return 'text'
    if re.search(r'等价重构|无行为变化的重构|(?:只|仅)(?:做)?(?:内部)?重构|behavior[- ]preserving refactor', text, re.I):
        return 'refactor'
    return ''


_PAGE = re.compile(_GRAMMAR['page'])
_STYLE = re.compile(_GRAMMAR['pageStyle'])
_SLOT = r'(?:物品栏|快捷栏|热栏|背包[槽区]|装备栏|护甲栏|副手[栏槽])'
_PLAYER = _GRAMMAR['playerSlots']


def gui_cues(text: str) -> dict[str, list[str]]:
    """检索与审查共用：先扣除只作数据源、参照物的槽，再独立识别其余区域。"""
    text = text.casefold()
    cues = {}
    if re.search(_PLAYER, text):
        visible = re.sub(rf'(?:机器|设备|容器|箱子|仓库|方块|宠物|坐骑|载具)(?:的|(?:画|做|设计|加)一?个?)?(?:{_SLOT}|背包)', ' ', text)
        visible = re.sub(rf'(?:不显示|不展示|不画|隐藏)(?:实际)?{_PLAYER}', ' ', visible)
        visible = re.sub(rf'{_PLAYER}(?:的?(?:旁边?|上方|下方|附近|边上)|的?\s*(?:ui\s*)?(?:倒?计时器?|提示|角标))', ' ', visible)
        # 统计修饰语不能越过实际槽位，如“背包的槽位和物品数量”。
        visible = re.sub(rf'{_PLAYER}(?:[中里内的][^槽格栏区和与、，。；,;\n]{{0,12}}?)?'
                         r'(?:总数|数量|计数|统计|汇总|余量|名称|(?:剩余|可用|空闲)(?:空间|容量))', ' ', visible)
        slots = list(dict.fromkeys(re.findall(_PLAYER, visible)))
        styled = any(_STYLE.search(p) and re.search(_PLAYER, p) for p in re.split(r'[，。；,;\n]', visible))
        if slots and (styled or _PAGE.search(visible) or re.search(
                rf'面板|窗口|containerscreen|abstractcontainermenu|(?:改造|美化|设计|绘制|重绘|重做|展示|显示)\s*{_PLAYER}|'
                rf'{_PLAYER}的?\s*(?:背景|皮肤|贴图|texture|background)', visible)):
            cues['inventory_ui'] = slots
            # 只改物品栏本身时不给它套色；独立页面、列表等仍按各自用途选色。
            text = re.sub(rf'{_PLAYER}\s*(?:的?界面|菜单|gui|ui|screen)?', ' ', visible)
    for clause in re.split(r'[。；;!?！？\n]', text):
        part = re.sub(r'(?:教程书|指南书|图鉴|手册)的?(?:物品|封面)?(?:图标|贴图|模型|合成配方)', '', clause)
        style = _STYLE.search(part)
        page = _PAGE.search(part)
        if style and not page:
            page = re.search(r'设置项|配置项|面板(?!的?(?:接缝|纹理|贴图|模型|方块))', part)
        if not page:
            continue
        if style:
            cues['gui_style'] = [page[0], style[0]]
            break
        after = part[page.end():]
        if re.match(r'的?(?:同步|逻辑|协议|接口|事件|数据|网络|翻译|图标|贴图|模型|配方)', after):
            continue
        action = re.search(r'(设计|制作|重做|做|新增|实现|绘制|重绘|design|create|make)[^，,]{0,24}$', part[:page.start()])
        if action or (action := re.match(r'\s*(设计|制作|重绘|怎么画|该怎么画)', after)):
            cues['gui_style'] = [page[0], action[1]]
            break
    return cues


def motion_cues(prompt: str, *, force_only=False) -> list[str]:
    """找出受托的动态观感，是否要验游戏合成另由交付环境决定。"""
    for task in scoped_tasks(prompt):
        if not task.unrelated and (cues := motion_in_task(scene_text(task.positive), force_only=force_only)):
            return cues
    return []


def motion_in_task(task, *, force_only=False):
    previous = None
    for clause in re.split(r'[，,]', task):
        part = re.split(r'不要改|不做|不改|不用验|无需|禁止|别改|\b(?:without|do not)\b', clause, flags=re.I)[0]
        if narrow_edit(part) or re.search(r'静态|图标|贴图|音效|配方|(?:只|仅).*(?:判定|伤害|数值|逻辑|冷却)|'
                                          r'(?:动画|动作|表现)(?:保持)?(?:不动|不变|不改)', part):
            previous = None
            continue
        # “高帧率下动作抽搐”描述采样条件；“播放动作时帧率抖动”描述性能。
        if previous and re.fullmatch(r'\s*(?:帧率越高|高帧率下?|\d+\s*fps(?:下|时)?)\s*', part, re.I):
            continue
        stutter = r'抽搐|抽动|抖动|回跳|跳变|卡顿|一抽一抽|一抖一抖|一卡一卡|一顿一顿|在抽(?!取|样|奖)|\bjitter\w*\b'
        part = re.sub(r'(?:网络|镜头|相机|帧率|帧时间|延迟|fps)(?:的|有时|出现|明显|不时|会|在|很|严重|剧烈|频繁|偶尔|一直|\s)*'
                      rf'(?:{stutter}|不平滑|不流畅|不稳定|波动)', '', part, flags=re.I)
        motion = re.search(r'动画|动作|移动|运动|位移|插值|跨刻|转身|转头|转向|过弯|步态|走动|走路|行走|奔跑|跑起来|飞行|游动|骨骼|牵引|拉过|拽|挥击|挥砍|砸地|扑击|冲刺|回收|'
                           r'\b(?:animation|movement|motion|interpolation|swing)\b', part, re.I)
        force = r'像.{0,4}平移|太软|软滑|发飘|没(?:有)?力|传力|力度|力量感|重量感|打击感|冲击(?!波)|爆发力|\b(?:impact|weightless)\b'
        timing = stutter + r'|流畅|平滑|刻间连续|越抖|越抽|走走停停|\b(?:smooth\w*|jerky)\b'
        quality = re.search(force if force_only else force + '|' + timing, part, re.I)
        if quality and (motion or previous):
            return [(motion or previous)[0], quality[0]]
        if pull := re.search(r'猛(?:拉|拽)|突然(?:拉走|拽走)|绷紧.{0,10}(?:拉|拽|带走)', part):
            return [pull[0]]
        previous = motion
    return []
