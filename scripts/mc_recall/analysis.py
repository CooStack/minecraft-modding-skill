"""把委托变成互相隔离的查询计划。领域决策只消费本语段的证据，汇总视图不参与推断。"""
import re
from time import perf_counter

from . import engineering, gameplay, motion, scenarios, sound, visual
from .request import commissions
from .scoring import independent_terms
from .terms import (ASSET_MECHANISMS, CHANNELS, CONTEXT_ONLY, DOMAIN_INDEX, FLAT_ART,
                    INTENT_INDEX, LOADERS, MC, MEDIA_DOMAINS, RELATIONS, SCOPED, TECHNICAL, normalize)
if '.' in __package__:
    from ..mc_prompt_scope import GAME, MC_MOB, OPT_OUT, gui_cues, scene_text
else:
    from mc_prompt_scope import GAME, MC_MOB, OPT_OUT, gui_cues, scene_text


_SPECIALIZED = MEDIA_DOMAINS | SCOPED


class Task:
    """一个任务的原话、正负范围、语义线索。先收集，后判断；过滤规则之间无写入顺序依赖。"""

    def __init__(self, scope, text, target, *, game_context=False):
        self.request = scope
        self.mentioned = frozenset(target)
        self.targets = {k: list(target.get(k, ())) for k in ('versions', 'loaders')}
        self.raw = scope.raw
        self.game_context = game_context
        self.excluded = scope.excluded
        self.positive = re.sub(r'([构创搭新])建(?=模组|模块)', r'\1建 ', text)
        self.scene = scene_text(self.positive)
        self.clauses = re.split('[，,]', self.positive)
        self.text = self.positive.casefold().replace('方块实体', 'blockentity')
        self.normalized = normalize(self.positive) + ' ' + self.text
        self.technical = TECHNICAL.search(self.positive)
        self.aliases = DOMAIN_INDEX.find(sound.lexical_text(self.normalized))
        self.intents = list(INTENT_INDEX.find(self.normalized))
        if re.search(r'(?:exception|error)\b', self.normalized) and 'diagnose' not in self.intents:
            self.intents.append('diagnose')

    def observations(self):
        facts = {k: v for k, v in self.aliases.items() if k not in CONTEXT_ONLY}
        if 'worldgen' in facts:
            facts['worldgen'] = gameplay.terrain_terms(self)
        if sources := sound.sources(self.positive, facts.get('sound', ())):
            facts['sound'] = sources
        facts.update(scenarios.result_scenarios(self.positive))
        facts.update(scenarios.world_scenarios(self.positive))
        if overlay := scenarios.overlay_cues(self.positive):
            facts['entity_overlay'] = overlay
        facts.update(gui_cues(self.positive + (' 渐变' if '渐变' in self.excluded else '')))
        # 保留短句里的工程证据；消歧后剔除的词不再参与排序。
        self.scoped_brief = self.game_context and len(independent_terms(t for hits in facts.values() for t in hits)) >= 2
        facts.update(visual.asset_briefs(self.positive, self.scene))
        for support in (engineering.explicit_contracts(self), gameplay.behavior(self)):
            for key, terms in support.items():
                facts.setdefault(key, terms)
        self.dedicated_test = bool(facts.keys() & {'client_setup', 'ingame_regression'} and 'diagnose' not in self.intents)
        return facts

    def interpret(self):
        facts = self.observations()
        loading = engineering.class_loading(self, facts)
        if loading:
            facts['side'] = [t for t in facts['side'] if t.endswith(('exception', 'error')) or t == '类加载'] or facts['side']
        denies = set(DOMAIN_INDEX.find(normalize(self.excluded) + ' ' + self.excluded.casefold())) if self.excluded else set()
        # 职责禁用阻止推断，不将被禁领域的每个别名都当成全文禁词。
        unavailable = visual.exclusions(self)
        for key in unavailable:
            facts.pop(key, None)
        self.direct = {k: terms for k, terms in facts.items() if terms
                       and not (loading and k in ('gui', 'inventory_ui', 'gui_style'))
                       and (k not in engineering.FILTERS or engineering.FILTERS[k](self, facts))
                       and gameplay.applicable(self, facts, k) and visual.applicable(self, facts, k)}
        self.negative = denies - self.direct.keys()
        # 用途蕴含的表现已经在专业解析器中核对过施动者、动作、目标和纯数值例外。
        # 不再用针对单个多义词的过滤器否决整组关系证据。
        for domain, cues in motion.action_briefs(self.scene, self.request).items():
            if domain not in self.negative and domain not in unavailable and not visual.attribute_only(self, domain):
                self.direct.setdefault(domain, cues)
        if 'migration' not in self.direct and 'migrate' in self.intents:
            self.intents.remove('migrate')
        self.inferred = links(self, unavailable)
        self.evidence = _game_evidence(self)
        return self

    def scope(self, project):
        # 比较、迁移指定了多个来源时不把当前工程的值拼成新目标。
        return {key: project[key] if key not in self.mentioned and len(project[key]) == 1 else values
                for key, values in self.targets.items()}


def links(task, unavailable):
    direct = task.direct
    if 'side' in direct and 'diagnose' in task.intents and re.search(r'类加载|classnotfound|noclassdef|加载失败', task.normalized):
        return {}
    blocked = direct.keys() | task.negative | unavailable
    if direct.keys() & {'datagen', 'tag'}:
        blocked.add('item')
    result = {}
    for sources, targets in RELATIONS:
        if all(source in direct for source in sources):
            for target in targets:
                if target not in blocked:
                    result.setdefault(target, []).append(' '.join(sources))
    return result


