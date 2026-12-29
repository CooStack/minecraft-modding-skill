"""用隔离工程调用正式验收入口，仅替换资产目录提供的事实。"""
import json
from pathlib import Path
import subprocess
import sys

import pytest

from scripts import mc_review as review


@pytest.fixture
def project(tmp_path, monkeypatch):
    root, ledger = tmp_path / 'project', tmp_path / 'review'
    root.mkdir()
    scope = dict(work=None, staged={}, owned=[], affected={}, foreign={}, hidden={}, blocked=[], managed=True)
    calls = []

    def resolve(base, folder, work, baseline, files, tracked, joint, *, since):
        assert base == root and folder == ledger
        run.since = since
        calls.append((work, joint))
        return {**scope, 'work': scope['work'] or work}

    monkeypatch.setattr(review, 'review_scope', resolve)
    monkeypatch.setattr(review, 'private_dirs', lambda r: {r / 'art/Temp', r / 'art/.guide'})

    def run(action, *args):
        if action == 'init':
            args = ('--root', str(root), '--prompt', '核对交付', *args)
        return review.main([action, '--state', str(ledger), *args])

    def put(name, content=b'fixture'):
        file = root / name
        file.parent.mkdir(exist_ok=True, parents=True)
        file.write_bytes(content)
        return file

    def submit(report, *rows):
        source = ledger / 'result.json'
        source.write_text(json.dumps(dict(revision=report['revision'], results=rows)), encoding='utf8')
        return run('record', '--input', str(source))[0]

    run.calls, run.submit = calls, submit
    return root, ledger, scope, put, run


def other(file):
    return dict(work='other-order', asset='other-asset', sha256=review.digest(file))


def passed(key, proof, **kwargs):
    return dict(id=key, status='PASS', evidence=[str(proof)], expected='fixture', observed='fixture',
                note='fixture: checked', **kwargs)


def test_foreign_scan_preserves_revision_until_version_or_scope_changes(project):
    root, ledger, scope, put, run = project
    existing = put('existing.png', b'original')
    run('init')
    mine = put('mine.txt')
    r = run('status')[0]
    run.submit(r, passed('core.verify', mine))
    for name in ('art/Temp/copy.png', 'art/.guide/index.json'):
        put(name)
    existing.write_bytes(b'changed by another order')
    new = put('new.ogg')
    scope['foreign'] = {file.name: other(file) for file in (existing, new)}
    ok, code = run('gate')
    assert not code and ok['revision'] == r['revision'] and ok['work'] is None
    assert ok['allChanged'] == ['existing.png', 'mine.txt', 'new.ogg']
    assert ok['changed'] == ['mine.txt'] and not ok['risks']
    new.write_bytes(b'unknown change')
    stale, code = run('gate')
    assert code == 1 and stale['checks']['core.verify']['status'] == 'STALE'
    assert stale['risks']['risk.audio'] == ['new.ogg']
    scope['foreign'][new.name] = other(new)
    current = run('sync', '--file', 'new.ogg', '--file', 'art/Temp/copy.png')[0]
    assert current['risks']['risk.texture'] == ['art/Temp/copy.png']
    assert current['risks']['risk.audio'] == ['new.ogg']
    assert 'existing.png' in run('sync', '--joint')[0]['changed']
    assert run('status')[0]['joint'] and run.calls[-1] == (None, True)


def test_auto_order_binding_unknown_changes_and_blocker(project):
    root, ledger, scope, put, run = project
    run('init')
    scope['work'] = 'first'
    report = run('status')[0]
    assert report['work'] == 'first' and run.calls[-1] == (None, False)
    proof = ledger / 'result.log'
    proof.write_text('fixture: verified', encoding='utf8')
    run.submit(report, passed('core.verify', proof))
    assert run.calls[-1] == ('first', False)
    assert run.since == json.loads((ledger / 'review.json').read_bytes())['startedAt']
    scope['needsAuthorization'] = 'first'
    waiting = run('gate')[0]
    assert waiting['needsAuthorization'] == 'first' and waiting['revision'] == report['revision']
    assert waiting['complete']
    scope['blocked'] = ['同文件冲突：control.json']
    denied, code = run('gate')
    assert code == 1 and denied['blocked'] and not denied['complete'] and denied['counts'] == {'PASS': 1}
    assert not run('sync', '--joint')[0]['complete']
    for action, args in [('sync', ['--work-order', 'second']), ('gate', ['--work-order', 'first']),
                         ('status', ['--joint'])]:
        with pytest.raises(ValueError):
            run(action, *args)
    scope['work'] = 'second'
    with pytest.raises(ValueError, match='工作单'):
        run('status')


