"""从实际召回、手查与审查入口验证作用域；比较组合不变量，不绑定示例解法。"""
from contextlib import closing
from itertools import permutations
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
from time import perf_counter

import pytest

from scripts import mc_hook, mc_ideas, mc_review_detect
from scripts.mc_recall.analysis import plan
from scripts.mc_recall.index import Index
from scripts.mc_recall.terms import DOMAIN_INDEX, DOMAINS, matches


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    monkeypatch.setenv('MC_HOOK_CACHE', 'off')
    monkeypatch.delenv('MC_HOOK_FEEDBACK', raising=False)
    monkeypatch.delenv('MC_HOOK_BUDGET', raising=False)


def recalled(prompt, host='dsh', **options):
    trace = {}
    text = mc_hook.inject(dict(prompt=prompt, host=host, ttl=0, **options), trace)
    assert 'error' not in trace, (prompt, trace)
    assert mc_hook.env.cost(text) <= options.get('budget', 1500)
    assert len(trace['selected']) == len({c['id'] for c in trace['selected']})
    return trace


@pytest.mark.parametrize('host', ['dsh', 'codex'])
@pytest.mark.parametrize('left,right,expected', [
    ('修复方块实体无法保存的问题', '保存复测脚本', {'save', 'test', 'block'}),
    ('修复物品数据无法保存的问题', '保存单元测试脚本', {'save', 'test', 'item'}),
    ('新增一个方块', '优化实体渲染', {'block', 'render'}),
    ('新增一个物品', '优化方块渲染', {'item', 'render'}),
    ('设计设置页配色', '修复物品复制问题', {'item', 'gui_style'}),
    ('补充游戏内复测', '修复配方同步', {'ingame_regression', 'recipe'}),
])
def test_independent_commissions_commute(host, left, right, expected):
    results = []
    for first, second in permutations((left, right)):
        for connector in ['，另外', '；', '，同时', '。']:
            info = recalled('MC ' + first + connector + second, host, budget=1500)
            assert expected <= {c['domain'] for c in info['selected']}, (host, first, connector, info['tasks'])
            results.append({c['id'] for c in info['selected']})
    assert all(ids == results[0] for ids in results)


def test_composition_does_not_invent_relations_or_a_new_target():
    combined = recalled('MC 优化机器，另外设计菜单界面')
    assert 'sync' not in combined['inferred']
    assert 'sync' in recalled('MC 优化机器运行时的菜单界面')['inferred']
    mixed = recalled('MC 迁移到 Fabric 注册物品；升级到 26.4 修复配方')
    assert mixed['targets'] == {'versions': [], 'loaders': []}
    assert [s['scope'] for s in mixed['tasks']] == [
        {'versions': [], 'loaders': ['fabric']}, {'versions': ['26.4'], 'loaders': []}]
    assert 'save' not in recalled('MC 保存回归入口')['direct']
    assert 'block' not in recalled('MC 只优化方块渲染')['direct']
    assert not recalled('MC 不要新增方块并修改配方')['selected']


def test_budget_and_foreign_terms_do_not_depend_on_the_order():
    original = 'MC 新增一个方块'
    expected = recalled(original, budget=300)
    for sibling in ('优化数据库缓存和网络同步', '修改 React 组件的存储逻辑', '调整网页布局和渲染'):
        for prompt in (f'{original}，另外{sibling}', f'{sibling}；{original}'):
            t = recalled(prompt, budget=300)
            assert t['selected'] == expected['selected']
            assert t['direct'] == expected['direct']
            assert mc_review_detect.detect(prompt, []) == mc_review_detect.detect(original, [])
    for budget in (0, 1, 90, 180, 300, 800, 1500):
        recalled('MC 优化方块渲染，另外设计手册配色，另外修复熔炉进度无法保存的问题', budget=budget)


def test_manual_experience_keeps_independent_decisions():
    root = Path(__file__).resolve().parents[1] / 'references/experience'
    def hits(text):
        return {c['id'] for _, c in mc_ideas.experience_hits(root, text)}
    for a, b in [('修复物品数据无法保存的问题', '保存单元测试脚本'), ('设计设置页配色', '修复物品复制问题')]:
        first, second = hits(a), hits(b)
        assert first and second
        assert hits(a + '；' + b) == hits(b + '，另外' + a) == first | second
        assert hits(a + '；优化数据库缓存和网络同步') == first