def _game_evidence(task):
    text, direct = task.normalized, task.direct
    mod = re.search(r'模组|minecraft\s*(?:mod|模组)|\bmod\b|mc模组|minecraft mod|loader|api|\.gradle|\.java\b|\.kt\b|服务器', text)
    return bool('mob_family' in direct and MC_MOB.search(task.text) or task.scoped_brief or
                task.game_context and (direct.keys() & _SPECIALIZED or
                                       task.intents and direct.keys() & {'block', 'entity', 'item', 'recipe', 'gui', 'render', 'save', 'worldgen'}) or
                MC.search(text) and (mod or len(direct) >= 2 or direct.keys() & _SPECIALIZED) or
                LOADERS.search(text) and direct and 'microsoft fabric' not in text or
                'block' in direct and '方块' in text and len(direct) > 1 and not FLAT_ART.search(task.positive) or
                'machine' in direct and direct.keys() & {'storage', 'tick', 'gui', 'energy'} or
                'side' in direct and re.search('单人|单机|专用服务器', text) or
                'save' in direct and re.search('世界|玩家', text) or 'gui' in direct and 'energy' in direct or
                'entity' in direct and 'animation' in direct or 'item' in direct and direct.keys() & {'resource', 'model', 'storage'})


def admitted(task, project, host, model_workspace):
    if not task.direct:
        return False
    subject, direct = task.positive.casefold(), task.direct
    if host != 'dsh':
        return task.evidence or project['minecraft'] or model_workspace
    tooling = re.search(r'dsh|deepseek harness|\bmcp\b|blockbench[ -]?mcp|skill|上下文|提示词|插件管理|工具注册|工具列表|hook', subject)
    gameplay = direct.keys() & {'block', 'recipe', 'loot', 'worldgen', *CHANNELS['scenario'], 'entity', 'machine', 'datagen', 'particle', 'chunk'}
    asset = re.search(r'(?:制作|绘制|画|设计|修改|导出|做|create|model)\s*.{0,20}(?:模型|贴图|纹理|动画|uv|texture|animation)', subject)
    setup = tooling and re.search(r'工具(?:注册|列表)|加载失败|安装插件|插件管理|\b(?:dsh|hook)\b|deepseek harness', subject)
    bb = 'blockbench' in subject or 'bbmodel' in subject
    asset = asset or (bb and not setup and direct.keys() & ASSET_MECHANISMS)
    specific = re.search(r'net\.minecraft|blockentity|itemstack|deferredregister|geckolib|mixin|runclient|runserver|forgegradle|neogradle|fabricmc', subject)
    tests = direct.keys() & {'client_setup', 'ingame_regression'}
    if tooling and not (gameplay or specific or asset or tests and not setup):
        return False
    if specific or task.game_context or task.targets['loaders'] or model_workspace or bb and asset or 'mob_family' in direct and MC_MOB.search(subject):
        return True
    return bool(project['minecraft'] and (gameplay or asset or tests or
                direct.keys() & {'inventory_ui', 'gui_style', 'feedback', 'hit_check', 'provider_api', 'placement'} or
                re.search(r'boss|首领|怪物|寻路|仇恨|药水|背包|漏斗|战利品|物品栏|(?:新增|添加|加个)指令|实体|装备|盔甲', subject) and
                direct.keys() & {'ai', 'save', 'effect', 'command', 'tick', 'model'} or
                '创造栏' in direct.get('registry', ()) or direct.keys() & ASSET_MECHANISMS or
                any(sound.sound_cues(subject, direct.get('sound', ()), review) for review in (True, False)) or
                task.evidence and direct.keys() & {'storage', 'energy', 'shader', 'item', 'registry', 'save', 'sync'}))


def plan(prompt, *, deadline=None):
    if len(prompt) > 8192 and OPT_OUT.search(prompt):
        return []
    prompt = prompt[:8192]
    parts = commissions(prompt)
    # 工程身份可共用；版本仅按语段衔接，动作、对象、豁免和错误现象始终独立。
    game_context = bool(GAME.search(prompt) or any('loaders' in target for _, _, target in parts))
    tasks = []
    for scope, part, target in parts:
        if deadline is not None and perf_counter() > deadline:
            raise TimeoutError
        tasks.append(Task(scope, part, target, game_context=game_context).interpret())
    return tasks


def aggregate(tasks):
    """旧查询 API 和诊断信息的只读投影；没有在不同任务之间构造新关联的权限。"""
    direct, inferred, negative, intents = {}, {}, set(), {}
    for task in tasks:
        negative.update(task.negative)
        intents.update(dict.fromkeys(task.intents))
        for target, values in ((direct, task.direct), (inferred, task.inferred)):
            for key, cues in values.items():
                target[key] = list(dict.fromkeys([*target.get(key, ()), *cues]))
    # 只汇总确实相同的组合。不能把一项的 Fabric 和另一项的 26.4 拼成一个新目标。
    targets = tasks[0].targets if tasks and all(t.targets == tasks[0].targets for t in tasks) else {'versions': [], 'loaders': []}
    return (direct, {k: v for k, v in inferred.items() if k not in direct}, sorted(negative - direct.keys()),
            list(intents), targets, any(t.evidence for t in tasks), not tasks)


def analyze(prompt):
    return aggregate(plan(prompt))