def test_unregistered_changes_shared_contracts_and_dependency_closure(project):
    root, ledger, scope, put, run = project
    run('init', '--work-order', 'main')
    files = ['src/Mine.java', 'config/link.txt', 'config/base.txt', 'gradle.properties', 'other/Temp/item.png']
    for name in files:
        scope['foreign'][name] = other(put(name))
    put('Unknown.kt', b'fun amount()=2')
    scope['owned'] = [files[0]]
    scope['affected'] = {files[1]: [files[0]], files[2]: [files[1]]}
    r, _ = run('status')
    assert set(r['changed']) == {*files[:-1], 'Unknown.kt'}
    assert r['risks']['risk.result'] == ['Unknown.kt', 'src/Mine.java']
    proof = ledger / 'test.log'
    proof.write_text('fixture: test passed', encoding='utf8')
    run.submit(r, passed('risk.result', proof, inputs=[files[0]]))
    scope['foreign'][files[2]] = other(put(files[2], b'new dependency'))
    assert run('gate')[0]['checks']['risk.result']['status'] == 'STALE'
    put(files[-1], b'unregistered edit')
    assert run('status')[0]['risks']['risk.texture'] == [files[-1]]


def test_logical_deltas_read_pending_bytes_only(project):
    root, ledger, scope, put, run = project
    logical = 'src/Controller.java'
    code = b'int amount(){return 4;} void fx(){drawIcon();playSound();}'
    put(logical, code)
    run('init', '--work-order', 'primary')
    draft = put('art/Temp/opaque.blob', code.replace(b'4', b'9'))
    scope['staged'][logical] = str(draft)
    report = run('status')[0]
    assert report['changed'] == [logical] and report['manifest'] == {logical: review.digest(draft)}
    assert report['risks'] == {'risk.result': [logical]} and report['pending'] == [logical]
    assert 'opaque' not in json.dumps(report)
    draft.write_bytes(code.replace(b'drawIcon();', b''))
    update = run('status')[0]
    assert update['revision'] != report['revision'] and update['risks']['risk.visual'] == [logical]
    assert 'risk.audio' not in update['risks']
    with pytest.raises(ValueError, match='版本已变'):
        run.submit(report, passed('core.verify', draft))
    scope['staged'][logical] = str(root / 'art/Temp/missing.blob')
    assert run('gate')[0]['blocked']


def test_unassigned_stops_delivery_without_assigning_unproven_art_risks(project):
    root, ledger, scope, put, run = project
    start = run('init', '--work-order', 'main')[0]
    proof = ledger / 'check.log'
    proof.write_bytes(b'fixture: verified')
    run.submit(start, passed('core.verify', proof))
    file = put('unknown.png')
    scope['unassigned'] = [file.name]
    r, code = run('gate')
    assert code == 1 and not r['complete'] and r['blocked'] and '--file' in r['blocked'][0]
    assert not r['changed'] and r['unassigned'] == r['allChanged'] == [file.name]
    assert r['counts'] == {'PASS': 1} and not r['risks']
    explicit = run('sync', '--file', file.name)[0]
    assert explicit['risks']['risk.texture'] == [file.name] and not explicit['unassigned']
    scope['unassigned'].append(put('unrelated.ogg').name)
    assert run('status')[0]['unassigned'] == ['unrelated.ogg']
    joint = run('sync', '--joint')[0]
    assert not joint['unassigned'] and joint['risks']['risk.audio'] == ['unrelated.ogg']


def test_unassigned_cannot_mask_previous_failure_dependencies_code_or_owned_outputs(project):
    root, ledger, scope, put, run = project
    run('init', '--work-order', 'mine')
    failed = put('failed.png')
    run.submit(run('status')[0], dict(id='risk.texture', status='FAIL', note='fixture'))
    names = ['tracked.png', 'related.png', 'gradle.properties', 'Unknown.java']
    for name in names:
        put(name)
    scope.update(unassigned=[failed.name, *names], owned=['tracked.png'], affected={'tracked.png': ['related.png']})
    r = run('gate')[0]
    assert not r['unassigned'] and set(r['changed']) == set(scope['unassigned'])
    assert r['risks']['risk.texture'] == ['failed.png', 'related.png', 'tracked.png']
    assert r['risks']['risk.result'] == ['Unknown.java']


