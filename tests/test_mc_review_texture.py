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
                   textureReview=receipt.name, inputs=[*report['risks'].get('risk.texture', []), *inputs],
                   evidence=[receipt.name, *(item['view'] for item in items if 'view' in item), *evidence], **fields)
        if row.setdefault('authors', ['artist']) is None:
            del row['authors']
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
    history = review.ledger.read(state)['history']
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


def test_batch_zoom_then_single_item_repair_preserves_unrelated_approvals(ledger):
    _, draw, sign, _, state = ledger
    for name in ('sheet.png', 'large.png', 'detail.png', 'revised.png', 'reference.png'):
        (state / name).write_bytes(b'\x89PNG\r\n\x1a\n' + name.encode())
    a, b, c = [draw(name, detailViews=['large.png']) for name in ('leaf.png', 'bud.png', 'fruit.png')]
    for item in (a, b, c):
        item['view'] = 'sheet.png'
    c['references'] = ['reference.png']
    bad = dict(verdict='FAIL', reason='missing opening')
    first = sign('one', a, b, dict(c, identity=bad), status='FAIL', evidence=['large.png', 'reference.png'])
    assert len(first['textureSigned']) == 2
    keep = dict(a, reuse='one'), dict(b, reuse='one')
    c2 = draw('fruit.png', 'v2', detailViews=['detail.png'], references=['reference.png'])
    second = sign('two', *keep, dict(c2, identity=bad), status='FAIL',
                  evidence=['large.png', 'reference.png', 'detail.png'])
    assert second['textureSigned'] == first['textureSigned']
    c3 = draw('fruit.png', 'v3', detailViews=['revised.png'])
    with pytest.raises(ValueError, match='原退回条件'):
        sign('three', *keep, c3, evidence=['large.png', 'revised.png'])
    final = sign('three', *keep, dict(c3, references=['reference.png']),
                 evidence=['large.png', 'reference.png', 'revised.png'])
    assert first['textureSigned'].items() <= final['textureSigned'].items()
    assert set(final['textureSigned'].values()) == {'one', 'three'}


def test_detail_views_require_media_and_bind_every_declared_owner(ledger):
    run, draw, sign, _, state = ledger
    zoom = state / 'large.png'
    a, b = [draw(name, detailViews=[zoom.name]) for name in ('dial.png', 'pointer.png')]
    other = draw('switch.png')
    with pytest.raises(ValueError, match='detailViews'):
        sign('one', dict(a, detailViews=zoom.name), b, other)
    with pytest.raises(ValueError, match='辅助画面'):
        sign('one', a, b, other)
    zoom.write_bytes(b'not media')
    with pytest.raises(ValueError, match='辅助画面'):
        sign('one', a, b, other, evidence=[zoom.name])
    zoom.write_bytes(b'\x89PNG\r\n\x1a\nzoom')
    sign('one', a, b, other, evidence=[zoom.name])
    zoom.write_bytes(zoom.read_bytes() + b'changed')
    assert run('gate')['checks']['risk.texture']['status'] == 'STALE'
    for x, y in ((dict(a, reuse='one'), b), (a, dict(b, reuse='one'))):
        with pytest.raises(ValueError, match='复用'):
            sign('two', x, y, other, evidence=[zoom.name])
    assert sign('two', a, b, dict(other, reuse='one'), evidence=[zoom.name])['status'] == 'PASS'


def test_icon_review_preserves_first_read_and_resolves_disputed_feature(ledger):
    _, draw, sign, _, _ = ledger
    item = draw('device.png', kind='icon', scores=dict(form=3, beauty=5, material=4, style=5))
    item['blind'] = '像钟表；有带刻度的圆盘和一根偏向红区的指针。'
    check = '钟表或压力表：原尺寸可见分段危险区，指针落在红区，符合读出超压状态的要求。'
    for empty in (None, '', ' '):
        with pytest.raises(ValueError, match='recheck'):
            sign('one', dict(item, recheck=empty))
    with pytest.raises(ValueError, match='recheck'):
        sign('one', item)
    reviewed = dict(item, recheck=check)
    sign('one', reviewed)
    more = draw('another.png')
    with pytest.raises(ValueError, match='复用'):
        sign('two', dict(reviewed, reuse='one', blind='压力表'), more)
    assert sign('two', dict(reviewed, reuse='one'), more)['status'] == 'PASS'


