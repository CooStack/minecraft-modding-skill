"""领域身份、词典及关系。每个领域只声明一次，所有检索通道用同一组标签。"""
import json
from pathlib import Path
import re

if '.' in __package__:
    from ..mc_prompt_scope import FLAT_ART as FLAT_ART
else:
    from mc_prompt_scope import FLAT_ART as FLAT_ART


def _directory():
    specs = json.loads(Path(__file__).with_name('domains.json').read_bytes())
    channels = {name: set() for name in ('concept', 'scenario', 'check', 'client', 'media', 'mechanism', 'brief', 'effect')}
    words, contextual, relations, model = {}, set(), [], set()
    for key, spec in specs.items():
        channel = spec['channel']
        channels[channel].add(key)
        words[key] = spec['terms']
        if spec.get('scope') == 'model':
            model.add(key)
        if channel in ('effect', 'brief') or spec.get('context'):
            contextual.add(key)
        if spec.get('related'):
            relations.append(((key,), spec['related']))
        for other, targets in spec.get('with', {}).items():
            relations.append(((key, other), targets))
    for sources, targets in relations:
        if missing := set(sources).union(targets) - words.keys():
            raise ValueError(f'{sources} 引用了不存在的领域：{missing}')
    return words, channels, contextual, relations, model


DOMAINS, CHANNELS, CONTEXT_ONLY, RELATIONS, MODEL_DOMAINS = _directory()


def tags(keys):
    # 专项以首词匹配卡片入口；普通概念没有专属卡片时仍可查标题和摘要。
    lookup = {DOMAINS[k].split()[0]: k for k in keys}
    if len(lookup) != len(keys):
        raise ValueError('领域标签重复，请检查 domains.json 的首词')
    return lookup


VFX = tuple(k for k in DOMAINS if k in CHANNELS['effect'])
BRIEF_DOMAINS = CHANNELS['brief'] | CHANNELS['effect']
ASSET_MECHANISMS = BRIEF_DOMAINS | CHANNELS['mechanism']
MEDIA_DOMAINS = ASSET_MECHANISMS | CHANNELS['media']
MEDIA = 'references/experience/media.md'
MECHANISM_TAGS = tags(ASSET_MECHANISMS)
CHECK_TAGS = tags(CHANNELS['check'])
SCOPED = CHANNELS['scenario'] | CHANNELS['check'] | CHANNELS['client']
SCOPE_TAGS = tags(SCOPED)

INTENTS = {
    'add': '新增 添加 新建 加入 加个 加 实现 制作 做一个 做个 做个新的 生成 add create implement make',
    'modify': '修改 改成 更改 调整 改为 change modify update',
    'fix': '修复 解决 修好 bug 修一下 fix broken failed',
    'diagnose': '排查 异常 报错 崩溃 分析 不会 不动 不更新 没有 丢失 失败 原因 找不到 错误 闪退 crash error exception debug diagnose duplicate',
    'optimize': '性能 优化 卡顿 开销 耗时 optimize performance lag',
    'refactor': '重构 抽取 拆分 refactor', 'migrate': DOMAINS['migration'],
    'replace': '替换 取代 废弃 replace deprecated', 'build': DOMAINS['build'],
    'render': DOMAINS['render'], 'server': '服务端 专服 服务器 server dedicated',
    'multiplayer': '多人 联机 同时 multiplayer dedicated 专服', 'persist': DOMAINS['save'],
    'resource': DOMAINS['resource'] + ' 音效 语言包', 'model': DOMAINS['model'] + ' 动画 animation geckolib',
    'test': DOMAINS['test'], 'design': '设计 方案 架构 design architecture',
    'consult': '如何 怎么 为什么 能否 区别 解释 原理 咨询 怎么办 怎么样 是否 how why explain what',
}
LOCAL_EDIT = re.compile(r'(?:只|仅)(?:改|换|调整|修改)|换色|改色|重着色|\brecolou?r\b', re.I)
# 单独命中媒介词时只查通则。
MEDIUM = set('模型 建模 造型 几何 图标 像素画 贴图 纹理 材质 动画 动作 渲染 特效 粒子 着色器 发光 音效 声音 物品 实体 方块 model models modeling animation texture particle particles shader vfx'.split())
# 推荐项目案例时还要匹配对象、媒介和一般操作之外的线索。
GENERAL_CUES = MEDIUM | set('机器 设备 菜单 界面 面板 库存 配方 效果 显示 数量 保留 持续 伤害 判定 生物 行为 注册 创造栏 玩家 客户端 服务端 目标'.split())
TECHNICAL = re.compile(r'注册|路径|配置|加载器|接口|渲染器|代码|控制器|数据建模|数学建模|\b(?:register|path|loader|renderer|controller)\b', re.I)

MC = re.compile(r'minecraft|我的世界|模组|方块实体|联机|专服|区块|物品栏|合成表|掉落表|(?<![a-z0-9_])(?:mc|geckolib|blockbench(?:[ -]?mcp)?|bbmodel)(?![a-z0-9_])|\b(?:neoforge|forgegradle|fabricmc|blockentity\w*|tileentity|itemstack|deferredregister|mobeffect|gametest|recipeserializer|custompacketpayload)\b', re.I)
LOADERS = re.compile(r'(?<![a-z])(neoforge|forge|fabric|quilt)(?![a-z])')


def normalize(text):
    words = re.sub(r'([a-z])([A-Z])', r'\1 \2', text).replace('_', ' ')
    words = re.sub(r'\b(block|tile)\s+entit(y|ies)\b', r'\1entit\2', words, flags=re.I)
    return words.casefold().replace('方块实体', 'blockentity').replace('数据生成', 'datagen')


def matches(text, dictionary):
    """小范围（已指定媒介或领域）的字面查证。"""
    words = set(re.findall('[a-z][a-z0-9_]*', text))
    return {key: hits for key, terms in dictionary.items()
            if (hits := [t for t in terms.split() if (t in words if t.isascii() else t in text)])}


class Lexicon:
    """一次索引别名。ASCII 按标识符查，其他文字仅检查输入中出现的首字符。"""

    def __init__(self, aliases):
        self.words = {}
        self.initials = {}
        for i, (domain, terms) in enumerate(aliases.items()):
            for j, term in enumerate(terms.split()):
                entry = (i, j, domain, term)
                if term.isascii():
                    self.words.setdefault(term, []).append(entry)
                else:
                    self.initials.setdefault(term[0], []).append(entry)

    def find(self, text):
        hits = [hit for word in set(re.findall('[a-z][a-z0-9_]*', text))
                for hit in self.words.get(word, ())]
        hits.extend(hit for char in set(text) for hit in self.initials.get(char, ()) if hit[3] in text)
        result = {}
        for _, _, domain, term in sorted(hits):
            result.setdefault(domain, []).append(term)
        return result


INTENT_INDEX = Lexicon(INTENTS)
DOMAIN_INDEX = Lexicon(DOMAINS)