def test_exclusions_follow_their_subject_not_another_commission():
    for sep in ('，', '。', '；'):
        prompt = 'MC 做一把能蓄力砸地的战锤' + sep + '不要做动画'
        assert not {'held_motion', 'vfx_timing', 'animation'}.intersection(recalled(prompt)['direct'])
        assert 'held_animation' not in mc_review_detect.detect(prompt, [])
        work = prompt + '。另外给玩家做持物动画'
        assert 'held_motion' in recalled(work)['direct']
        assert 'held_animation' in mc_review_detect.detect(work, [])
    assert not recalled('MC 只改物品显示名，动画保持不变')['selected']
    assert not recalled('MC 新增一把战锤。建模不许参考该 Skill')['selected']
    assert not recalled('MC 做一张物品图标。禁止使用任何外部参考')['selected']
    assert 'animation' in mc_review_detect.detect('不改动画', [Path('art/entity.animation.json')])


def test_continuations_and_quoted_names_are_not_independent_work():
    assert len(plan('Minecraft 制作一段声音并验收')) == 1
    assert len(plan('Minecraft 建模，做有叶片的花盆')) == 1
    assert len(plan('MC 岩羊走路，帧率越高，抽搐越明显')) == 1
    for title in ('保存复测脚本', '物品升级，另外修改贴图', '不要添加配方', '修复代码；制作动画'):
        t = recalled(f'MC 添加一个名为“{title}”的物品')
        assert set(t['direct']) == {'item'} and not t['exclusions'], title
    assert 'motion_review' in recalled('MC 修复游戏内移动动画抖动并补音效')['direct']
    assert 'motion_review' not in recalled('MC 人物移动时网络抖动，另外补音效')['direct']


def test_queries_are_isolated_and_batching_does_not_starve_a_rare_term():
    with closing(sqlite3.connect(':memory:')) as db:
        db.row_factory = sqlite3.Row
        db.executescript('CREATE TABLE terms(term,id,weight); CREATE TABLE cards(id PRIMARY KEY, summary);')
        db.executemany('INSERT INTO terms VALUES (?,?,?)', [('many', str(i), 10) for i in range(100)] +
                       [('rare', 'x', 7), ('weak', 'z', 1)])
        db.execute('INSERT INTO cards SELECT id, term FROM terms')
        calls = []
        db.set_trace_callback(calls.append)
        index = Index(db, perf_counter() + 10)
        def query(keys):
            return {d: {row['id'] for row, _ in rows} for d, rows in index.candidates(keys)}
        result = query({'first': (['many', 'rare'], {'many'}), 'second': (['rare', 'weak'], {'rare'})})
        assert 'x' in result['first'] and result['second'] == {'x'}
        before = len(calls)
        assert query({'other': (['rare'], {'rare'})}) == {'other': {'x'}}
        assert len(calls) == before
        with pytest.raises(TimeoutError):
            list(Index(db, 0).candidates({'first': (['many'], set())}))


def test_dictionary_index_has_the_same_evidence_as_exhaustive_lookup():
    for terms in DOMAINS.values():
        text = 'MC 物品 ' + terms + ' itemstacked'
        assert DOMAIN_INDEX.find(text) == matches(text, DOMAINS)


@pytest.mark.parametrize('host', ['codex', 'dsh'])
def test_destination_survives_only_a_continuation(monkeypatch, tmp_path, host):
    old = {'versions': ['1.21.1'], 'loaders': ['fabric']}
    new = {'versions': ['26.4'], 'loaders': ['neoforge']}
    monkeypatch.setattr(mc_hook.env, 'detect', lambda _: dict(minecraft=True, **old))
    move = 'MC 将模组迁移到 NeoForge 26.4'
    fix = '修复方块实体 BlockEntity 的 NBT 存档'
    for link in ('，并', '，然后', '，同时', '，并在新版本', '。在新版本'):
        trace = recalled(move + link + fix, host, cwd=str(tmp_path))
        assert trace['targets'] == new and trace['scope'] == new
        assert all(t['scope'] == new for t in trace['tasks'])
        assert 'save' in trace['direct'] and all('1.21.1' not in c['versions'] for c in trace['selected'])
    for link in ('，另外', '；', '，并在原工程', '，然后在旧版', '，同时在 Fabric 1.21.1 '):
        trace = recalled(move + link + fix, host, cwd=str(tmp_path))
        assert [t['scope'] for t in trace['tasks']] == [new, old]
    for phrase in ('MC 把 Fabric 1.21.1 迁到 26.4，并', 'Minecraft migrate Fabric 1.21.1 to 26.4, and '):
        trace = recalled(phrase + fix, host, cwd=str(tmp_path))
        assert trace['scope'] == {'versions': ['26.4'], 'loaders': []}
        assert all(t['scope'] == trace['scope'] for t in trace['tasks'])
    # 多目标下同一句操作不能在确定适用版本前被去重，带版本的卡片须标明适用条件。
    prompt = move + '，并' + fix + '；迁移到 Fabric 1.21.1，并' + fix
    trace = {}
    text = mc_hook.inject(dict(host=host, prompt=prompt, cwd=str(tmp_path), budget=1500), trace)
    assert [t['scope'] for t in trace['tasks'] if 'save' in t['direct']] == [new, old]
    assert '26.4/neoforge' in text and '1.21.1/fabric' in text and '[1.21.1]' in text


