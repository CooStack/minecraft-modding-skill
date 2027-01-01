"""场景关系要求对象、行为和结果出现在同一任务中。"""
import re

from .terms import DOMAINS

LAND_FEATURE = r'地形|地貌|地标|群系|山[峰脉地群坡谷]|高山|高原|丘陵|台地|峡谷|平原|森林|湖泊|河流|沙漠|绿洲|礁|洞穴|遗迹|村庄|地牢|建筑|结构'
DECORATION = r'装饰|藤[蔓条]|植被|花草|野花|灌木|水草|蘑菇|[冰石]锥|钟乳石|石笋|垂挂|挂点|簇生|挂藤|地衣|苔藓|树根|落叶'
WEAK_GENERATION = {'自然生成', '生成高度', '生成频率', '生成密度'}

# 同一任务内同时命中对象和关系。使用原话作检索线索，范围标签仅定位经验卡。
RESULT_CUES = {
    'passage': (r'楼梯|木梯|台阶|阶梯|斜井|坡道|斜坡|梯井|桥洞|门洞|入口|通道|走廊|隧道|矿洞|地道|转角|横梁|门槛|地牢|跨阶',
                r'卡头|碰头|撞头|卡住|卡在|堵住|[进出上下过走]不[去来了动通]|走不进|无法通过|通行|净空|实走|走通'),
    'connections': (r'栅栏|护栏|围栏|栏杆|墙体|石墙|玻璃板|铁栏杆|管道|管线|电缆|围墙',
                    r'没(?:有)?连|不连|连不|连接方向|断开(?!连接)|断了|断口|断成|只[剩有].{0,6}柱|邻接|邻居更新|连接状态'),
    'cavity': (r'洞穴|洞壁|洞口|山腹|洞腔|洞群|洞窟|山体|岩洞|溶洞',
               r'竖井|直壁|笔直|垂直|贯穿|上下对齐|重合|连续空段|直上直下|重复轮廓'),
    'intercept': (r'冲锋|俯冲|突进|扑击|冲撞|飞扑|追击|投射物|炮弹|箭矢|射出的箭|飞弹|拦截',
                  r'横移|移动目标|走位|疾跑|变向|躲不?[开过避]|预判|提前量|掠过|穿过|穿透|漏[判击]|擦边|扫掠|撞不到'),
    'payload': (r'转盘|转环|圆盘|传送带|输送带|托盘|货架|展架|挂架|货舱|料槽|槽位|逐槽|每格|[多各两三四五六七八九十\d]格|公转|随.{1,12}旋转',
                r'物品|货物|货箱|货载|载物|工件|原料|材料|燃料|矿物|展示物|货品',
                r'只(?:能)?[看画]|只出现|显示|展示|渲染|跟[随着]|随动|一起[转动]|绕转|公转|自转|旋转|朝向镜头|交接|入仓|出料|悬浮|漂移'),
    'payout': (r'取出|取走|取货|部分领取|快捷转移|快速转移|结果槽|产出槽|输出槽|出炉|提取',
               r'经验|奖励|领奖|统计|成就|清账|重复[领发]|漏发|多发|少发|实收|部分|只拿|满包|余量|鼠标栈|光标栈'),
}


SCENE_MEDIA = re.compile(r'图标|贴图|壁画|音效|声音|音频|提示音|开箱声|翻译|字幕|着色器|粒子|注册名|文件|(?:资源|奖励表|战利品表|配置)路径')
SCENE_SPLIT = re.compile(r'[，。；,;！？!?\n]|(?:并且?|同时|以及|和)(?=修复|修改|检查|调整|更新|添加|制作|重做|设计|绘制)')


# 粒子和模型可能正是对照证据，不能套用玩法故障的媒介排除。
def overlay_cues(text):
    # 去掉无关的对照分句，保留“原版正常，另一类不显示”这类跨分句关系。
    for sentence in re.split(r'[。；;！？!?\n]', text.casefold()):
        part = '，'.join(clause for clause in re.split(r'[，,]|(?:同时|另外|并且)(?=修复|检查|修改)', sentence)
                        if not re.search(r'hud|屏幕边缘|界面|物品栏|菜单|图标|(?:只|仅)(?:做|要|改|调整|制作).{0,20}粒子', clause))
        if alias := next((cue for cue in DOMAINS['entity_overlay'].split() if cue in part), None):
            return [alias]
        for subject, symptom in (
            (r'附加层|附着层|覆盖层|georenderlayer', r'[没未不](?:有)?(?:走|触发|执行|调用|显示)|缺失|消失|错位|串姿|重复提交'),
            (r'原版.{0,6}(?:正常|可见|有显示)', r'(?:模组生物|自定义实体|模组实体|geo(?:模型|实体)|geckolib).{0,12}(?:不显示|看不见|没(?:有)?显示|缺层)'),
            (r'冻住|受冻|冰封|石化|状态生效', r'(?:只[有剩]|仅有|只(?:能)?看[见到])粒子'),
            (r'冰壳|霜纹|贴面|石化层|贴身护盾|实体外壳|模型外壳|(?:甲片|骨骼|模型|生物|实体|geckolib).{0,8}(?:护盾|铜锈|石化)',
             r'漂移|错位|串姿|漏面|闪烁|不显示|消失|不跟随|只在部分|缺层|缺失|没(?:有|画出)(?:冰壳|霜纹|外壳|贴面|石化层|护盾)'),
        ):
            if (a := re.search(subject, part)) and (b := re.search(symptom, part)):
                return [a[0], b[0]]
    return []


