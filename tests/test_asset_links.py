"""资产关系是目录的单次投影：允许环和并存提供者，不允许跨项目串用。"""
from random import Random
from types import SimpleNamespace

from scripts.mc_assets.catalog import AssetLinks, graph, providers, refresh_links
from scripts.mc_assets.work import dependency_versions


def test_graph_paths_are_equivalent_to_edge_closure():
    rng = Random(182)
    for size in (1, 6, 38):
        keys = [f'id-{n}' for n in range(size)]
        assets = {key: {'id': key, 'dependencies': rng.sample(keys, rng.randrange(min(4, size) + 1))} for key in keys}
        links = AssetLinks(assets)
        s = SimpleNamespace(assets=assets)
        for reverse in (False, True):
            for roots in ([], keys[:1], keys[::4], keys[1::2], keys):
                closure = set(roots)
                while True:
                    before = len(closure)
                    for key, asset in assets.items():
                        for dep in asset['dependencies']:
                            source, target = (dep, key) if reverse else (key, dep)
                            if source in closure:
                                closure.add(target)
                    if len(closure) == before:
                        break
                assert links.reachable(roots, reverse=reverse) == closure
                if len(roots) == 1:
                    assert graph(s, roots[0], reverse=reverse) == closure - set(roots)
        assert AssetLinks({k: dict(dependencies=[]) for k in keys}).reachable(keys[:1], reverse=True) == {keys[0]}


def test_multi_checkout_records_shared_dependencies_only_once():
    assets = {
        'a': dict(dependencies=['b', 'old', 'inferred'], explicit=['old'], references=['fixture:b', 'fixture:inferred'], version=1),
        'b': dict(dependencies=['inferred'], explicit=[], version=2),
        'inferred': dict(dependencies=['shared'], version=3),
        'old': dict(dependencies=[], version=4),
        'new': dict(dependencies=['shared'], version=5),
        'shared': dict(dependencies=[], version=6),
    }
    for name, asset in assets.items():
        asset.update(resourceId='fixture:' + name, files=[])
    targets = dict(a={'explicit': ['new']}, b={'explicit': []})
    assert dependency_versions(assets, targets) == {'inferred': 3, 'new': 5, 'shared': 6}
    assets['shared']['version'] += 1
    assert dependency_versions(assets, targets)['shared'] == 7


def test_joint_targets_do_not_restore_superseded_edges_through_a_cycle():
    assets = {name: dict(dependencies=deps, explicit=deps, references=[], version=i,
                         resourceId='demo:' + name, files=[])
              for i, (name, deps) in enumerate([('a', ['b']), ('b', ['a', 'old']), ('old', []), ('new', ['a'])], 1)}
    assert dependency_versions(assets, {'a': {'explicit': ['b']}, 'b': {'explicit': ['new']}}) == {'new': 4}


def test_full_resource_identity_is_distinct_from_consumer_path_hints():
    def asset(rid, refs=()):
        return dict(resourceId=rid, files=[], references=refs, explicit=[], dependencies=[])
    assets = dict(one=asset('one:textures/red.png'), two=asset('two:textures/red.png'),
                  override=asset('one:textures/red.png'), consumer=asset('', ['one:textures/red.png']))
    s = SimpleNamespace(assets=assets)
    refresh_links(s)
    assert assets['consumer']['dependencies'] == ['one', 'override']
    assert 'textures/red.png' not in providers(assets)
    assert providers(assets, paths=True)['textures/red.png'] == {'one', 'two', 'override'}
    assert 'red.png' not in providers(assets, paths=True)
    assets['consumer']['references'] = ['two:textures/red.png']
    refresh_links(s)
    assert AssetLinks(assets).reachable(['one'], reverse=True) == {'one'}
    assert graph(s, 'two', reverse=True) == {'consumer'}