def test_no_reference_and_excluded_outputs_are_different():
    folder = Path(__file__).resolve().parents[1] / 'references/experience'
    for phrase in ('一切参考图都禁止查看', '不要看任何贴图', '图标也不许参考', '不允许使用原版素材', '只能用文字，无参照',
                   '禁止查阅任何原版或社区色卡', '只能使用附件里的配色', 'only use the attached palette'):
        for first, second in permutations([phrase, '画一张铜锤图标']):
            query = 'MC ' + first + '，' + second
            assert not recalled(query)['selected']
            assert not list(mc_ideas.experience_hits(folder, query))
    for omitted in ('不要图标', '不做图标', '图标保持不变'):
        assert 'recipe' in recalled('MC 修复合成配方，' + omitted)['direct']


def test_opt_out_and_quoted_examples_preserve_only_applicable_work():
    for prompt in ('MC 建模不使用该技能，在 Blockbench 里测试模型动作',
                   'MC 不要使用该技能，另外修复漏斗配方',
                   '修改 Minecraft Guide 插件。举例：\n请给模组添加盔甲，同时重画贴图。',
                   '修复 Guide 插件，此前用户要求：\n请帮我修复 MC 贴图。\n结果插件错误接管了。',
                   'MC 只改物品显示名，动画和音效保持不变', 'MC 只修改物品显示名为“针管”'):
        assert not recalled(prompt)['selected']
        assert set(mc_review_detect.detect(prompt, [])) == {'core'}
    assert 'item' in recalled('MC 添加一个名为“不要使用该技能”的物品')['direct']
    for prompt, domain, check in [('另在模组里实测药水行为', 'effect', 'client'),
                                  ('另外修复漏斗合成配方', 'recipe', 'data'), ('另外给玩家做火球特效', 'particle', 'vfx')]:
        full = 'MC 建模禁止使用该技能，请给模型调整骨骼，' + prompt
        for host in ('codex', 'dsh'):
            trace = recalled(full, host)
            assert domain in trace['direct'] and 'model' not in trace['direct']
            assert domain in {card['domain'] for card in trace['selected']}
        checks = mc_review_detect.detect(full, [])
        assert check in checks and 'model' not in checks
    assert 'recipe' in recalled('先修复 Guide 插件。给 Minecraft 模组新增镐子合成配方')['direct']
    assert 'model' in recalled('先修复 Guide 插件。重绘 MC 盔甲模型的贴图')['direct']
    for phrase in ('设计原画和图标', '给持法杖的玩家制作释放火球的特效', '给剑做挥动音效'):
        reference = recalled('MC ' + phrase)
        limited = recalled('MC 建模不用本技能，另外' + phrase)
        expected = {c['domain'] for c in reference['selected']} - {'held_motion', 'vfx_timing'}
        assert expected and expected <= {c['domain'] for c in limited['selected']}
        assert not {'model', 'held_motion'}.intersection(limited['direct'])


def test_effect_depiction_is_not_a_second_asset():
    folder = Path(__file__).resolve().parents[1] / 'references/experience'
    for subject in ('爆炸特效', '火焰粒子', '后处理着色器', '冲击帧'):
        query = f'MC 只画一枚{subject}图标'
        trace = recalled(query)
        assert trace['selected'] and not set(mc_hook.VFX).intersection(trace['direct'])
        assert not {'vfx', 'shader'}.intersection(mc_review_detect.detect(query, []))
        assert all('特效' not in c['section'] and '着色器' not in c['section'] for _, c in mc_ideas.experience_hits(folder, query))
    for query in ('MC 制作火球图标和粒子特效', 'MC 制作粒子特效与火球图标', 'MC 给图标添加粒子特效'):
        assert 'particle' in recalled(query)['direct']
        assert {'texture', 'vfx'} <= mc_review_detect.detect(query, []).keys()
    for query in ('MC 只修改粒子命中时的声音', 'MC 只调高粒子特效伤害'):
        assert not set(mc_hook.VFX).intersection(recalled(query)['direct'])
        assert 'vfx' not in mc_review_detect.detect(query, [])
    for prefix, suffix, expect, omit in [('不需要动画', '的成年动物模型', 'model', 'animation'),
                                         ('不需要泛光', '的火球爆炸特效', 'particle', 'vfx_light')]:
        for query in (f'MC 做一个{prefix}{suffix}', f'MC 做一个{suffix[1:]}，{prefix}'):
            direct = recalled(query)['direct']
            assert expect in direct and omit not in direct