def result_scenarios(text):
    """把无主语结果短句接回前项；表现正常只是对照，不应遮掉后面的故障。"""
    result = {}
    if '，' in text or ',' in text:
        text = re.sub(r'[，,]\s*(?=(?:玩家|坐骑|转角|物品|货物|经验|奖励|结果|仍然|总是|但是|却|但)?(?:[进出上下过走]不|卡头|卡住|撞头|没连|连不|只剩|只显示|不动|没跟|重复|会重复|穿过|穿透|不扣血|打不中|没伤害|躲不))', ' ', text)
        text = re.sub(r'[，,]\s*(?=(?:只|仅)(?:需|要)?(?:改|调整|修改|换|做)\s*(?:提示|文案|颜色|贴图|材质|图标|模型|音效|声音|伤害|倍率|配方|冷却))', ' ', text)
    for part in SCENE_SPLIT.split(text):
        if re.search(r'(?:只|仅)(?:需|要)?(?:改|调整|修改|换|做).{0,32}(?:颜色|材质|模型|文案|伤害(?:数值|值)?$|倍率|配方|总数|汇总|冷却)|(?:更?换|调整|修改)个?(?:颜色|配色|材质)', part):
            continue
        contrast = re.split(r'但是?|却|仍然', part)[-1]
        if SCENE_MEDIA.search(contrast):
            continue
        for domain, patterns in RESULT_CUES.items():
            if domain == 'payload':
                if re.search(r'物品栏|背包|界面|菜单|汇总|总数|仅?显示.{0,6}数量', part):
                    continue
            elif re.search(r'特效|动画|模型', contrast):
                continue
            if alias := next((a for a in DOMAINS[domain].split() if a in part), None):
                result[domain] = [alias]
            else:
                cues = []
                for pattern in patterns:
                    if not (match := re.search(pattern, part)):
                        break
                    cues.append(match[0])
                else:
                    result[domain] = list(dict.fromkeys(cues))
    return result


def world_scenarios(text):
    """按同一分句中的场景和玩家结果匹配，避免将图标题材、纯配置当作玩法。"""
    result = {}
    text = re.sub(r'[，,]\s*(?=(?:从)?(?:出生点|起点|玩家视角)|探索时|没(?:有)?空间|太小|看不见|遇不到|找不到|难找|无法躲避|太密|太多|太陡|缓升)', ' ', text)
    for part in SCENE_SPLIT.split(text):
        if '模型' in part or SCENE_MEDIA.search(part):
            continue
        land = re.search(LAND_FEATURE, part)
        if land:
            if search := re.search(r'探索|遇到|遇不|找不到|难找|没(?:有)?看到|看不到|看不见|罕见|太少|多远|视距|可见距离|命中率|连片|取样|采样|可遇性|(?:地形|地貌|地标|群系)分布', part):
                result['discovery'] = [land[0], search[0]]
            if slope := re.search(r'缓坡|太陡|坡度|缓升|平缓|宽阔|台面宽度|坡坎|纵断面|横断面|四邻高差', part):
                result['slope'] = [land[0], slope[0]]
        natural = re.search(r'矿洞|洞[顶壁穴窟里中]|林下|地下|丛林|天然|自然生成|世界生成|自然装饰|地表|(?:森林|草原|山谷|沙漠|沼泽)[里中]', part)
        density = re.search(r'太多|过多|太密|过密|太稀|密度|减半|砍掉一半|覆盖率|根数|生成频率|太长|太短|单体长度|只缩短', part)
        if natural and density and not re.search(r'手放|手摆|玩家放|特效|技能|攻击|刷怪|怪物|敌人', part):
            decor = re.search(DECORATION, part)
            if decor:
                result['decoration'] = [natural[0], decor[0], density[0]]
        room = re.search(r'试炼|地牢|副本|遗迹|神殿|要塞|迷宫|墓穴|战斗[房厅区]|竞技场|刷怪笼|宝藏箱|宝箱|宝库', part)
        if room and not re.search(r'(?:只|仅).*(?:概率|权重|抽数|掉落率|路径|解码)', part):
            actions = re.findall(r'大厅|太小|空间|站位|躲避|撤退|回路|可达|打怪|刷怪笼|刷怪|出怪|敌群|怪物|宝藏?箱|箱子|宝库|奖励|取物|打不开|开箱|领奖|通关|续建', part)
            if any(action not in room[0] for action in actions):
                result['encounter'] = list(dict.fromkeys([room[0], *actions]))
    return result