@pytest.mark.parametrize('external', [False, True])
def test_preflight_same_content_publication_uses_logical_evidence(project, external):
    root, ledger, scope, put, run = project
    library = root.parent / 'library' if external else root
    if external:
        scope['library'] = str(library)
    logical = ('@library/' if external else '') + 'textures/wall.png'
    draft = put('art/Temp/raw', b'\x89PNG\r\n\x1a\nfixture')
    scope['staged'][logical] = str(draft)
    r, _ = run('init', '--work-order', 'primary', '--file', logical)
    sha = review.digest(draft)
    assert r['manifest'] == {logical: sha} and r['risks']['risk.texture'] == [logical]
    verdict = dict(verdict='PASS', reason='fixture')
    item = dict(asset=logical, sha256=sha, view=logical, reference='fixture', blind='fixture',
                identity=verdict, material=verdict, style=verdict)
    receipt = ledger / 'blind.json'
    receipt.write_text(json.dumps(dict(method='subagent', reviewer='test-reader', items=[item])), encoding='utf8')
    rows = [passed('core.verify', draft), passed('risk.texture', receipt, authors=['creator'], textureReview=receipt.name),
            passed('risk.visual', receipt)]
    for row in rows[1:]:
        row['evidence'].append(logical)
    accepted = run.submit(r, *rows)
    assert not accepted['complete'] and accepted['candidateReady'] and accepted['pending']
    assert not run('status')[0]['complete'] and run('gate')[1] == 1
    with pytest.raises(ValueError, match='candidate'):
        run('status', '--candidate')
    candidate, code = run('gate', '--candidate')
    assert not code and candidate['complete'] and candidate['revision'] == r['revision']
    scope['blocked'] = ['未解决冲突']
    assert run('gate', '--candidate')[1] == 1
    scope['blocked'] = []
    r = run('gate', '--candidate')[0]
    assert r['complete']
    assert accepted['checks']['core.verify']['evidence'] == {logical: sha}
    assert str(draft) not in json.dumps(accepted)
    destination = library / 'textures/wall.png'
    destination.parent.mkdir(exist_ok=True, parents=True)
    draft.rename(destination)
    scope.update(staged={}, owned=[logical], pending=[])
    final, code = run('gate')
    assert not code and final['revision'] == r['revision'] and not final['pending']
    assert final['manifest'] == {logical: sha} and final['counts'] == {'PASS': 3}
    destination.write_bytes(b'new revision')
    assert run('gate')[0]['counts'] == {'STALE': 3}


def test_native_draft_restores_only_checked_hidden_files(project):
    root, ledger, scope, put, run = project
    name = 'native/item.bbmodel'
    file = put(name, b'{"textures":[]}')
    before = run('init')[0]
    scope['hidden'][name] = review.digest(file)
    file.write_bytes(b'{"textures":[{}]}')
    assert run('status')[0]['revision'] == before['revision']
    scope['hidden'].clear()
    assert run('status')[0]['risks']['risk.texture'] == [name]
    scope['hidden'][name] = None
    assert run('sync', '--file', name)[0]['risks']['risk.texture'] == [name]


def test_external_project_snapshot_ignores_other_delivery_but_not_unattributed_edits(project):
    root, ledger, scope, put, run = project
    library = root.parent / 'library'
    library.mkdir()
    original = library / 'existing.txt'
    original.write_bytes(b'initial')
    scope.update(library=str(library), external={'@library/existing.txt': review.digest(original)})
    initial = run('init')[0]
    assert not initial['changed']
    new = library / 'new.ogg'
    new.write_bytes(b'unrelated')
    scope['external']['@library/new.ogg'] = review.digest(new)
    scope['foreign']['@library/new.ogg'] = other(new)
    r = run('status')[0]
    assert r['revision'] == initial['revision'] and r['allChanged'] == ['@library/new.ogg']
    original.write_bytes(b'outside edit')
    new.write_bytes(b'outside edit')
    (library / 'not-in-this-project.png').write_bytes(b'irrelevant')
    r = run('status')[0]
    assert r['changed'] == ['@library/existing.txt', '@library/new.ogg']
    assert r['risks'] == {'risk.audio': ['@library/new.ogg']}


def claim(ledger, name, owner):
    path = ledger / 'ownership.json'
    path.write_text(json.dumps(dict(path=name, **owner, impact='fixture: unrelated')), encoding='utf8')
    return ['--correct', 'risk.texture:' + name, '独立引用，未影响本单', path.name]


