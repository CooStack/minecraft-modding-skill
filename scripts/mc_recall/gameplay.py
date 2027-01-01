"""玩法与表现的同名线索按其所在语段、目标和结果解释。"""
import re

from .scenarios import DECORATION, LAND_FEATURE, WEAK_GENERATION
from .terms import FLAT_ART, MEDIA_DOMAINS


def behavior(task):
    text = task.positive
    facts = task.aliases
    revealed = {}
    if 'entity' in facts and (following := re.search(r'跟随|跟着|追踪主人', text)):
        revealed['ai'] = [following[0]]
    if (action := re.search(r'优先追|优先攻击|切换目标|优先锁定|脱战回血|脱战回满', text)) and re.search(r'boss|首领|怪物|生物|敌人|仇恨', text, re.I):
        revealed['ai'] = [action[0]]
    if 'recipe' in facts and (members := re.search(r'(?:其他|别的|多个|不同)模组.{0,16}(?:提供|材料|原料|通用|兼容)|(?:不想|不要|不用|别)(?:逐个|一个个|挨个)列', task.raw)):
        revealed['tag'] = [members[0]]
    if status := re.search(r'(?:减速|加速|中毒|虚弱|抗性)(?=效果|状态|\s*[一二三四五六七八九十百\d]+\s*秒)', text):
        revealed['effect'] = [status[0]]
    if (structure := re.search(r'(?:生成|刷出).{0,12}(?:哨塔|瞭望塔|遗迹|建筑|村落|营地|城堡|地牢|神庙|村庄)', text)) and re.search(
            r'群系|世界|雪山|沙漠|平原|森林|山地|地表|海底|地形|自然生成', text) and not re.search(r'指令|命令|图标|贴图|示意图', text):
        revealed['placement'] = [structure[0]]
    if 'machine' in facts and _machine(task, facts) and (resume := re.search(r'保留|恢复|暂停|保存|重启|断点|重进', text)):
        revealed['save'] = [resume[0]]
    if reward := _reward(task):
        revealed['loot'] = [*facts.get('storage', ()), reward[0]]
    if dropped := _lost(task):
        revealed['save'] = [dropped[1]]
    return revealed


def _reward(task):
    storage = task.aliases.get('storage')
    if storage and set(storage) <= {'箱子', 'chest', '容器'}:
        return re.search(r'概率|随机奖励|抽取|战利品|奖励池|\bloot\b', task.positive, re.I) or re.search(
            r'(?:矿井|遗迹|地牢|村庄|要塞).{0,8}(?:箱子|宝箱).{0,12}(?:开到|开出|刷出)', task.positive)
    return re.search(r'(?:矿井|遗迹|地牢|村庄|要塞).{0,8}宝箱.{0,12}(?:开到|开出|刷出)', task.positive)


def _lost(task):
    return re.search(r'背包.*(?:捡起|捡回|拾取).*(没了|消失|清空)', task.positive)


def _machine(task, facts):
    if facts['machine'] != ['机器']:
        return True
    text = task.positive
    if 'provider_api' in facts and not re.search(r'配方|加工|工序|生产', text):
        return False
    return re.search(r'机器(?!人)', text) and (not re.search('机器(?:的)?(?:菜单|面板|界面)', text)
                                            or re.search(r'启停|运行|工作|生产|工序|进度|电量', text))


def _storage(task, facts):
    if (_reward(task) and set(facts['storage']) <= {'箱子', 'chest', '容器'}) or (_lost(task) and facts['storage'] == ['背包']):
        return False
    text = task.positive
    if re.search(r'(?:只读|只显示|显示|查看|观察|展示).{0,6}(?:库存|容器|背包)', text) and not re.search(r'转移|取出|放入|交换|移入|存取', text):
        return False
    return not (facts['storage'] == ['背包'] and re.search(r'看[看下]|查看|检查|打开', text) and
                not re.search(r'开发|实现|修复|同步|存储|转移|丢失|复制|界面|菜单', text))


def terrain_terms(task):
    terms = task.aliases.get('worldgen', ())
    if not WEAK_GENERATION.intersection(terms):
        return terms
    # 发生地点只是限定语，生成频率的对象须是地形或自然装饰。
    supported = set()
    for part in task.clauses:
        subject = re.sub(rf'(?:{LAND_FEATURE}|树林)(?:群系)?(?:中|里|内|附近|周围)的?', '', part)
        if re.search(rf'{LAND_FEATURE}|{DECORATION}|世界生成|地物|矿[物石脉团床]|岩层|池塘|树林|树木', subject):
            supported.update(t for t in WEAK_GENERATION if t in subject)
    return [t for t in terms if t not in WEAK_GENERATION or t in supported]


def _worldgen(task, facts):
    return not (facts['worldgen'] == ['维度'] and not re.search(r'生成|创建|新增|添加|地形', task.positive) or
                facts['worldgen'] == ['结构'] and facts.keys() & MEDIA_DOMAINS)


def _item(task, facts):
    return not (facts['item'] == ['item'] and re.search(r'\bitem\.[\w.-]+', task.positive) and 'resource' in facts or
                'machine' in facts and _machine(task, facts) and 'storage' in facts and _storage(task, facts))


def _mentions_only(task, facts, domain):
    """区分要编辑的游戏对象和仅被画出、渲染或配音的题材。"""
    terms = facts[domain]
    text = task.positive
    if (domain in ('block', 'item', 'entity') and 'render' in facts and 'ai' not in facts and
            not re.search(r'存储|属性|组件|数量|交互|注册|放置|行为|寻路|仇恨', text)):
        return True
    if not facts.keys() & MEDIA_DOMAINS:
        return False
    relevant = [clause for clause in task.clauses if any(t in clause.casefold() for t in terms)]
    if not relevant:
        return False
    if domain in ('item', 'storage') and ('one_sentence_art' in facts or 'material' in facts) and (
            set(terms) <= {'物品', '道具', 'item', '背包', '箱子'} and all(FLAT_ART.search(c) for c in relevant)):
        return True
    if re.search(r'注册|控制器|存储|配方|逻辑|联机|网络|同步|交互|掉落|代码|接口|报错|加载|属性|倍率|判定|指令', text):
        return False
    return all(re.search(r'建模|模型|贴图|纹理|动画|动作|特效|像素|图标|造型|骨骼|音效', clause)
               and not re.search(r'有电|停工|保留|菜单显示|增加|减少', clause) for clause in relevant)


FILTERS = {
    'machine': _machine,
    'storage': _storage,
    'item': _item,
    'worldgen': _worldgen,
    'energy': lambda t, f: not ('vfx_light' in f and f['energy'] == ['能量'] and
                                not re.search(r'容量|消耗|能耗|上限|储能|传输|同步|扣除|配方|接口|逻辑|数值', t.positive)),
    'ai': lambda t, f: f['ai'] != ['行为'] or re.search(r'行为(?!不变|等价|保持|未变|无变化)|生物|怪物|实体|寻路', t.positive),
}


def applicable(task, facts, domain):
    if domain in ('machine', 'item', 'entity', 'storage', 'block', 'gui') and _mentions_only(task, facts, domain):
        return False
    return domain not in FILTERS or FILTERS[domain](task, facts)