def test_icon_score_cannot_hide_a_missing_feature_or_override_a_rejection(ledger):
    _, draw, sign, _, _ = ledger
    item = draw('symbol.png', kind='icon')
    scores = dict(form=5, beauty=5, material=5, style=5)
    with pytest.raises(ValueError, match='scores'):
        sign('one', item)
    for bad in (None, {}, dict(scores, form=True), dict(scores, style=4.5), dict(scores, material=6)):
        with pytest.raises(ValueError, match='scores'):
            sign('one', dict(item, scores=bad))
    for field in scores:
        with pytest.raises(ValueError, match='未通过项'):
            sign('one', dict(item, scores={**scores, field: 2}, recheck='other scores high'))
    failed = dict(verdict='FAIL', reason='明确要求无提示区分，首读却将两个状态颠倒')
    with pytest.raises(ValueError, match='identity'):
        sign('one', dict(item, scores=scores, identity=failed))
    sign('one', dict(item, scores=dict(scores, form=1), identity=failed), status='FAIL')
    with pytest.raises(ValueError, match='退回'):
        sign('two', dict(item, scores=scores))
    assert sign('two', draw('symbol.png', 'fixed', kind='icon', scores=scores))['status'] == 'PASS'


def test_scanned_item_directory_does_not_decide_blind_review_kind(ledger):
    from scripts import asset_manager
    run, draw, sign, root, state = ledger
    folder = 'src/main/resources/assets/demo/textures/item/'
    (root / folder).mkdir(parents=True)
    uv = draw(folder + 'housing.png', kind='texture')
    overlay = draw(folder + 'glow.png', kind='texture')
    icon = draw(folder + 'dial.png', kind='icon')
    actor = dict(session='s', agent='lead', task='task.s')
    plan = asset_manager.execute(root, 'scan', {}, actor=actor, state=state)['plan']
    result = asset_manager.execute(root, 'repair', dict(plan=plan), actor=actor, state=state)
    assert len(result['registered']) == 3
    assert run('status')['iconTargets'] == []
    with pytest.raises(ValueError, match='scores'):
        sign('one', uv, overlay, icon)
    scored = dict(icon, scores=dict(form=4, beauty=4, material=4, style=4))
    assert sign('one', uv, overlay, scored)['status'] == 'PASS'


def test_registered_icon_cannot_skip_scores_and_custom_texture_scale_stays_local(ledger):
    from scripts import asset_manager
    run, draw, sign, root, state = ledger
    item = draw('flat.png')
    actor = dict(session='s', agent='lead', task='task.s')
    asset_manager.execute(root, 'create', dict(type='icon', name='lamp', register=True, exports=['flat.png']),
                          actor=actor, state=state)
    assert run('status')['iconTargets'] == ['flat.png']
    with pytest.raises(ValueError, match='图标'):
        sign('one', item)
    with pytest.raises(ValueError, match='图标'):
        sign('one', dict(item, kind='texture'))
    tile = draw('wall.png', kind='texture', scores={'tiling': 9})
    icon = dict(item, kind='icon', scores=dict(form=4, beauty=4, material=4, style=4))
    assert sign('one', icon, tile)['status'] == 'PASS'


@pytest.mark.parametrize('authors', [None, ['one'], ['artist']])
def test_failed_part_cannot_be_lost_with_missing_credentials_or_switch_of_state(ledger, authors):
    _, draw, sign, _, _ = ledger
    base = draw('atlas.png')
    other = draw('tile.png')
    bad = dict(base, part='active', identity=dict(verdict='FAIL', reason='state indistinguishable'))
    result = sign('one', bad, dict(base, part='idle'), other, status='FAIL', authors=authors)
    assert len(result.get('textureSigned', {})) == int(authors == ['artist'])
    with pytest.raises(ValueError, match='未修正'):
        sign('two', dict(base, part='active'), other)
    edited = draw('atlas.png', 'v2')
    with pytest.raises(ValueError, match='原退回条件'):
        sign('two', dict(edited, part='idle'), other)
    assert sign('two', dict(edited, part='active'), dict(edited, part='idle'), other)['status'] == 'PASS'