@pytest.mark.parametrize('legacy', [False, True])
def test_per_file_failure_correction_preserves_original_history_and_rechecks_claim(project, legacy):
    root, ledger, scope, put, run = project
    run('init')
    name = 'item.png'
    file = put(name)
    run.submit(run('status')[0], dict(id='risk.texture', status='FAIL', note='fixture'))
    path = ledger / 'review.json'
    state = json.loads(path.read_bytes())
    if legacy:
        state.pop('startedAt')
        for field in ('riskTargets', 'ownedTargets'):
            state['history'][0].pop(field)
        state.pop('checksum')
        state['checksum'] = review.token(state)
        path.write_text(json.dumps(state), encoding='utf8')
    owner = other(file)
    scope['foreign'][name] = owner
    pending = run('gate')[0]
    # 升级后为旧台账记录保守下界；另以真实提交回执验证旧摘要不会被错误重认。
    assert run.since == json.loads(path.read_bytes())['startedAt']
    assert legacy or run.since == state['startedAt']
    assert pending['foreignFailures']['risk.texture'] == [name]
    with pytest.raises(ValueError, match='逐件'):
        run.submit(pending, passed('risk.texture', file))
    with pytest.raises(ValueError, match='不能通过纠偏'):
        run('sync', '--correct', 'risk.texture', 'other order', 'ownership.json')
    with pytest.raises(ValueError, match='SHA-256'):
        run('sync', *claim(ledger, name, dict(owner, sha256='wrong')))
    correction = claim(ledger, name, owner)
    fixed = run('sync', *correction)[0]
    assert 'risk.texture:' + name in fixed['corrected'] and set(fixed['checks']) == {'core.verify'}
    assert json.loads(path.read_bytes())['history'] == state['history']
    run.submit(fixed, passed('core.verify', ledger / 'ownership.json'))
    assert run('gate')[1] == 0
    (ledger / 'ownership.json').write_bytes(b'{}')
    assert 'risk.texture' in run('gate')[0]['checks']
    claim(ledger, name, owner)
    scope['affected'] = {name: ['current.json']}
    assert name in run('gate')[0]['risks']['risk.texture']
    scope['affected'] = {}
    scope['foreign'][name] = other(put(name, b'new version'))
    with pytest.raises(ValueError, match='历史版本'):
        run('sync', *claim(ledger, name, scope['foreign'][name]))
    assert run('gate')[1] == 1


def test_real_failure_and_other_targets_survive_path_correction(project):
    root, ledger, scope, put, run = project
    run('init', '--work-order', 'mine')
    mine, foreign = put('a.png'), put('b.png')
    scope['owned'] = [mine.name]
    run.submit(run('status')[0], dict(id='risk.texture', status='FAIL', note='fixture: edge mismatch'))
    scope['foreign'][foreign.name] = other(foreign)
    fixed = run('sync', *claim(ledger, foreign.name, other(foreign)))[0]
    assert fixed['risks']['risk.texture'] == [mine.name] and 'risk.texture' in fixed['checks']
    with pytest.raises(ValueError, match='不能通过纠偏'):
        run('sync', *claim(ledger, mine.name, other(mine)))
    scope['owned'] = []
    scope['foreign'][mine.name] = other(mine)
    with pytest.raises(ValueError, match='不能通过纠偏'):
        run('sync', *claim(ledger, mine.name, other(mine)))
    assert run('gate')[1] == 1


def test_our_new_pass_does_not_sign_off_excluded_audio_when_claim_expires(project):
    root, ledger, scope, put, run = project
    run('init')
    own, unrelated = put('sound/own.ogg'), put('sound/other.ogg')
    key = 'risk.audio'
    run.submit(run('status')[0], dict(id=key, status='FAIL', note='fixture: check both versions'))
    name = unrelated.relative_to(root).as_posix()
    scope['foreign'][name] = other(unrelated)
    correction = claim(ledger, name, other(unrelated))
    correction[1] = key + ':' + name
    r = run('sync', *correction)[0]
    assert r['risks'][key] == [own.relative_to(root).as_posix()] and key in r['checks']
    proof = ledger / 'receipt.log'
    proof.write_bytes(b'fixture: mediaId=audio-1')
    run.submit(r, passed('core.verify', proof), passed(key, proof, mediaId='audio-1'))
    assert run('gate')[1] == 0
    (ledger / 'ownership.json').write_bytes(b'{}')
    stale, code = run('gate')
    assert code == 1 and stale['foreignFailures'][key] == [name] and stale['checks'][key]['status'] == 'STALE'


def test_crash_releases_os_lock_and_direct_cli_accepts_existing_lock(tmp_path):
    root, ledger = tmp_path / 'root', tmp_path / 'review'
    root.mkdir()
    ledger.mkdir()
    lock = ledger / 'review.lock'
    lock.write_bytes(b'preexisting')
    command = [sys.executable, '-B', '-X', 'utf8']
    subprocess.run([*command, '-c', 'from scripts.mc_review import exclusive; import sys,os; from pathlib import Path\n'
                    'with exclusive(Path(sys.argv[1])): os._exit(0)', str(ledger)],
                   cwd=review.ROOT, check=True, timeout=20)
    subprocess.run([*command, str(Path(review.__file__)), 'init', '--root', str(root), '--state', str(ledger),
                    '--prompt', '检查入口'], check=True, timeout=20)
    assert lock.read_bytes() == b'preexisting'