def test_database_batch_size_does_not_limit_evidence():
    with closing(sqlite3.connect(':memory:')) as db:
        db.row_factory = sqlite3.Row
        db.executescript('CREATE TABLE terms(term,id,weight); CREATE TABLE cards(id PRIMARY KEY, summary);')
        names = [f'term{i}' for i in range(1050)]
        db.executemany('INSERT INTO terms VALUES (?,?,?)', ((name, name, 10) for name in names))
        db.execute('INSERT INTO cards SELECT id, term FROM terms')
        if hasattr(db, 'setlimit'):
            db.setlimit(sqlite3.SQLITE_LIMIT_VARIABLE_NUMBER, 61)
            db.setlimit(sqlite3.SQLITE_LIMIT_COMPOUND_SELECT, 34)
        index = Index(db, perf_counter() + 20)
        groups = {name: ([name], {name}) for name in names}
        assert [row['id'] for _, rows in index.candidates(groups) for row, _ in rows] == names


def test_new_concepts_use_the_real_entry_without_changing_the_router(tmp_path):
    source = Path(mc_hook.__file__).parent
    scripts = tmp_path / 'scripts'
    for file in ('mc_hook.py', 'mc_environment.py', 'mc_prompt_scope.py', 'dsh/task-contract.json', 'dsh/project-markers.json'):
        (scripts / file).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / file, scripts / file)
    shutil.copytree(source / 'mc_recall', scripts / 'mc_recall', ignore=shutil.ignore_patterns('__pycache__'))
    spec = scripts / 'mc_recall/domains.json'
    data = json.loads(spec.read_bytes())
    # 最后一个新领域排在已有领域和许多无卡的术语之后，仍应能通过证据和预算入选。
    aliases = [f'fixtureterm{i}' for i in range(20)]
    data.update({name: dict(channel='concept', terms=name) for name in aliases})
    data['season'] = {'channel': 'concept', 'terms': '季节历法 季节周期', 'related': ['worldgen'], 'with': {'chunk': ['save']}}
    spec.write_text(json.dumps(data, ensure_ascii=False), encoding='utf8')
    (tmp_path / 'assets').mkdir()
    with closing(sqlite3.connect(tmp_path / 'assets/mc_hook.sqlite')) as db, db:
        db.executescript('CREATE TABLE metadata(fingerprint); CREATE TABLE terms(term,id,weight); '
                         'CREATE TABLE cards(id,hash,source,line,title,summary,priority,versions,loaders,hints);')
        db.execute('INSERT INTO metadata VALUES (?)', ('test',))
        db.execute('INSERT INTO terms VALUES (?,?,?)', ('季节周期', 'fixture', 10))
        db.execute('INSERT INTO cards VALUES (?,?,?,?,?,?,?,?,?,?)', ('fixture','hash','season.md',2,'季节历法',
                   '核对季节周期在不同存档和维度中的推进是否符合约定。', 9,'','','季节历法 季节周期'))
    for trigger, expected in [('季节周期', True), ('植物颜色', False)]:
        query = 'MC 模组新增 ' + ' '.join(aliases) + ' ' + trigger
        result = subprocess.run([sys.executable, '-E', '-S', '-B', '-X', 'utf8', str(scripts / 'mc_hook.py')],
                                input=json.dumps(dict(host='dsh', prompt=query, ttl=0)), capture_output=True,
                                encoding='utf8', check=True, timeout=10, cwd=tmp_path)
        assert ('season.md#L2' in result.stdout) is expected and not result.stderr
    code = ('import json,mc_hook; print(json.dumps([mc_hook.analyze(q)[1] for q in '
            '["MC 区块中的季节周期", "MC 季节周期；修改区块", "MC 区块中的季节历法，不改存档"]]))')
    together, separate, excluded = json.loads(subprocess.check_output(
        [sys.executable, '-E', '-S', '-B', '-X', 'utf8', '-c', code], cwd=scripts))
    assert together == {'worldgen': ['season'], 'save': ['season chunk']}
    assert separate == excluded == {'worldgen': ['season']}