def test_generated_texture_only_listed_as_input_still_needs_a_real_repair(ledger):
    run, draw, sign, _, _ = ledger
    source = draw('pattern.dat')
    run('sync', '--check', 'risk.texture')
    bad = dict(source, material=dict(verdict='FAIL', reason='flat'))
    sign('one', bad, status='FAIL', inputs=['pattern.dat'])
    with pytest.raises(ValueError, match='未修正'):
        sign('two', source, inputs=['pattern.dat'])
    assert sign('two', draw('pattern.dat', 'v2'), inputs=['pattern.dat'])['status'] == 'PASS'


@pytest.mark.parametrize('missing', [False, True])
def test_blocked_state_cannot_be_replaced_by_a_loaded_sibling(ledger, missing):
    _, draw, sign, _, _ = ledger
    atlas = draw('widget.png')
    idle, lit = dict(atlas, part='idle'), dict(atlas, part='lit')
    pending = dict(lit, loaded=False) if missing else dict(lit, style=dict(verdict='BLOCKED', reason='no reference'))
    sign('one', idle, pending, status='BLOCKED')
    with pytest.raises(ValueError, match='原.*条件'):
        sign('two', dict(idle, loaded=True))
    assert sign('two', idle, dict(lit, loaded=True))['status'] == 'PASS'


def test_independent_generated_assets_do_not_count_as_repairs_to_each_other(ledger):
    run, draw, sign, _, _ = ledger
    names = ['one.dat', 'two.dat']
    a, b = map(draw, names)
    run('sync', '--check', 'risk.texture')
    sign('one', dict(a, identity=dict(verdict='FAIL', reason='missing opening')), b, status='FAIL', inputs=names)
    b = draw(names[1], 'v2')
    with pytest.raises(ValueError, match='未修正'):
        sign('two', a, b, inputs=names)
    assert sign('two', draw(names[0], 'v2'), b, inputs=names)['status'] == 'PASS'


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


def old_texture_ledger(folder):
    """模拟仅在原回执中保存完整状态清单的旧账。"""
    data = review.ledger.read(folder)
    for row in data['history']:
        row.pop('textureParts', None)
        for failed in row.get('textureRejected', []):
            failed.pop('referenceHashes', None)
    (folder / 'review.sqlite').rename(folder / 'original.sqlite')
    (folder / 'review.json').write_text(json.dumps(dict(data, checksum=review.token(data))), encoding='utf8')


@pytest.mark.parametrize('legacy', [False, True])
@pytest.mark.parametrize('status', ['FAIL', 'BLOCKED', 'PASS'])
def test_recheck_covers_every_declared_sibling_not_just_the_repaired_part(ledger, legacy, status):
    run, draw, sign, _, folder = ledger
    icon = draw('indicator.png')
    idle, active = dict(icon, part='inactive'), dict(icon, part='warning')
    if status == 'FAIL':
        active.update(identity=dict(verdict='FAIL', reason='unreadable'))
    elif status == 'BLOCKED':
        active.update(loaded=False)
    sign('first', idle, active, status=status)
    if legacy:
        old_texture_ledger(folder)
    else:
        # 原回执不能被下一轮覆盖或销毁后借此缩限复验范围。
        (folder / 'first.json').write_text('{}', encoding='utf8')
    updated = draw('indicator.png', 'v2')
    fixed = dict(updated, part='warning', loaded=True)
    with pytest.raises(ValueError, match='inactive|漏项'):
        sign('new', fixed)
    with pytest.raises(ValueError):
        sign('new', fixed, dict(updated, part='other'))
    assert sign('new', fixed, dict(updated, part='inactive'))['status'] == 'PASS'
    assert run('gate')['checks']['risk.texture']['status'] == 'PASS'


