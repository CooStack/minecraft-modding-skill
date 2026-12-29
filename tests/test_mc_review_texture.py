"""通过验收入口核对盲审凭据；只用隔离夹具，不评判图像质量。"""
import json

import pytest

from scripts import mc_review as review


@pytest.fixture
def ledger(tmp_path):
    root, state = tmp_path / 'project', tmp_path / 'state'
    root.mkdir()

    def run(action, *args):
        return review.main([action, '--state', str(state), *args])[0]

    def draw(asset, revision='v1', **kw):
        path = root / asset
        path.write_bytes(b'\x89PNG\r\n\x1a\n' + (asset + revision).encode())
        passed = dict(verdict='PASS', reason='fixture')
        return dict(asset=asset, sha256=review.digest(path), view=str(path), blind='fixture surface',
                    reference='fixture palette', identity=passed, material=passed, style=passed, **kw)

    def sign(name, *items, status='PASS', inputs=(), evidence=(), **fields):
        report = run('status')
        receipt = state / (name + '.json')
        receipt.write_text(json.dumps(dict(method='subagent', reviewer=name, items=items)), encoding='utf8')
        row = dict(id='risk.texture', status=status, note='fixture', expected='visible', observed='fixture',
                   textureReview=receipt.name, authors=['artist'], inputs=[*report['risks']['risk.texture'], *inputs],
                   evidence=[receipt.name, *(item['view'] for item in items if 'view' in item), *evidence], **fields)
        source = state / 'input.json'
        source.write_text(json.dumps(dict(revision=report['revision'], results=[row])), encoding='utf8')
        return run('record', '--input', str(source))['checks']['risk.texture']

    run('init', '--root', str(root), '--prompt', '以本系列为参照')
    return run, draw, sign, root, state


def test_add_only_local_textures_then_change_global_style(ledger):
    run, draw, sign, _, _ = ledger
    a, b = draw('lichen.png'), draw('chisel.png')
    old = sign('one', a, b)
    c, d = draw('bark.png'), draw('cut.png')
    scope = ('--texture-scope', 'bark.png', '--texture-scope', 'cut.png')
    report = run('sync', '--prompt', '补去皮雪松', *scope)
    assert report['checks']['risk.texture']['status'] == 'STALE' and '补去皮雪松' in report['prompt']
    reused = dict(a, reuse='one'), dict(b, reuse='one')
    current = sign('two', *reused, c, d)
    assert current['status'] == 'PASS' and current['directTexture']
    assert old['textureSigned'].items() <= current['textureSigned'].items()
    assert list(current['textureSigned'].values()).count('two') == 2
    with pytest.raises(ValueError, match='全局'):
        run('sync', '--prompt', '全部纹理改成另一种画风', *scope)
    assert run('sync', '--prompt', '全部纹理改成另一种画风')['checks']['risk.texture']['status'] == 'STALE'
    with pytest.raises(ValueError, match='复用'):
        sign('three', *reused, c, d)
    assert sign('three', a, b, c, d)['status'] == 'PASS'


def test_local_change_is_not_an_exemption_for_the_named_asset(ledger):
    run, draw, sign, _, _ = ledger
    a, b = draw('pointer.png'), draw('gauge.png')
    sign('first', a, b)
    for invalid in ('unknown.png', '../gauge.png', ''):
        with pytest.raises(ValueError, match='texture-scope'):
            run('sync', '--prompt', '校准表盘对比度', '--texture-scope', invalid)
    run('sync', '--prompt', '校准表盘对比度', '--texture-scope', 'gauge.png')
    with pytest.raises(ValueError, match='复用'):
        sign('second', a, dict(b, reuse='first'))
    assert sign('second', dict(a, reuse='first'), b)['status'] == 'PASS'
    run('sync', '--invalidate-check', 'risk.texture')
    with pytest.raises(ValueError, match='复用'):
        sign('third', dict(a, reuse='first'), b)


@pytest.mark.parametrize('change', ['reference', 'layer', 'native', 'upstream', 'view'])
def test_changed_item_inputs_require_only_that_item_to_be_reviewed(ledger, monkeypatch, change):
    run, draw, sign, root, state = ledger
    upstream, ref, view = root / 'uv.dat', state / 'swatch.png', state / 'anonymous.png'
    for path in (upstream, ref, view):
        path.write_bytes(b'\x89PNG\r\n\x1a\nfixture')
    native = {'dial.png': 'canvas-1'}
    original = review.review_scope
    monkeypatch.setattr(review, 'review_scope', lambda *a, **kw: dict(original(*a, **kw), nativeInputs=native,
                        artInputs={'dial.png': ['uv.dat']}, pendingAssets={'dial.png': 'dial'}))
    a = draw('dial.png', references=[ref.name], inputs=['overlay.png'])
    a['view'] = view.name
    b, layer = draw('wheel.png'), draw('overlay.png')
    sign('first', a, b, layer, evidence=[ref.name])
    if change == 'layer':
        layer = draw('overlay.png', 'v2')
    elif change == 'native':
        native['dial.png'] = 'canvas-2'
    else:
        p = {'reference': ref, 'upstream': upstream, 'view': view}[change]
        p.write_bytes(p.read_bytes() + b'edit')
    report = run('gate')
    assert report['checks']['risk.texture']['status'] == 'STALE'
    with pytest.raises(ValueError, match='复用'):
        sign('second', dict(a, reuse='first'), b, layer, evidence=[ref.name])
    assert sign('second', a, dict(b, reuse='first'), layer, evidence=[ref.name])['status'] == 'PASS'
    assert run('status')['pendingAssets'] == {'dial.png': 'dial'}


