"""裁剪提示里的背景对象。仅决定候选范围，不代替实际差异与契约检查。"""
import re


ASSET_NOUN = r'(?:模型|建模|动画|动作|贴图|纹理|特效|粒子|着色器|音效|声音|音频|拟音|混音|声效|图标)'
_ASSETS = rf'{ASSET_NOUN}(?:\s*(?:[、和与及]|以及)\s*{ASSET_NOUN})*'
# 仅排除独立的范围声明，保留“不调整动画就会跳帧”等问题描述和另行委托的验收。
_NO_ADJUST = re.compile(
    r'(^(?:\s*(?:minecraft|mc|我的世界)(?:\s*模组)?[:：]?)?|(?<=[，。；,;!?！？\n]))[ \t]*'
    rf'(?:不调整\s*{_ASSETS}|{_ASSETS}\s*都?不调整)[ \t]*'
    r'(?=[，。；,;!?！？\n]|$)(?![，,]\s*(?:就|则|会|导致|仍然|还是))', re.I)
_GUIDE = (r'minecraft[- ]modding[- ]guide|我的世界模组开发向导|(?<![a-z0-9_])(?:skill|guide)(?![a-z0-9_])|技能文档|'
          r'(?:建模|模型|动画|特效|贴图|音效(?:设计)?|声音设计|模组开发|mc\s*开发)\s*(?:相关的?)?(?:向导|指导|指南(?!针)|参考|规范|教程)|'
          r'(?:自动)?(?:检索|召回|推荐|注入)(?:代码|逻辑|机制|规则|脚本)')
_MAINTAIN = r'修改|修复|审查|审计|检查|排查|维护|更新|优化|完善|调整|重构|编辑|评估|清理|纠正|改进|改写|修订|review|update|maintain|improve'
_GAME_TASK = (r'制作|绘制|实现|新增|添加|建模|做一|做个|(?:做|修改|修复|调整|优化).{0,20}'
              r'(?:模组|物品|方块|怪物|生物|配方|注册|存档|伤害|模型|建模|动画|贴图|纹理|特效|粒子|着色器|音效|声音|音频|拟音|混音|声效|图标)|'
              r'[在给为].{0,20}(?:工程|项目|模组)|(?:进游戏|游戏内|实机)(?:测试|验证|复测|检查)|(?:implement|create|fix)\b')


def guide_tasks(prompt: str) -> str:
    """维护指南时只保留另行委托的开发任务；按指南制作仍是开发。"""
    prompt = _NO_ADJUST.sub(r'\1', prompt)
    if not re.search(rf'(?:{_MAINTAIN})[^，。；,;\n]{{0,32}}(?:{_GUIDE})|'
                     rf'(?:{_GUIDE})[\s\S]{{0,80}}?(?:误导|污染|有问题|混入|进行(?:审查|审计|检查)|是否合理|'
                     rf'(?:需要|应该|应当|必须|要|请|帮我)(?:{_MAINTAIN})|(?:测试|验证|验收|检索|注入|审查)(?:策略|流程|范围|规则|逻辑|机制))', prompt, re.I):
        return prompt
    tasks = []
    for part in re.split(r'[；。;\n]|(?:[，,]\s*)?(?:另外|同时|还要|再帮我|并在|以及)', prompt):
        if (not re.search(_GUIDE, part, re.I) and not re.search(r'用例|示例|反例|举例|例如|比如|example|检索|注入规则|门禁|验收规则|验证策略', part, re.I)
                and re.search(_GAME_TASK, part, re.I)):
            tasks.append(part)
    return '，'.join(tasks)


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
    if not text or re.search(r'并|同时|另外|还要|以及|顺便|\band\b', text, re.I):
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
        if re.search(rf'(?:{_TEXT})$|(?:显示名(?:称)?|中文名|英文名|名称|名字)(?:从.+?)?(?:改为|改成|换成|改叫)|(?:只|仅)(?:需|要)?翻译', text, re.I):
            return 'text'
    if re.search(r'等价重构|无行为变化的重构|(?:只|仅)(?:做)?(?:内部)?重构|behavior[- ]preserving refactor', text, re.I):
        return 'refactor'
    return ''


def motion_cues(prompt: str, *, force_only=False) -> list[str]:
    """找出受托的动态观感，是否要验游戏合成另由交付环境决定。"""
    previous = None
    for part in re.split(r'[，,]|(?=[。；;\n!?！？])|(?:并且?|同时|另外|以及|还要)(?=补|加|做|改|修|调|验)', guide_tasks(prompt)):
        if re.match(r'[。；;\n!?！？]', part):
            previous = None
        if narrow_edit(part) or re.search(r'静态|图标|贴图|音效|配方|(?:只|仅).*(?:判定|伤害|数值|逻辑|冷却)|'
                                          r'(?:动画|动作|表现)(?:保持)?(?:不动|不变|不改)', part):
            previous = None
            continue
        part = re.split(r'不要改|不做|不改|不用验|无需|禁止|别改|\b(?:without|do not)\b', part, flags=re.I)[0]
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