def test_missing_named_part_preserves_only_complete_unchanged_siblings(ledger):
    _, draw, sign, _, _ = ledger
    atlas = draw('panel.png')
    idle, active = dict(atlas, part='closed'), dict(atlas, part='open')
    blocked = sign('viewer', idle, dict(active, loaded=False), status='BLOCKED')
    assert list(blocked['textureSigned'].values()) == ['viewer']
    old = dict(idle, reuse='viewer')
    with pytest.raises(ValueError, match='原待验条件|漏项|实际复审'):
        sign('next', old, dict(idle, loaded=True))
    with pytest.raises(ValueError, match='复用'):
        sign('next', dict(old, part='open', loaded=True), idle)
    restored = sign('next', old, dict(active, loaded=True))
    assert restored['reusedAfterBlock'] == ['viewer'] and len(restored['textureSigned']) == 2
    sign('third', idle, dict(active, loaded=False), status='BLOCKED')
    new = draw('panel.png', 'changed')
    with pytest.raises(ValueError, match='复用'):
        sign('last', dict(new, part='closed', reuse='third'), dict(new, part='open', loaded=True))


@pytest.mark.parametrize('anonymous', [False, True])
def test_missing_view_cannot_issue_reusable_signature_for_same_or_unknown_part(ledger, anonymous):
    _, draw, sign, _, _ = ledger
    atlas = draw('side.png')
    named = dict(atlas, part='open')
    pending = dict(atlas if anonymous else named, loaded=False)
    assert not sign('first', named, pending, status='BLOCKED')['textureSigned']


@pytest.mark.parametrize('legacy', [False, True])
def test_fixed_reference_digest_survives_rejection_but_new_detail_views_are_allowed(ledger, legacy):
    _, draw, sign, _, folder = ledger
    ref = folder / 'guide.png'
    ref.write_bytes(b'\x89PNG\r\n\x1a\noriginal')
    detail = folder / 'zoom.png'
    detail.write_bytes(b'\x89PNG\r\n\x1a\nold detail')
    asset = draw('inset.png', references=[ref.name], detailViews=[detail.name])
    sign('a', dict(asset, style=dict(verdict='FAIL', reason='palette mismatch')), status='FAIL',
         evidence=[ref.name, detail.name])
    if legacy:
        old_texture_ledger(folder)
    fixed = draw('inset.png', 'fixed', references=[ref.name], detailViews=[detail.name])
    detail.write_bytes(b'\x89PNG\r\n\x1a\nnew detail')
    ref.write_bytes(b'\x89PNG\r\n\x1a\nchanged')
    with pytest.raises(ValueError, match='原退回条件|参照'):
        sign('b', fixed, evidence=[ref.name, detail.name])
    ref.write_bytes(b'\x89PNG\r\n\x1a\noriginal')
    assert sign('b', fixed, evidence=[ref.name, detail.name])['status'] == 'PASS'


def test_registered_generated_icon_is_checked_by_receipt_not_filename(ledger):
    from scripts import asset_manager
    run, draw, sign, root, folder = ledger
    glyph = draw('glyph.dat')
    actor = dict(session='s', agent='lead', task='task.s')
    asset_manager.execute(root, 'create', dict(type='icon', name='glyph', register=True, source='glyph.dat'),
                          actor=actor, state=folder)
    run('sync', '--check', 'risk.texture')
    with pytest.raises(ValueError, match='图标'):
        sign('one', glyph, inputs=['glyph.dat'])
    with pytest.raises(ValueError, match='scores'):
        sign('one', dict(glyph, kind='icon'), inputs=['glyph.dat'])
    scored = dict(glyph, kind='icon', scores=dict(form=4, beauty=5, material=4, style=5))
    assert sign('one', scored, inputs=['glyph.dat'])['status'] == 'PASS'
    assert run('gate')['iconTargets'] == ['glyph.dat']


def test_icon_registration_changes_only_invalidate_actually_reviewed_sources(ledger, monkeypatch):
    run, draw, sign, _, _ = ledger
    icons = set()
    original = review.review_scope
    monkeypatch.setattr(review, 'review_scope', lambda *a, **k: dict(original(*a, **k), icons=icons))
    glyph = draw('generated.bin')
    draw('shape.dat')
    draw('unrelated.dat')
    inputs = ['generated.bin', 'shape.dat']
    start = run('sync', '--check', 'risk.texture')
    sign('first', glyph, inputs=inputs)
    icons.update(['shape.dat', 'unrelated.dat'])  # 一个仅为依赖，另一个甚至不在 inputs 中。
    unaffected = run('gate')
    assert unaffected['revision'] == start['revision'] and unaffected['iconTargets'] == []
    assert unaffected['checks']['risk.texture']['status'] == 'PASS'
    icons.add(glyph['asset'])
    stale = run('gate')
    assert stale['iconTargets'] == [glyph['asset']] and stale['checks']['risk.texture']['status'] == 'STALE'
    scored = dict(glyph, kind='icon', scores=dict(form=4, beauty=5, material=4, style=5))
    sign('second', scored, inputs=inputs)
    icons.remove(glyph['asset'])
    assert run('status')['checks']['risk.texture']['status'] == 'STALE'