def test_missing_image_is_never_signed_or_treated_as_rejection(ledger):
    run, draw, sign, _, _ = ledger
    a, b = draw('a.png'), draw('b.png')
    unloaded = dict(b, loaded=False)
    with pytest.raises(ValueError, match='加载'):
        sign('one', a, unloaded)
    with pytest.raises(ValueError, match='BLOCKED'):
        sign('one', a, unloaded, status='FAIL')
    blocked = sign('one', a, unloaded, status='BLOCKED')
    assert blocked['textureBlock'] == 'image' and len(blocked['textureSigned']) == 1
    assert not run('gate')['complete']
    with pytest.raises(ValueError, match='加载'):
        sign('two', dict(a, reuse='one'), unloaded)
    with pytest.raises(ValueError, match='加载'):
        sign('two', dict(a, reuse='one'), b)
    repaired = sign('two', dict(a, reuse='one'), dict(b, loaded=True))
    assert repaired['status'] == 'PASS' and repaired['reusedAfterBlock'] == ['one']


def test_repair_of_declared_shared_composition_does_not_require_repainting(ledger):
    _, draw, sign, root, _ = ledger
    art = draw('badge.png')
    uv = root / 'uv.json'
    uv.write_text('{"u": 10}')
    sign('one', dict(art, identity=dict(verdict='FAIL', reason='cut off')), status='FAIL', inputs=[uv.name])
    uv.write_text('{"u": 0}')
    with pytest.raises(ValueError, match='原退回条件'):
        sign('missing', art)
    assert sign('two', art, inputs=[uv.name])['status'] == 'PASS'


def test_dependency_wait_cannot_erase_unresolved_rejection(ledger):
    run, draw, sign, _, state = ledger
    a, b = draw('a.png'), draw('b.png')
    bad = dict(b, style=dict(verdict='FAIL', reason='wrong edges'))
    sign('one', a, bad, status='FAIL')
    blocked = sign('two', dict(a, reuse='one'), status='BLOCKED', textureBlock='dependency')
    assert blocked['textureBlock'] == 'dependency'
    with pytest.raises(ValueError, match='退回'):
        sign('three', dict(a, reuse='one'), b)
    with pytest.raises(ValueError, match='BLOCKED'):
        sign('three', a, b, textureBlock='dependency')
    assert sign('three', dict(a, reuse='one'), draw('b.png', 'fixed'))['status'] == 'PASS'
    history = json.loads((state / 'review.json').read_text(encoding='utf8'))['history']
    assert [r['status'] for r in history] == ['FAIL', 'BLOCKED', 'PASS']


def test_undeclared_reference_attachment_is_common_to_batch(ledger):
    _, draw, sign, _, state = ledger
    a, b = draw('a.png'), draw('b.png')
    ref = state / 'compare.png'
    ref.write_bytes(b'\x89PNG\r\n\x1a\nfixture')
    sign('one', a, b, evidence=[ref.name])
    ref.write_bytes(ref.read_bytes() + b'new')
    with pytest.raises(ValueError, match='复用'):
        sign('two', dict(a, reuse='one'), b, evidence=[ref.name])
    with pytest.raises(ValueError, match='复用'):
        sign('two', dict(a, reuse='one'), b)


def test_failed_repair_and_missing_image_progress_independently(ledger):
    run, draw, sign, _, _ = ledger
    a, b = draw('one.png'), draw('two.png')
    bad = dict(a, material=dict(verdict='FAIL', reason='fixture'))
    first = sign('first', bad, dict(b, loaded=False), status='FAIL')
    assert first['status'] == 'FAIL' and first['unloadedTextures'] == ['two.png']
    fixed = draw('one.png', 'edited')
    second = sign('second', fixed, dict(b, loaded=False), status='BLOCKED')
    assert list(second['textureSigned'].values()) == ['second']
    assert not run('gate')['complete']
    assert sign('third', dict(fixed, reuse='second'), dict(b, loaded=True))['status'] == 'PASS'


def test_retry_cannot_drop_failed_composition(ledger):
    _, draw, sign, _, _ = ledger
    a, layer = draw('face.png', inputs=['mask.png']), draw('mask.png')
    sign('one', dict(a, identity=dict(verdict='FAIL', reason='overlap')), layer, status='FAIL')
    changed = draw('mask.png', 'edited')
    narrowed = {k: v for k, v in a.items() if k != 'inputs'}
    with pytest.raises(ValueError, match='原退回条件'):
        sign('two', narrowed, changed)
    assert sign('two', a, changed)['status'] == 'PASS'


def test_wait_without_reviewer_keeps_previous_unaffected_work(ledger):
    run, draw, sign, _, state = ledger
    a = draw('old.png')
    sign('one', a)
    b = draw('new.png')
    report = run('sync', '--prompt', '追加表盘', '--texture-scope', 'new.png')
    wait = dict(id='risk.texture', status='BLOCKED', textureBlock='dependency', note='waiting for display')
    source = state / 'wait.json'
    source.write_text(json.dumps(dict(revision=report['revision'], results=[wait])), encoding='utf8')
    assert run('record', '--input', str(source))['checks']['risk.texture']['status'] == 'BLOCKED'
    assert sign('two', dict(a, reuse='one'), b)['status'] == 'PASS'