@pytest.mark.parametrize('initially_registered', [False, True])
def test_generated_icon_registration_is_bound_per_signature_and_keeps_first_revision(ledger, monkeypatch, initially_registered):
    run, draw, sign, _, _ = ledger
    icons = {'widget.dat'} if initially_registered else set()
    original = review.review_scope
    monkeypatch.setattr(review, 'review_scope', lambda *a, **k: dict(original(*a, **k), icons=icons))
    glyph = draw('widget.dat', kind='icon', scores=dict(form=4, beauty=5, material=5, style=5))
    tile = draw('floor.png')
    first = run('sync', '--check', 'risk.texture')
    signed = sign('first', glyph, tile, inputs=[glyph['asset']])
    for action in ('status', 'gate'):
        same = run(action)
        assert same['revision'] == signed['revision'] == first['revision']
        assert same['checks']['risk.texture'] == signed
    icons.symmetric_difference_update([glyph['asset']])
    with pytest.raises(ValueError, match='复用'):
        sign('second', dict(glyph, reuse='first'), tile, inputs=[glyph['asset']])
    repaired = sign('second', glyph, dict(tile, reuse='first'), inputs=[glyph['asset']])
    assert set(repaired['textureSigned'].values()) == {'first', 'second'}


def test_existing_incomplete_legacy_pass_cannot_discharge_a_known_sibling(ledger):
    run, draw, sign, _, folder = ledger
    tile = draw('tile.png')
    idle, lit = dict(tile, part='idle'), dict(tile, part='lit')
    sign('first', idle, dict(lit, loaded=False), status='BLOCKED')
    sign('second', idle, dict(lit, loaded=True))
    # 模拟旧版曾签发只有 lit 的回执；对应历史的审核输入、证据摘要仍可核实。
    old_texture_ledger(folder)
    receipt = folder / 'second.json'
    payload = json.loads(receipt.read_bytes())
    payload['items'] = payload['items'][1:]
    receipt.write_text(json.dumps(payload), encoding='utf8')
    old = folder / 'review.json'
    data = json.loads(old.read_bytes())
    data.pop('checksum')
    data['history'][-1]['evidence'][str(receipt)] = review.digest(receipt)
    old.write_text(json.dumps(dict(data, checksum=review.token(data))), encoding='utf8')
    assert run('gate')['checks']['risk.texture']['status'] == 'STALE'
    with pytest.raises(ValueError, match='idle'):
        sign('third', dict(lit, loaded=True))
    assert sign('third', idle, dict(lit, loaded=True))['status'] == 'PASS'


@pytest.mark.parametrize('status', ['FAIL', 'BLOCKED'])
def test_fixed_reference_claim_needs_attachment_but_unverified_fault_can_be_recorded(ledger, status):
    run, draw, sign, _, folder = ledger
    icon = draw('menu.png')
    bad = dict(icon, style=dict(verdict=status, reason='outside palette'))
    with pytest.raises(ValueError, match='固定参照'):
        sign('first', dict(bad, references=['absent.png']), status=status)
    assert review.ledger.read(folder)['history'] == []
    assert sign('first', bad, status=status)['status'] == status
    # 尚未派审，只有问题说明时不能被强迫伪造评委或图片。
    row = dict(id='risk.texture', status=status, note='fixture: waiting on reference')
    source = folder / 'fault.json'
    source.write_text(json.dumps(dict(revision=run('status')['revision'], results=[row])), encoding='utf8')
    report = run('record', '--input', str(source))
    assert report['checks']['risk.texture']['status'] == status and not report['complete']
    assert not report['checks']['risk.texture'].get('textureSigned')
    assert len(review.ledger.read(folder)['history']) == 2
