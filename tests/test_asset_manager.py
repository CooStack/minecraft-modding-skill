"""End-to-end fixtures. All roles, crashes and reclamation are sandboxed by tmp_path."""
import base64
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

from scripts import asset_manager, mc_review
from scripts.mc_assets import publish, work
from scripts.mc_assets.store import Store, digest


CLI = Path(asset_manager.__file__)
PNG = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=')


class Session:
    def __init__(self, project, name, *, agent='lead', init=True):
        self.root, self.state = project, project.parent / ('ledger-' + name)
        self.actor = dict(session=name, agent=agent, task='task.' + name)
        if init:
            self.review('init', '--prompt', '验收本次修改', '--root', str(project))

    def call(self, action, *, user=False, **args):
        return asset_manager.execute(self.root, action, args, actor=self.actor, user=user, state=self.state)

    def review(self, action='status', *args):
        return mc_review.main([action, '--state', str(self.state), *args])[0]

    def certify(self, *, textures_only=False, extra_inputs=()):
        report = self.review()
        assert not report['blocked'], report
        proof = self.state / ('proof-' + report['revision'] + '.log')
        proof.write_text('isolated fixture assertion: observed artifact digest ' + str(report['manifest']), encoding='utf8')
        rows = []
        for name, item in report['checks'].items():
            if textures_only and name != 'risk.texture':
                continue
            if item['status'] == 'PASS':
                continue
            row = dict(id=name, status='PASS', note='fixture: content and ownership assertion',
                       expected='fixture', observed='fixture', evidence=[proof.name])
            if name in ('risk.visual', 'risk.texture'):
                sample = self.state / 'one.png'
                sample.write_bytes(PNG)
                row['evidence'].append(sample.name)
            if name == 'risk.texture':
                criterion = dict(verdict='PASS', reason='synthetic fixture, receipt structure only')
                items = [dict(asset=p, sha256=report['manifest'][p], view='one.png', blind='synthetic',
                              reference='fixture', identity=criterion, material=criterion, style=criterion)
                         for p in report['risks'][name]]
                for entry in items:
                    if entry['asset'] in report['iconTargets']:
                        entry.update(kind='icon', scores=dict(form=4, beauty=4, material=4, style=4))
                receipt = self.state / 'texture.json'
                receipt.write_text(json.dumps(dict(method='subagent', reviewer='fixture-reader', items=items)), encoding='utf8')
                row.update(authors=['fixture-owner'], textureReview=receipt.name)
                if textures_only:
                    row['inputs'] = [*report['risks'][name], *extra_inputs]
                row['evidence'].append(receipt.name)
            rows.append(row)
        if rows:
            f = self.state / 'input.json'
            f.write_text(json.dumps(dict(revision=report['revision'], results=rows)), encoding='utf8')
            self.review('record', '--input', str(f))
        result = self.review('gate', '--candidate')
        assert result['complete'] != textures_only, result
        return result

    def approve(self, ticket):
        plan = self.call('plan', work=ticket['work'])
        return self.call('authorize', work=ticket['work'], plan=plan['plan'], user=True)

    def commit(self, ticket, *, auto=True, **kwargs):
        if auto:
            self.certify()
            if self.call('plan', work=ticket['work'])['protectedOverwrites']:
                self.approve(ticket)
        return self.call('commit', **auth(ticket), summary='verified fixture change', **kwargs)


def auth(ticket):
    return {k: ticket[k] for k in ('work', 'token')}


def edit(ticket, data, index=0):
    path = Path(ticket['files'][index]['copy'])
    path.write_bytes(data)
    return path


@pytest.fixture(autouse=True)
def isolated_records(tmp_path, monkeypatch):
    from scripts.mc_assets import ownership
    monkeypatch.setattr(ownership, '_cache', lambda: tmp_path / 'test-guide-cache')
    monkeypatch.setenv('USERPROFILE', str(tmp_path))
    monkeypatch.setenv('HOME', str(tmp_path))


@pytest.fixture
def project(tmp_path):
    path = tmp_path / '工坊'
    path.mkdir()
    return path


def existing(root, name, data=b'original', **options):
    file = root / 'mod-assets' / 'projects' / (name + '.dat')
    file.parent.mkdir(exist_ok=True, parents=True)
    file.write_bytes(data)
    asset_manager.execute(root, 'create', dict(name=name, type='project', register=True, source=file.relative_to(root).as_posix(), **options))
    return file


def test_cli_read_only_and_fine_grained_competition(project):
    def start(action, actor, **args):
        return subprocess.Popen([sys.executable, '-B', '-X', 'utf8', CLI, action, '--root', project, '--session', actor,
                                 '--args', json.dumps(args)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert json.loads(start('list', 'reader').communicate()[0])['items'] == []
    assert not list(project.iterdir())
    for name in ('铅笔', '纹样'):
        existing(project, name)
    children = [start('checkout', who, asset=name) for who, name in [('a', '铅笔'), ('b', '铅笔'), ('c', '纹样')]]
    receipts = [json.loads(p.communicate(timeout=20)[0]) for p in children]
    assert sorted(p.returncode for p in children[:2]) == [0, 2] and children[2].returncode == 0, receipts
    winners = [item for item in receipts if 'token' in item]
    assert len({t['work'] for t in winners}) == 2
    edit(winners[0], b'new')
    view = json.loads(start('inspect', 'reader', asset='铅笔').communicate()[0])
    assert Path(view['originals'][0]).read_bytes() == b'original' and view['working']
    assert all(t['token'] not in str(view) and t['resumeKey'] not in str(view) for t in winners)
    create = [start('create', who, name='风' + who, type='gui', exports=['assets/mod/textures/gui/shared.png']) for who in 'ab']
    for p in create:
        p.communicate(timeout=20)
    assert sorted(p.returncode for p in create) == [0, 2]
    duplicate = start('create', 'd', name='铅笔', type='sound', filename='pencil.wav')
    assert '名称' in json.loads(duplicate.communicate()[0])['error']


@pytest.mark.parametrize('kind,folder', [('texture', 'block'), ('icon', 'item'), ('gui', 'gui')])
def test_reviewed_texture_enters_normal_build_before_integration(project, kind, folder):
    gradle = project / 'build.gradle'
    gradle.write_text('// initial')
    session = Session(project, 'art')
    path = f'fabric/src/main/resources/assets/test/textures/{folder}/brush.png'
    session.call('create', name='brush', type=kind, exports=[path], filename='brush.pixel.json')
    ticket = session.call('checkout', asset='brush')
    edit(ticket, json.dumps(dict(type='ai-pixel-bench', version=1, document=dict(
        format=1, width=1, height=1, layers=[{}], frames=[], frameOrder=[1], frame=1))).encode())
    draft = edit(ticket, PNG, 1)
    (project / 'Item.java').write_text('class Item {int amount(){return 4;}}')
    session.review('sync', '--category', 'ingame')
    def install(reviewers=('fixture-reader',)):
        return asset_manager.execute(project, 'commit', dict(**auth(ticket), texturesOnly=True, summary='fixture'),
                                     actor=session.actor, state=session.state, reviewers=reviewers)
    with pytest.raises(ValueError, match='盲审'):
        install()
    session.certify(textures_only=True)
    with pytest.raises(ValueError, match='验收未完成'):
        session.commit(ticket, auto=False)
    with pytest.raises(ValueError, match='独立纹理委派'):
        install(())
    draft.write_bytes(PNG + b'changed')
    with pytest.raises(ValueError, match='盲审'):
        install()
    draft.write_bytes(PNG)
    gradle.write_text('// changed launch settings')
    assert not (project / path).exists()
    assert install()['texturesOnly']
    assert (project / path).read_bytes() == PNG
    assert session.call('inspect', asset='brush')['acceptance']['scope'] == 'risk.texture'
    assert not any(c['path'] == 'Item.java' for c in Store(project).load().db['changes'])
    report = session.review('gate')
    assert not report['pending'] and not report['complete']
    assert report['checks']['risk.texture']['status'] == 'PASS'
    for key in ['core.verify', 'risk.visual', 'risk.result', 'ingame.prepare', 'ingame.run']:
        assert report['checks'][key]['status'] == 'PENDING'
    model = 'fabric/src/main/resources/assets/test/models/item/brush.json'
    (project / model).parent.mkdir(parents=True)
    (project / model).write_text(json.dumps({'textures': {'layer0': f'test:{folder}/brush'}}))
    switched = session.review('gate')
    assert path in switched['affected'][model]
    assert switched['checks']['risk.texture']['status'] == 'PASS'
    source = project / ticket['files'][0]['path']
    original = source.read_bytes()
    source.write_bytes(original + b' ')
    assert session.review('gate')['checks']['risk.texture']['status'] == 'STALE'
    source.write_bytes(original)
    (project / path).write_bytes(PNG + b'external')
    assert session.review('gate')['checks']['risk.texture']['status'] == 'STALE'


def test_texture_commit_respects_build_transform_and_resource_root(project):
    session = Session(project, 'transform')
    path = 'data/test/assets/test/textures/gui/bar.png'
    session.call('create', name='bar', type='gui', exports=[path])
    ticket = session.call('checkout', asset='bar')
    edit(ticket, PNG)
    build = project / 'build.gradle'
    build.write_text('// transform')
    session.certify(textures_only=True, extra_inputs=[build.name])
    with pytest.raises(ValueError, match='仅可先提交'):
        session.commit(ticket, auto=False, texturesOnly=True)
    build.write_text('// new transform')
    assert session.review('gate')['checks']['risk.texture']['status'] == 'STALE'


def test_repaired_image_can_enter_retest_without_clearing_failure(project):
    session = Session(project, 'repair')
    path = 'assets/test/textures/block/ice.png'
    session.call('create', name='ice', type='texture', exports=[path])
    ticket = session.call('checkout', asset='ice')
    report = session.review('sync', '--category', 'ingame')
    f = session.state / 'failure.json'
    f.write_text(json.dumps(dict(revision=report['revision'], results=[dict(
        id='ingame.run', status='FAIL', note='missing texture', runId='missing')])))
    session.review('record', '--input', str(f))
    edit(ticket, PNG)
    session.certify(textures_only=True)
    session.commit(ticket, auto=False, texturesOnly=True)
    report = session.review('gate')
    assert not report['complete'] and report['checks']['ingame.run']['status'] == 'STALE'
    assert report['checks']['ingame.run']['runId'] == 'missing'


def test_texture_commit_rejects_mixed_group_and_prior_failure(project):
    session = Session(project, 'mixed')
    path = 'assets/test/textures/gui/bar.png'
    session.call('create', name='bar', type='gui', exports=[path, 'assets/test/models/item/bar.json'])
    ticket = session.call('checkout', asset='bar')
    edit(ticket, PNG)
    edit(ticket, b'{"parent":"minecraft:item/generated"}', 1)
    report = session.certify(textures_only=True)
    with pytest.raises(ValueError, match='仅可先提交'):
        session.commit(ticket, auto=False, texturesOnly=True)
    f = session.state / 'failure.json'
    f.write_text(json.dumps(dict(revision=report['revision'], results=[dict(id='risk.visual', status='FAIL', note='fixture')])))
    session.review('record', '--input', str(f))
    with pytest.raises(ValueError, match='失败或受阻'):
        session.commit(ticket, auto=False, texturesOnly=True)
    assert not (project / path).exists()


def test_texture_commit_respects_original_and_review_evidence(project):
    path = 'assets/demo/textures/item/coin.png'
    target = project / path
    target.parent.mkdir(parents=True)
    target.write_bytes(b'original')
    session = Session(project, 'original')
    session.call('create', name='coin', type='icon', register=True, exports=[path])
    ticket = session.call('checkout', asset='coin')
    edit(ticket, PNG)
    session.certify(textures_only=True)
    with pytest.raises(publish.ProtectedOverwrite):
        session.commit(ticket, auto=False, texturesOnly=True)
    assert session.review('gate')['textureApproval']
    session.approve(ticket)
    assert not session.review('gate')['textureApproval']
    (session.state / 'one.png').write_bytes(b'lost')
    with pytest.raises(ValueError, match='盲审'):
        session.commit(ticket, auto=False, texturesOnly=True)
    assert target.read_bytes() == b'original'
    (session.state / 'one.png').write_bytes(PNG)
    session.commit(ticket, auto=False, texturesOnly=True)
    assert target.read_bytes() == PNG and not session.review('gate')['complete']
    session.certify()
    assert session.review('gate')['complete']


def test_create_search_publish_rename_archive_and_restore(project):
    a = Session(project, 'painter')
    output = 'fabric/src/main/resources/assets/tea/lang/zh_cn.json'
    info = a.call('create', type='project', name='铜镜', nameEn='Copper Mirror', tags=['antique'], aliases=['鉴'],
                  filename='mirror.dat', exports=[output], resourceId='tea:mirror')
    assert info['version'] == 0 and info['next'] == 'checkout'
    assert a.call('inspect', asset='鉴')['next'] == 'read'
    t = a.call('checkout', asset='鉴')
    source = edit(t, b'editable')
    export = edit(t, b'{"key":"translation"}', 1)
    assert not (project / output).exists()
    with pytest.raises(ValueError, match='验收'):
        a.commit(t, auto=False)
    assert a.call('status', work=t['work'])['items'][0]['groups'][0]['state'] == 'rework'
    report = a.certify()
    assert set(report['pending']) == {row['path'] for row in t['files']}
    result = a.commit(t, auto=False)
    assert result['published'][info['id']] == 1
    assert a.review('gate')['complete'] and not a.review()['pending']
    assert not source.exists() and not export.exists()
    original = Path(info['originals'][0])
    assert original.read_bytes() == b'editable' and json.loads((project / output).read_bytes())['key'] == 'translation'
    for needle in ('铜镜', '鉴', 'COPPER MIRROR', 'tea:mirror', output, str(project/output), str(original)):
        assert a.call('locate', query=needle)['originals'] == [str(original)]
    assert a.call('search', type='project', status='published', tag='antique')['items'][0]['id'] == info['id']
    a.call('rename', asset='鉴', name='铜鉴')
    assert a.call('inspect', asset='铜镜')['id'] == info['id']
    a.call('archive', asset='铜鉴')
    with pytest.raises(ValueError, match='归档'):
        a.call('checkout', asset='鉴')
    assert a.call('restore', asset='鉴')['status'] == 'published'


def test_cross_session_lease_renew_recover_and_fence(project, monkeypatch):
    original = existing(project, '草稿')
    a, b = Session(project, 'first'), Session(project, 'second')
    t = a.call('checkout', asset='草稿', ttl=2)
    assert a.call('renew', **auth(t), ttl=60)['expires'] > t['expires']
    old = edit(t, b'work in progress')
    with pytest.raises(ValueError, match='凭证'):
        b.call('release', **auth(t))
    with pytest.raises(ValueError, match='未提交'):
        a.call('release', **auth(t))
    with pytest.raises(ValueError, match='有效锁'):
        b.call('recover', work=t['work'], resumeKey=t['resumeKey'])
    a.call('release', **auth(t), park=True)
    with pytest.raises(ValueError, match='恢复凭证'):
        b.call('recover', work=t['work'])
    new = b.call('recover', work=t['work'], resumeKey=t['resumeKey'])
    assert Path(new['files'][0]['copy']).read_bytes() == b'work in progress'
    old.write_bytes(b'old editor still running')
    with pytest.raises(ValueError, match='凭证'):
        a.commit(t, auto=False)
    b.commit(new)
    assert original.read_bytes() == b'work in progress' and old.read_bytes() == b'old editor still running'
    c, d = Session(project, 'expired'), Session(project, 'next')
    lock = c.call('checkout', asset='草稿', ttl=1)
    draft = edit(lock, b'unfinished')
    with monkeypatch.context() as m:
        m.setattr(work.time, 'time', lambda: lock['expires'] + 1)
        with pytest.raises(ValueError, match='失效'):
            c.call('renew', **auth(lock))
        other = d.call('checkout', asset='草稿')
        edit(other, b'winner')
        d.commit(other)
    with pytest.raises(ValueError, match='凭证|版本|工作稿'):
        c.commit(lock, auto=False)
    assert draft.read_bytes() == b'unfinished' and original.read_bytes() == b'winner'


def test_takeover_preserves_first_and_protection_error_does_not_unlock(project, monkeypatch):
    existing(project, '视图')
    a, b = Session(project, 'one'), Session(project, 'two')
    t = a.call('checkout', asset='视图')
    prior = edit(t, b'valuable')
    plan = b.call('plan', work=t['work'])
    with pytest.raises(ValueError, match='无权'):
        b.call('takeover', work=t['work'], plan=plan['plan'])
    with monkeypatch.context() as m:
        m.setattr(work, 'preserve', lambda *a: (_ for _ in ()).throw(OSError('disk full')))
        with pytest.raises(OSError, match='disk full'):
            b.call('takeover', work=t['work'], plan=plan['plan'], user=True)
    a.call('renew', **auth(t))
    current = b.call('plan', work=t['work'])
    b.call('takeover', work=t['work'], plan=current['plan'], user=True)
    prior.write_bytes(b'after takeover')
    with pytest.raises(ValueError, match='凭证'):
        a.call('renew', **auth(t))
    u = b.call('recover', work=t['work'])
    assert Path(u['files'][0]['copy']).read_bytes() == b'valuable'


def test_manual_edit_and_version_bound_approval(project):
    path = existing(project, '源')
    a = Session(project, 'a')
    t = a.call('checkout', asset='源')
    candidate = edit(t, b'reviewed')
    a.certify()
    with pytest.raises(ValueError, match='授权|authorize'):
        a.commit(t, auto=False)
    a.approve(t)
    candidate.write_bytes(b'changed again')
    with pytest.raises(ValueError, match='验收'):
        a.commit(t, auto=False)
    a.certify()
    with pytest.raises(ValueError, match='authorize'):
        a.commit(t, auto=False)
    a.approve(t)
    path.write_bytes(b'human')
    with pytest.raises(ValueError, match='外部'):
        a.commit(t, auto=False)
    assert path.read_bytes() == b'human' and candidate.read_bytes() == b'changed again'


def test_delegate_group_and_selective_release(project):
    existing(project, 'skin')
    existing(project, 'animation')
    existing(project, 'rig', dependencies=['skin', 'animation'])
    parent = Session(project, 'team')
    child = Session(project, 'team', agent='maker', init=False)
    t = parent.call('checkout', asset='rig')
    with pytest.raises(ValueError, match='委派'):
        child.call('checkout', asset='skin', work=t['work'])
    parent.call('delegate', **auth(t), agent='maker', assets=['skin', 'animation'])
    c = child.call('checkout', assets=['skin', 'animation'], work=t['work'])
    with pytest.raises(ValueError, match='凭证'):
        parent.call('release', **auth(c))
    edit(t, b'bone')
    edit(c, b'color')
    edit(c, b'pose', 1)
    assert len(parent.review()['pending']) == 3
    parent.certify()
    parent.approve(t)
    child.commit(c, auto=False)
    parent.commit(t, auto=False)
    assert parent.review('gate')['complete']
    assert parent.call('dependencies', asset='skin')['referencedBy'][0]['name'] == 'rig'


@pytest.mark.parametrize('crash', [False, True])
def test_multi_file_fault_and_real_restart(project, crash, monkeypatch):
    paths = [existing(project, name) for name in ('first', 'second')]
    a = Session(project, 'writer')
    t = a.call('checkout', assets=['first', 'second'])
    drafts = [edit(t, b'proposed', i) for i in (0, 1)]
    a.certify()
    a.approve(t)
    if crash:
        script = '''
import json, os, sys
from scripts import asset_manager
from scripts.mc_assets import publish
install = publish._install
def fail(*args):
    install(*args)
    os._exit(73)
publish._install=fail
asset_manager.execute(sys.argv[1], 'commit', json.loads(sys.argv[2]), actor=json.loads(sys.argv[3]), state=sys.argv[4])
'''
        result = subprocess.run([sys.executable, '-B', '-X', 'utf8', '-c', script, project,
                                 json.dumps({**auth(t), 'summary': 'fixture'}), json.dumps(a.actor), a.state], cwd=CLI.parents[1])
        assert result.returncode == 73
        assert a.call('status')['interruptedPublication'] and not a.review('gate')['complete']
        assert a.call('recover')['recovered']
        t = a.call('recover', work=t['work'])
    else:
        install = publish._install
        def fail(*args):
            install(*args)
            raise OSError('simulated I/O failure')
        with monkeypatch.context() as m:
            m.setattr(publish, '_install', fail)
            with pytest.raises(OSError, match='simulated'):
                a.commit(t, auto=False)
    assert all(p.read_bytes() == b'original' for p in paths)
    assert all(p.read_bytes() == b'proposed' for p in drafts)
    assert a.call('inspect', asset='first')['version'] == 1
    a.commit(t)
    assert all(p.read_bytes() == b'proposed' for p in paths)


def test_foreign_texture_commit_does_not_reopen_verified_gui_but_joint_does(project):
    a, b, joint = (Session(project, name) for name in ('gui', 'icon', 'release'))
    a.call('create', type='gui', name='雕刻', filename='panel.dat')
    t = a.call('checkout', asset='雕刻')
    edit(t, b'panel')
    prior = a.certify()
    icon = 'src/main/resources/assets/winter/textures/item/frost_silk.png'
    b.call('create', type='icon', name='霜蛛丝', resourceId='winter:frost_silk', exports=[icon])
    u = b.call('checkout', asset='霜蛛丝')
    edit(u, PNG)
    assert not a.review('gate')['complete'] and a.review('gate')['revision'] == prior['revision']
    b.commit(u)
    after = a.review('gate', '--candidate')
    assert after['complete'] and after['revision'] == prior['revision']
    assert icon in after['allChanged'] and after['foreign'][icon]['work'] == u['work']
    assert 'risk.texture' not in after['checks'] and icon not in after['changed']
    assert joint.review('sync', '--joint')['risks']['risk.texture'] == [icon]
    a.commit(t, auto=False)
    assert a.review('gate')['complete']
    assert a.review('sync', '--file', icon)['risks']['risk.texture'] == [icon]
    (project / icon).write_bytes(b'external')
    external = b.review('gate')
    assert not external['complete'] and icon in external['changed']


@pytest.mark.parametrize('legacy', [False, True])
def test_implicit_edge_survives_explicit_removal_and_rechecks_transitive_version(project, legacy):
    shared = existing(project, 'shared')
    owner = Session(project, 'overlap')
    for name, body, dep in [('parent', {}, 'shared'), ('leaf', {'parent': 'demo:parent'}, 'parent')]:
        path = project / f'src/main/resources/assets/demo/models/{name}.json'
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(json.dumps(body), encoding='utf8')
        owner.call('create', name=name, type='project', register=True,
                   exports=[path.relative_to(project).as_posix()], dependencies=[dep])
    ticket = owner.call('checkout', asset='leaf', dependencies=[])
    with Store(project).edit() as store:
        group, = store.orders[ticket['work']]['groups'].values()
        assert {store.assets[i]['name'] for i in group['dependencies']} == {'parent', 'shared'}
        if legacy:
            group['dependencies'] = {}
    edit(ticket, b'{"parent":"demo:parent", "display":{}}')
    shared.write_bytes(b'external')
    with pytest.raises(ValueError, match='依赖在外部发生变化'):
        owner.commit(ticket)
    assert owner.call('inspect', asset='leaf')['version'] == 1


def test_shared_chain_and_unmanaged_code_are_rechecked(project):
    shared = existing(project, 'palette')
    existing(project, 'shader', dependencies=['palette'])
    existing(project, 'widget', dependencies=['shader'])
    a, b = Session(project, 'app'), Session(project, 'palette')
    t = a.call('checkout', asset='widget')
    edit(t, b'new UI')
    a.certify()
    u = b.call('checkout', asset='palette')
    edit(u, b'new shared')
    b.commit(u)
    changed = a.review('gate')
    assert not changed['complete'] and shared.relative_to(project).as_posix() in changed['changed']
    assert changed['checks']['core.verify']['status'] == 'STALE'
    (project / 'Rules.java').write_text('class Rules { int power() { return 4; } }', encoding='utf8')
    (project / 'build.gradle.kts').write_text('version = "updated"', encoding='utf8')
    a.call('track', work=t['work'], paths=['Rules.java'])
    assert {'Rules.java', 'build.gradle.kts'} <= set(a.review()['risks']['risk.result'])
    a.commit(t)
    assert a.review('gate')['complete']


def test_explicit_temporary_link_blocks_release_and_protects_files(project):
    for name in ('viewer', 'remote'):
        existing(project, name)
    a, b = Session(project, 'a'), Session(project, 'b')
    t, u = a.call('checkout', asset='viewer'), b.call('checkout', asset='remote')
    edit(t, b'display')
    path = edit(u, b'simulation')
    a.call('link', **auth(t), otherWork=u['work'], asset='remote', plan=b.call('plan', work=u['work'])['plan'])
    a.certify()
    with pytest.raises(ValueError, match='临时联调'):
        a.commit(t, auto=False)
    b.commit(u)
    assert path.exists() and not a.call('cleanup')['files']
    a.call('unlink', **auth(t), asset='remote')
    assert a.review('gate', '--candidate')['checks']['core.verify']['status'] == 'STALE'
    assert a.call('cleanup')['files'][0]['path'] == str(path)


def test_history_content_limits_safety_and_replay(project):
    src = existing(project, 'parts')
    first = Session(project, 'loop-0')
    first.call('configure', user=True, historyLimit=2)
    first.call('pin', asset='parts', version=1)
    for i in range(10):
        agent = Session(project, f'iteration-{i}')
        ticket = agent.call('checkout', asset='parts')
        copy = edit(ticket, (b'alternating-A' if i % 2 else b'alternating-B') + str(i//3).encode())
        agent.commit(ticket)
        assert not copy.exists() and src.exists()
    assert len(list((project / 'mod-assets/.guide/objects').glob('*/*'))) <= 3
    history = first.call('history', asset='parts')
    assert history['total'] == 11 and history['items'][-1]['keep']
    first.call('configure', user=True, maxBytes=20)
    with pytest.raises(ValueError, match='上限'):
        first.call('checkout', asset='parts')
    preview = first.call('cleanup', history=True)
    assert preview['usage']['overLimit'] and preview['history']
    assert not any(row['version'] == 1 for row in preview['versions'])
    with pytest.raises(ValueError, match='无权'):
        first.call('cleanup', history=True, apply=True, plan=preview['plan'])
    first.call('cleanup', user=True, history=True, apply=True, plan=preview['plan'])
    first.call('configure', user=True, maxBytes=0)
    restore = first.call('checkout', asset='parts', version=1)
    assert Path(restore['files'][0]['copy']).read_bytes() == b'original'
    assert src.read_bytes() != b'original'


def test_cleanup_exact_preview_protects_evidence_and_drafts(project):
    original = existing(project, 'canvas')
    existing(project, 'unfinished')
    a, b = Session(project, 'a'), Session(project, 'b')
    a.call('configure', autoClean=False, user=True)
    t = a.call('checkout', asset='canvas')
    u = b.call('checkout', asset='unfinished')
    edit(t, b'new formal')
    dirty = edit(u, b'never garbage')
    scratch = Path(t['scratch'])
    for name in ['cache', 'evidence', 'creation', 'test']:
        (scratch / name).write_text('owned ' + name, encoding='utf8')
        a.call('scratch', **auth(t), path=name, kind=name)
    (scratch / 'unknown').write_bytes(b'not registered')
    assert not a.call('cleanup')['files']
    a.commit(t)
    dry = a.call('cleanup')
    assert {r['kind'] for r in dry['files']} == {'cache', 'test', 'duplicate'}
    (scratch / 'test').write_bytes(b'new user data')
    with pytest.raises(ValueError, match='清单'):
        a.call('cleanup', apply=True, plan=dry['plan'])
    exact = a.call('cleanup')
    deleted = a.call('cleanup', apply=True, plan=exact['plan'])
    assert deleted['removed'] == [r['path'] for r in exact['files']]
    assert {p.name for p in scratch.iterdir()} == {'evidence', 'creation', 'test', 'unknown'}
    assert original.read_bytes() == b'new formal' and dirty.read_bytes() == b'never garbage'
    assert not a.call('cleanup')['files']


def test_old_project_scan_repair_corruption_and_external_changes(project):
    file = project / 'mod-assets/原图/草图.psd'
    file.parent.mkdir(parents=True)
    file.write_bytes(b'old source')
    a = Session(project, 'a')
    scan = a.call('scan')
    assert len(scan['added']) == 1 and not (project / 'mod-assets/.guide').exists()
    aid, = a.call('repair', plan=scan['plan'])['registered']
    renamed = file.with_name('重命名.psd')
    file.rename(renamed)
    plan = a.call('scan')
    assert plan['moves'][0]['asset'] == aid
    a.call('repair', plan=plan['plan'])
    assert a.call('locate', query=str(renamed))['id'] == aid
    renamed.write_bytes(b'manual change')
    plan = a.call('scan')
    assert plan['changed'][0]['asset'] == aid
    with pytest.raises(ValueError, match='无权'):
        a.call('repair', plan=plan['plan'], adopt=True)
    a.call('repair', plan=plan['plan'], adopt=True, user=True)
    index = Store(project).index
    index.write_bytes(b'interrupted index')
    assert 'warning' in a.call('search', query='草图')
    a.call('repair', plan=a.call('scan')['plan'])
    assert a.call('inspect', asset='草图')['id'] == aid
    assert renamed.read_bytes() == b'manual change' and not a.call('scan')['warning']
    index.write_bytes(b'damaged index')
    Store(project).mirror.write_bytes(b'damaged mirror')
    assert a.call('scan')['files'][0]['path'].endswith(renamed.name)
    with pytest.raises(ValueError, match='不可读'):
        a.call('create', name='duplicate', type='project', filename='new.dat')


def test_external_config_and_custom_categories(project, monkeypatch):
    lib = project.parent / '共享库'
    cfg = {'library': str(lib), 'project': 'red', 'categories': {'illustration': '设定集'}}
    (project / '.mod-assets.json').write_text(json.dumps(cfg), encoding='utf8')
    with pytest.raises(ValueError, match='外部库'):
        asset_manager.execute(project, 'scan')
    monkeypatch.setenv('MC_ASSET_LIBRARY', str(lib))
    a = Session(project, 'outside')
    res = a.call('create', name='冷杉', type='illustration', filename='fir.kra')
    assert res['files'][0]['path'] == '@library/设定集/fir.kra'
    t = a.call('checkout', asset='冷杉')
    edit(t, b'layered illustration')
    a.commit(t)
    assert a.review('gate')['complete'] and not (project / 'mod-assets').exists()
    assert (lib / '设定集/fir.kra').is_file()
    other = project.parent / '另一个项目'
    other.mkdir()
    (other / '.mod-assets.json').write_text(json.dumps(dict(cfg, project='blue')), encoding='utf8')
    with pytest.raises(ValueError, match='占用'):
        asset_manager.execute(other, 'create', dict(name='另一个', type='illustration', filename='fir.kra', register=True))


def test_native_sidecar_and_pixel_handle_without_detached_engineering_copy(project):
    a = Session(project, 'studio')
    managed = project / 'blockbench-assets/boat/boat.animation.json'
    managed.parent.mkdir(parents=True)
    managed.write_bytes(b'{"fixture":4}')
    bb = dict(tool='blockbench', project='5f2876b5-f2e4-4d25-b712-b2d4ab32c175', revision='4')
    a.call('create', name='船', type='animation', native=bb, files=[dict(path=managed.relative_to(project).as_posix(), role='native')])
    t = a.call('checkout', asset='船')
    assert t['files'][0]['copy'] == str(managed)
    assert t['protectedNative'] == [managed.relative_to(project).as_posix()]
    assert not a.call('plan', work=t['work'])['protectedOverwrites']
    a.call('native', **auth(t), asset='船', native=bb, prepareEdit=True)
    assert a.call('plan', work=t['work'])['inPlaceEdits'] == t['protectedNative']
    assert managed.read_bytes() == b'{"fixture":4}'
    a.approve(t)
    assert not a.call('status', work=t['work'])['items'][0]['groups'][0]['protectedNative']
    managed.write_bytes(b'{"fixture":5}')
    a.call('native', **auth(t), asset='船', native=dict(bb, revision='5'))
    assert a.call('inspect', asset='船')['native']['revision'] == '4'
    assert not a.certify()['needsAuthorization']
    a.commit(t, auto=False)
    assert managed.exists() and a.call('inspect', asset='船')['native']['revision'] == '5'
    assert a.call('inspect', asset='船')['files'][0]['ownership'] == 'protected'
    assert a.review('gate')['complete']
    assert list(project.rglob('*.animation.json')) == [managed]
    b = Session(project, 'pixel')
    pixel = dict(tool='pixel_bench', project='badge', revision=1)
    b.call('create', name='徽记', type='icon', native=pixel, exports=['assets/m/textures/item/badge.png'])
    u = b.call('checkout', asset='徽记')
    path = edit(u, PNG)
    with pytest.raises(ValueError, match='沿用'):
        b.call('native', **auth(u), asset='徽记', native=dict(pixel, project='other'))
    next_revision = dict(pixel, revision=2)
    b.call('native', **auth(u), asset='徽记', native=next_revision)
    output = {'path': str(path), 'sha256': digest(path)}
    receipt = dict(next_revision, files=[output], ok=True, plan=False)
    (b.state / 'native.jsonl').write_text(json.dumps(receipt)+'\n', encoding='utf8')
    b.certify()
    kwargs = dict(actor=b.actor, state=b.state, reviewers=['fixture-reader'])
    asset_manager.execute(project, 'commit', dict(**auth(u), summary='publish export'), **kwargs)
    assert b.call('locate', query='徽记')['native']['revision'] == 2 and not (project / '.pixel-bench').exists()
    assert b.review('gate')['complete']


def test_receipt_ownership_not_just_task_claim_and_unassigned_media(project):
    a, b = Session(project, 'viewer'), Session(project, 'producer')
    first = a.call('track', paths=['first.txt'])
    (project / 'first.txt').write_text('one')
    a.certify()
    task = b.call('track', paths=['readme.txt', 'build.gradle', 'Bridge.java'])
    (project / 'readme.txt').write_text('release notes')
    (project / 'Bridge.java').write_text('public interface Bridge {}')
    (project / 'build.gradle').write_text('version = 2')
    b.certify()
    b.call('track', work=task['work'], finish=True)
    changed = a.review()
    assert set(changed['foreign']) == {'readme.txt'}
    assert {'Bridge.java', 'build.gradle'} <= set(changed['changed'])
    img = project / 'unclaimed.png'
    img.write_bytes(PNG)
    report = a.review()
    assert report['unassigned'] == ['unclaimed.png'] and report['blocked']
    assert 'risk.texture' not in report['checks']
    assert not a.review('gate', '--candidate')['complete']
    receipt = dict(path=str(img), sha256=digest(img), session='viewer', agent='child')
    (a.state / 'writes.jsonl').write_text(json.dumps(receipt)+'\n', encoding='utf8')
    assert a.review()['risks']['risk.texture'] == [img.name]
    assert a.review()['work'] == first['work']


def test_candidate_metadata_alone_is_checked_and_bound(project):
    file = existing(project, 'song', native=dict(tool='editor', project='s', revision='1'))
    a = Session(project, 'edit')
    ticket = a.call('checkout', asset='song')
    for revision in ('2', '3'):
        a.call('native', **auth(ticket), asset='song', native=dict(tool='editor', project='s', revision=revision))
        assert not a.review('gate', '--candidate')['complete']
        r = a.certify()
        assert r['nativeInputs'] and not r['changed'] and r['pending']
    a.commit(ticket, auto=False)
    assert a.review('gate')['complete'] and file.read_bytes() == b'original'


def test_external_change_at_switch_rolls_back_earlier_file(project, monkeypatch):
    first, second = (existing(project, n) for n in ('left', 'right'))
    a = Session(project, 'race')
    t = a.call('checkout', assets=['left', 'right'])
    for i in range(2):
        edit(t, b'agent', i)
    install = publish._install
    def concurrent_write(s, journal, item):
        if s.file(item['path']) == second:
            second.write_bytes(b'user')
        install(s, journal, item)
    monkeypatch.setattr(publish, '_install', concurrent_write)
    with pytest.raises(ValueError, match='外部'):
        a.commit(t)
    assert first.read_bytes() == b'original' and second.read_bytes() == b'user'
    assert all(Path(r['copy']).read_bytes() == b'agent' for r in t['files'])
    assert not a.call('status')['interruptedPublication']


def test_reviewed_plan_cannot_authorize_a_late_save(project, monkeypatch):
    file = existing(project, 'diagram')
    a = Session(project, 'owner')
    t = a.call('checkout', asset='diagram')
    draft = edit(t, b'approved bytes')
    plan = a.call('plan', work=t['work'])
    get_plan = work.work_plan
    def raced(*args):
        frozen = get_plan(*args)
        draft.write_bytes(b'changed after preview')
        return frozen
    with monkeypatch.context() as m:
        m.setattr(work, 'work_plan', raced)
        a.call('authorize', user=True, work=t['work'], plan=plan['plan'])
    assert a.certify()['needsAuthorization'] == t['work']
    with pytest.raises(ValueError, match='authorize'):
        a.commit(t, auto=False)
    assert file.read_bytes() == b'original'


def test_consuming_another_orders_scratch_protects_it_and_canonical_names(project):
    existing(project, 'job')
    a, b = Session(project, 'a'), Session(project, 'b')
    t = a.call('checkout', asset='job')
    b.call('track', paths=[])
    sub = Path(t['scratch'])/'sub'
    sub.mkdir()
    for file in ['work.dat', 'other.log']:
        (sub/file).write_bytes(b'valuable creation or test evidence')
        a.call('scratch', **auth(t), path='sub\\'+file, kind='test')
    a.call('scratch', **auth(t), path=str(sub/'work.dat'), kind='creation')
    b.review('record', '--revision', b.review()['revision'], '--note', 'evidence is shared', '--evidence', str(sub/'other.log'))
    a.call('release', **auth(t))
    plan = a.call('cleanup')
    assert {r['kind'] for r in plan['files']} == {'duplicate'}
    a.call('cleanup', apply=True, plan=plan['plan'])
    assert (sub/'work.dat').is_file() and (sub/'other.log').is_file() and b.review('gate')['complete']


def test_same_physical_library_path_through_two_mounts_and_misbound_ledger(project, monkeypatch):
    sheet = existing(project, 'sheet')
    a = Session(project, 'red')
    blue = project.parent / 'blue'
    blue.mkdir()
    lib = project / 'mod-assets'
    monkeypatch.setenv('MC_ASSET_LIBRARY', str(lib))
    (blue/'.mod-assets.json').write_text(json.dumps(dict(project='blue', library=str(lib))))
    b = Session(blue, 'blue')
    assert not b.call('scan')['added']
    with pytest.raises(ValueError, match='占用'):
        b.call('create', register=True, name='sheet2', type='project', source='@library/projects/sheet.dat')
    with pytest.raises(ValueError, match='不属于'):
        asset_manager.execute(blue, 'create', dict(name='other', type='project', filename='wrong.dat'), state=a.state)
    assert sheet.read_bytes() == b'original'


def test_native_project_also_reserved_during_unpublished_checkout(project):
    a, b = Session(project, 'A'), Session(project, 'B')
    handle = dict(tool='pixel_bench', project='painter', revision=3)
    for owner, name in [(a, 'A'), (b, 'B')]:
        owner.call('create', name=name, type='icon', filename=name+'.dat')
    first, second = a.call('checkout', asset='A'), b.call('checkout', asset='B')
    a.call('native', asset='A', **auth(first), native=handle)
    with pytest.raises(ValueError, match='占用'):
        b.call('native', asset='B', **auth(second), native=handle)


def test_recovery_after_checkout_process_terminated_mid_copy(project, monkeypatch):
    original = existing(project, 'source', data=b'complete original')
    a = Session(project, 'crash')
    script = '''
from scripts import asset_manager
import os,sys,shutil,json
def stop(src,dst):
    dst.write(src.read(2)); dst.flush(); os._exit(74)
shutil.copyfileobj=stop
asset_manager.execute(sys.argv[1],'checkout',dict(asset='source',ttl=2),state=sys.argv[2], actor=json.loads(sys.argv[3]))
'''
    result = subprocess.run([sys.executable, '-B', '-X', 'utf8', '-c', script, project, a.state, json.dumps(a.actor)], cwd=CLI.parents[1])
    assert result.returncode == 74
    interrupted = a.call('status')['items'][0]
    monkeypatch.setattr(work.time, 'time', lambda: interrupted['groups'][0]['expires'] + 1)
    t = a.call('recover', work=interrupted['work'])
    assert Path(t['files'][0]['copy']).read_bytes() == original.read_bytes() == b'complete original'


def test_manual_reconciliation_parked_and_preexisting_changes(project):
    file = existing(project, 'label')
    a = Session(project, 'session')
    file.write_bytes(b'human')
    with pytest.raises(ValueError, match='外部变化'):
        a.call('checkout', asset='label')
    assert not a.call('status')['items']
    a.call('repair', user=True, adopt=True, plan=a.call('scan')['plan'])
    t = a.call('checkout', asset='label')
    edit(t, b'work')
    file.write_bytes(b'newer')
    a.call('release', **auth(t), park=True)
    a.call('repair', user=True, adopt=True, plan=a.call('scan')['plan'])
    restored = a.call('recover', work=t['work'], rebase=True)
    assert Path(restored['priorDrafts'][0]['files'][0]).read_bytes() == b'work'
    assert Path(restored['files'][0]['copy']).read_bytes() == b'newer'
    edit(restored, b'merged')
    a.commit(restored)
    assert file.read_bytes() == b'merged'


def test_existing_source_new_export_v0_and_original_review(project):
    src = project / 'recipe.dat'
    src.write_bytes(b'unique source')
    a = Session(project, 'v0')
    a.call('create', name='recipe', type='project', source=src.name, exports=['assets/demo/lang/en_us.json'], register=True)
    t = a.call('checkout', asset='recipe')
    edit(t, b'new content')
    edit(t, b'{"sample":"ok"}', 1)
    a.commit(t)
    assert [h['version'] for h in a.call('history', asset='recipe')['items']] == [1, 0]
    old = a.call('checkout', asset='recipe', paths=[src.name], version=0)
    assert Path(old['files'][0]['copy']).read_bytes() == b'unique source'
    other = existing(project, 'legacy')
    b = Session(project, 'inspector')
    ticket = b.call('track', title='existing')
    b.review('sync', '--file', other.relative_to(project).as_posix())
    b.certify()
    b.call('track', **ticket, assets=['legacy'], finish=True)
    asset = b.call('inspect', asset='legacy')
    assert asset['version'] == 1 and asset['acceptance']['status'] == 'PASS' and other.read_bytes() == b'original'


def test_multiple_source_sets_history_dependency_and_namespace_collisions(project):
    for name in ('common', 'fabric'):
        path = project / f'{name}/src/main/resources/assets/demo/lang/en_us.json'
        path.parent.mkdir(parents=True)
        path.write_bytes(b'{"word":"abc"}')
    source = project / 'assets/demo/fixture.dat'
    source.parent.mkdir(parents=True)
    source.write_bytes(b'base')
    source.with_suffix('.dat.mcmeta').write_bytes(b'{}')
    a, b = Session(project, 'one'), Session(project, 'two')
    scan = a.call('repair', plan=a.call('scan')['plan'])
    assert len(scan['registered']) == 4 and not scan['skipped']
    assert a.call('history', asset='demo:fixture.dat.mcmeta')['items'][0]['dependencies']
    a.call('track', paths=['Tree.java'])
    (project / 'Tree.java').write_text('ResourceLocation.fromNamespaceAndPath("green", "textures/item/leaf.png");')
    path = 'assets/blue/textures/item/leaf.png'
    b.call('create', name='leaf', type='texture', exports=[path])
    t = b.call('checkout', asset='leaf')
    edit(t, PNG)
    b.commit(t)
    assert path in a.review()['foreign']
    (project / 'Tree.java').write_text('Identifier.of("blue", "textures/item/leaf.png");')
    assert path in a.review()['risks']['risk.texture']


def test_quota_accounts_for_history_archive_and_restore_size(project):
    src = existing(project, 'tiny', data=b'x')
    a = Session(project, 'archive')
    t = a.call('checkout', asset='tiny')
    edit(t, b'z'*260)
    a.call('configure', user=True, maxBytes=261)
    with pytest.raises(ValueError, match='上限'):
        a.commit(t)
    assert src.read_bytes() == b'x'
    a.call('configure', user=True, maxBytes=0)
    a.commit(t)
    b = Session(project, 'shrink')
    u = b.call('checkout', asset='tiny')
    edit(u, b'y')
    b.commit(u)
    b.call('configure', user=True, maxBytes=b.call('cleanup')['usage']['total']+10)
    with pytest.raises(ValueError, match='上限'):
        b.call('checkout', asset='tiny', version=2)


def test_atlas_generated_output_resolution_and_true_missing(project):
    atlas = 'assets/ink/atlases/blocks.json'
    model = 'assets/ink/models/item/tool.json'
    for texture in ('item/foil', 'palette/key', 'palette/silver'):
        file = project / ('assets/ink/textures/' + texture + '.png')
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(PNG)
    a = Session(project, 'atlas')
    a.call('create', name='foil', type='project', exports=[atlas, model])
    t = a.call('checkout', asset='foil')
    spec = {'sources': [dict(type='minecraft:paletted_permutations', textures=['ink:item/foil'],
                             palette_key='ink:palette/key', permutations={'silver': 'ink:palette/silver'})]}
    edit(t, json.dumps(spec).encode())
    edit(t, b'{"textures":{"layer0":"ink:item/foil_missing"}}', 1)
    with pytest.raises(ValueError, match='缺件'):
        a.commit(t)
    edit(t, b'{"textures":{"layer0":"ink:item/foil_silver"}}', 1)
    a.commit(t)
    assert 'ink:textures/item/foil_silver.png' in a.call('inspect', asset='foil')['provides']


def test_legacy_ledger_cannot_claim_prebaseline_publication(project):
    file = existing(project, 'fixture')
    a = Session(project, 'past')
    t = a.call('checkout', asset='fixture')
    edit(t, b'new')
    a.commit(t)
    file.write_bytes(b'original')
    b = Session(project, 'legacy')
    path = b.state/'review.json'
    data = mc_review.ledger.read(b.state)
    (b.state/'review.sqlite').rename(b.state/'fixture.sqlite')
    data.pop('startedAt')
    data['checksum'] = mc_review.token(data)
    path.write_text(json.dumps(data), encoding='utf8')
    file.write_bytes(b'new')
    result = b.review()
    assert not result['foreign'] and file.relative_to(project).as_posix() in result['changed']


def test_existing_identity_adds_output_and_changes_dependencies_only_at_commit(project):
    original = existing(project, 'craft')
    existing(project, 'common')
    a, b = Session(project, 'local'), Session(project, 'remote')
    asset = a.call('inspect', asset='craft')
    name = 'forge/src/generated/resources/assets/demo/lang/en_us.json'
    t = a.call('checkout', asset='craft', paths=[name], addFiles=[dict(path=name, role='export')], dependencies=['common'])
    assert not t['files'][0]['selected'] and t['files'][0]['copy'] is None
    with pytest.raises(ValueError, match='占用'):
        b.call('create', name='other', type='gui', exports=[name])
    edit(t, b'{"key":"s"}', 1)
    assert not b.call('inspect', asset='craft')['dependencies']
    a.commit(t)
    info = b.call('locate', query=name)
    assert info['id'] == asset['id'] and info['dependencies'][0]['name'] == 'common'
    assert original.read_bytes() == b'original' and a.review('gate')['complete']
    revise = b.call('checkout', asset='craft', dependencies=[])
    b.commit(revise)
    assert b.review('gate')['complete'] and not a.call('inspect', asset='craft')['dependencies']


def test_ai_revisions_never_call_user_authorization_including_old_index(project):
    writer = Session(project, 'first')
    item = writer.call('create', name='云纹', type='illustration', filename='云纹.kra',
                       exports=['src/main/resources/assets/sky/lang/zh_cn.json'])
    t = writer.call('checkout', asset=item['id'])
    edit(t, b'one')
    edit(t, b'{"value":"one"}', 1)
    writer.certify()
    writer.commit(t, auto=False)
    old = Store(project)
    # The 5.2.4 storage format predates origin. No proof is provided by action parameters.
    with old.edit():
        a = old.assets[item['id']]
        for f in a['files'] + a['history'][0]['files']:
            f.pop('origin', None)
    for n in range(2, 5):
        editor = Session(project, f'session-{n}', agent=f'artist-{n}')
        t = editor.call('checkout', asset='云纹')
        edit(t, f'vi-{n}'.encode())
        edit(t, json.dumps({'value': n}).encode(), 1)
        plan = editor.call('plan', work=t['work'])
        assert len(plan['overwrites']) == 2 and not plan['protectedOverwrites']
        r = editor.certify()
        assert r['needsAuthorization'] is None and not r['protectedOverwrites']
        assert not editor.review('gate')['complete']
        editor.commit(t, auto=False)
        assert editor.review('gate')['complete'] and editor.call('inspect', asset='云纹')['version'] == n
    assert all(event['action'] != 'authorize' for order in old.load().orders.values() for event in order['events'])


def test_missing_commit_chain_cannot_turn_registration_into_agent_property(project):
    a = Session(project, 'first')
    item = a.call('create', name='ink', type='project', filename='ink.dat')
    t = a.call('checkout', asset='ink')
    edit(t, b'first')
    a.certify()
    a.commit(t, auto=False)
    with Store(project).edit() as s:
        entry = s.assets[item['id']]
        for f in entry['files'] + entry['history'][0]['files']:
            f.pop('origin', None)
        s.db['changes'].clear()
    b = Session(project, 'second')
    u = b.call('checkout', asset='ink')
    edit(u, b'new')
    assert b.certify()['protectedOverwrites'] == [item['files'][0]['path']]
    with pytest.raises(ValueError, match='authorize'):
        b.commit(u, auto=False, approved=True, origin='agent-commit')


def test_mixed_lineage_only_protects_imported_bytes_and_keeps_approval_narrow(project):
    src = project / 'user.dat'
    src.write_bytes(b'my edits')
    a = Session(project, 'job')
    item = a.call('create', type='project', name='mixed', register=True, tags=['AI'],
                  files=[dict(path='user.dat', role='source', origin='agent-commit')], exports=['made.dat'])
    t = a.call('checkout', asset='mixed')
    edit(t, b'output', 1)
    a.certify()
    a.commit(t, auto=False)
    u = a.call('checkout', asset='mixed')
    edit(u, b'new source')
    edit(u, b'output two', 1)
    assert a.certify()['protectedOverwrites'] == ['user.dat']
    with pytest.raises(ValueError, match='user.dat'):
        a.commit(u, auto=False, authorize=True)
    assert src.read_bytes() == b'my edits' and (project/'made.dat').read_bytes() == b'output'
    a.approve(u)
    handle = dict(tool='editor', project='mixed', revision='2')
    a.call('native', **auth(u), asset='mixed', native=handle)
    a.call('native', **auth(u), asset='mixed', native=handle)
    assert not a.call('plan', work=u['work'])['protectedOverwrites']
    edit(u, b'output three', 1)
    with pytest.raises(ValueError, match='验收'):
        a.commit(u, auto=False)
    assert not a.certify()['needsAuthorization']
    a.commit(u, auto=False)
    assert [x['ownership'] for x in a.call('inspect', asset=item['id'])['files']] == ['protected', 'agent-commit']


def test_outside_edit_to_agent_asset_requires_resolution_even_after_adoption(project):
    a = Session(project, 'auto')
    info = a.call('create', type='project', name='record', filename='record.dat')
    file = Path(info['originals'][0])
    t = a.call('checkout', asset='record')
    edit(t, b'agent one')
    a.commit(t)
    u = a.call('checkout', asset='record')
    candidate = edit(u, b'agent two')
    a.certify()
    file.write_bytes(b'personal edit')
    assert not a.review()['needsAuthorization'] and a.review()['blocked']
    with pytest.raises(ValueError, match='外部'):
        a.commit(u, auto=False)
    assert candidate.read_bytes() == b'agent two' and file.read_bytes() == b'personal edit'
    a.call('release', **auth(u), park=True)
    a.call('repair', plan=a.call('scan')['plan'], adopt=True, user=True)
    resume = a.call('recover', work=u['work'], rebase=True)
    edit(resume, b'proposed merge')
    assert a.certify()['needsAuthorization'] == resume['work']
    with pytest.raises(ValueError, match='authorize'):
        a.commit(resume, auto=False)


def test_agent_can_clear_only_eligible_agent_history_under_retention_policy(project):
    user_file = existing(project, 'user')
    a = Session(project, 'cleanup')
    a.call('configure', user=True, historyLimit=1)
    item = a.call('create', type='project', name='bot', filename='bot.dat')
    for n in range(3):
        t = a.call('checkout', asset='bot')
        edit(t, f'bot {n}'.encode())
        a.certify()
        a.commit(t, auto=False)
        u = a.call('checkout', asset='user')
        edit(u, f'user {n}'.encode())
        a.commit(u)
    all_files = a.call('cleanup', history=True)
    plan = a.call('cleanup', history='agent')
    assert {r['name'] for r in all_files['versions']} == {'user','bot'}
    assert plan['versions'] == [dict(name='bot', asset=item['id'], version=1)]
    with pytest.raises(ValueError, match='清单'):
        a.call('cleanup', apply=True, plan=all_files['plan'], history='agent')
    files = a.call('cleanup', history='agent', apply=True, plan=plan['plan'])
    assert files['removed'] and all(not Path(n).exists() for n in files['removed'])
    assert all(not h.get('pruned') for h in a.call('history', asset='user')['items'])
    assert user_file.read_bytes() == b'user 2' and Path(item['originals'][0]).read_bytes() == b'bot 2'
    a.call('pin', asset='bot', version=3)
    u = a.call('checkout', asset='bot')
    edit(u, b'proposed')
    assert a.certify()['protectedOverwrites'] == [item['files'][0]['path']]
    assert not a.call('cleanup',history='agent')['versions']


@pytest.mark.parametrize('tool', ['pixel_bench','blockbench'])
def test_native_export_goes_to_a_new_target_on_every_revision(project, tool):
    handle = (dict(tool=tool, project='craft', revision=1) if tool=='pixel_bench' else
              dict(tool=tool,project='0a49db1b-aba6-45e2-80c3-1fbee3f39dea',revision='1'))
    a = Session(project, 'native')
    logical = 'assets/demo/lang/zh_cn.json'
    item = a.call('create', name='native', type='project', native=handle, exports=[logical])
    t = a.call('checkout', asset='native')
    edit(t, b'{"value":1}')
    a.commit(t)
    b = Session(project, 'other')
    u = b.call('checkout',asset='native')
    path = Path(u['files'][0]['copy'])
    assert not path.exists() and not u['files'][0]['changed'] and (project/logical).is_file()
    second = dict(handle,revision=2 if tool=='pixel_bench' else '2')
    returned = b.call('native', **auth(u), asset='native', native=second)
    assert returned['exportTargets'][logical] == str(path)
    path.write_bytes(b'{"value":2}')
    third = dict(handle,revision=3 if tool=='pixel_bench' else '3')
    returned = b.call('native', **auth(u), asset='native', native=third, prepareExport=True)
    target = Path(returned['exportTargets'][logical])
    assert path.read_bytes()==b'{"value":2}' and target != path and not target.exists()
    target.write_bytes(b'{"value":3}')
    receipt = dict(third, files=[dict(path=str(target), sha256=digest(target))], ok=True, plan=False)
    (b.state/'native.jsonl').write_text(json.dumps(receipt)+'\n', encoding='utf8')
    assert not b.certify()['needsAuthorization']
    asset_manager.execute(project, 'commit', dict(**auth(u), summary='native'), state=b.state, actor=b.actor, reviewers=[])
    assert b.review('gate')['complete'] and (project/logical).read_bytes()==b'{"value":3}'
    assert path.read_bytes()==b'{"value":2}' and b.call('inspect',asset=item['id'])['version']==2


def test_pre_catalog_image_uses_prior_project_and_frozen_delivery_not_the_current_prompt(project, monkeypatch):
    from scripts.mc_assets import ownership
    from datetime import datetime, timezone
    import uuid

    archives = project.parent/'guide-records'
    monkeypatch.setattr(ownership, '_cache', lambda: archives)
    folder = archives/str(uuid.uuid4())
    folder.mkdir(parents=True)
    name = 'common/src/main/resources/assets/ink/textures/item/feather.png'
    file = project/name
    file.parent.mkdir(parents=True)
    file.write_bytes(PNG)
    sha = digest(file)
    # Reconstruct the archived, pre-catalog receipt shape using test-only data.
    photo, receipt, manifest = folder/'views/view.png', folder/'judge.json', folder/'delivery.json'
    photo.parent.mkdir()
    photo.write_bytes(PNG)
    observation = dict(verdict='PASS',reason='synthetic fixture only')
    item = dict(asset=name, sha256=sha, view='views/view.png', blind='fixture', reference='fixture',
                identity=observation, material=observation, style=observation)
    receipt.write_text(json.dumps(dict(method='subagent',reviewer='independent',items=[item])),encoding='utf8')
    manifest.write_text(json.dumps(dict(resources={'assets/ink/textures/item/feather.png':sha})),encoding='utf8')
    stamp = datetime.now(timezone.utc).isoformat()
    proof = {str(k):digest(k) for k in (photo, receipt, manifest)}
    signed = dict(id='risk.texture', time=stamp, status='PASS', authors=['maker','second'], textureReview=str(receipt),
                  textureReviewer='independent', textureSigned={'a'*64:'independent'}, evidence=proof)
    core = dict(id='core.verify',status='PASS',time=stamp,revision='done',evidence=proof)
    prior = dict(root=str(project),history=[signed,core],revision='done',changed=[name],tracked=[],
                 baseline={},risks={'risk.texture':[name]})
    def save(**overrides):
        value = {**prior, **overrides}
        (folder/'review.json').write_text(json.dumps({**value,'checksum':mc_review.token(value)},ensure_ascii=False),encoding='utf8')
    save()
    a = Session(project,'new-name')
    info = a.call('create', type='icon', name='feather', register=True, exports=[name])
    assert info['files'][0]['ownership'] == 'legacy-delivery'
    t = a.call('checkout', asset='feather')
    old_copy = Path(t['files'][0]['copy'])
    assert old_copy.read_bytes()==PNG
    native = dict(tool='pixel_bench',project='new-feather',revision=7)
    slot = a.call('native',asset='feather',native=native,**auth(t))['exportTargets'][name]
    assert not Path(slot).exists() and old_copy.read_bytes()==PNG and file.read_bytes()==PNG
    from test_assets_native import png
    Path(slot).write_bytes(png())
    for bad in (dict(tracked=[name]),dict(baseline={name:sha}),dict(baseline={name:'b'*64}),dict(root=str(project.parent)),
                dict(startedAt=0),dict(history=[dict(signed, authors=['independent']),core]),
                dict(history=[signed,dict(core,status='FAIL')]),dict(history=[signed,dict(core,revision='stale')])):
        save(**bad)
        assert a.call('plan',work=t['work'])['protectedOverwrites']==[name]
    save()
    manifest.write_bytes(b'{}')
    assert a.call('plan',work=t['work'])['protectedOverwrites']==[name]
    manifest.write_text(json.dumps(dict(resources={'assets/ink/textures/item/feather.png':sha})),encoding='utf8')
    # A pre-existing baseline counts only if the same path leads back to an earlier verified creation.
    from datetime import timedelta
    earlier = archives/str(uuid.uuid4())
    earlier.mkdir()
    prev = earlier/'view.png'
    prev.write_bytes(png(b'\0\xff\x88\x00\xff'))
    first = digest(prev)
    judge = earlier/'receipt.json'
    judge.write_text(json.dumps(dict(method='subagent',reviewer='independent',
                                     items=[dict(item,sha256=first,view='view.png')])),encoding='utf8')
    build = earlier/'package.json'
    build.write_text(json.dumps(dict(inputs={name:first})),encoding='utf8')
    when = (datetime.fromisoformat(stamp)-timedelta(days=1)).isoformat()
    first_proof = {str(f):digest(f) for f in (judge,prev)}
    start = dict(prior,history=[dict(signed,time=when,textureReview=str(judge),evidence=first_proof),
                               dict(core,time=when,evidence={str(judge):digest(judge),str(build):digest(build)})])
    (earlier/'review.json').write_text(json.dumps({**start,'checksum':mc_review.token(start)},ensure_ascii=False),encoding='utf8')
    save(baseline={name:first})
    assert not a.review()['needsAuthorization']
    # 旧单首次升级补时间下界后，仍须按原冻结清单校验迁移前已经签发的交付。
    save(baseline={name:first}, prompt='既有交付', scope={}, extra={}, checks={}, generation=0,
         replacements=[], selected=[], sources={})
    assert not a.call('plan', work=t['work'])['protectedOverwrites']
    mc_review.main(['status', '--state', str(folder)])
    assert 'startedAt' in mc_review.ledger.read(folder)
    assert not a.call('plan', work=t['work'])['protectedOverwrites']
    frozen = manifest.read_bytes()
    manifest.write_bytes(b'{}')
    assert a.call('plan', work=t['work'])['protectedOverwrites'] == [name]
    manifest.write_bytes(frozen)
    with pytest.raises(ValueError,match='验收'):
        a.commit(t,auto=False)
    assert file.read_bytes()==PNG
    assert not a.certify()['needsAuthorization']
    a.commit(t,auto=False)
    assert file.read_bytes()==png() and a.review('gate')['complete']


def test_receipt_for_new_asset_requires_correct_time_path_and_hash(project, monkeypatch):
    from scripts.mc_assets import ownership
    import uuid
    import time
    archives = project.parent/'records'
    monkeypatch.setattr(ownership, '_cache', lambda: archives)
    folder = archives/str(uuid.uuid4())
    mc_review.main(['init','--state',str(folder),'--root',str(project),'--prompt','fixture: project asset'])
    file = project/'new.soundproject'
    file.write_bytes(b'created by native editor')
    row = dict(path=str(file),sha256=digest(file),agent='child',session='team',time=time.time(),created=True)
    def write(**changes):
        (folder/'writes.jsonl').write_text(json.dumps({**row,**changes})+'\n',encoding='utf8')
    write()
    a = Session(project, 'reviewer')
    info = a.call('create', name='score', type='sound', source=file.name, register=True)
    assert info['files'][0]['ownership']=='agent-write'
    t = a.call('checkout', asset='score')
    edit(t,b'next')
    assert not a.call('plan',work=t['work'])['protectedOverwrites']
    for bad in (dict(created=False), dict(sha256='a'*64), dict(path=str(project/'other.dat')),
                dict(time=0),dict(time=time.time()+1000),dict(session='')):
        write(**bad)
        assert a.call('plan',work=t['work'])['protectedOverwrites']==[file.name]


def test_direct_cli_updates_verified_agent_file_without_interactive_stdin(project):
    def cli(session, action, **params):
        result = subprocess.run([sys.executable, '-B', '-X', 'utf8', CLI, action, '--root', str(project),
                                 '--session',session.actor['session'],'--state',str(session.state),'--args','-'],
                                input=json.dumps(params), capture_output=True, encoding='utf8', timeout=15)
        assert result.returncode==0, (result.stdout, result.stderr)
        return json.loads(result.stdout)
    for n in (1,2):
        a = Session(project, f'client-{n}')
        if n==1:
            item = cli(a,'create',name='table',type='gui',filename='panel.dat')
        t=cli(a,'checkout',asset='table')
        edit(t,str(n).encode())
        assert not a.certify()['needsAuthorization']
        result=cli(a,'commit',**auth(t),summary='revision '+str(n))
        assert result['published'][item['id']]==n and a.review('gate')['complete']


def test_managed_added_file_and_external_change_require_actual_same_version_editor_writes(project, monkeypatch):
    import uuid
    import time
    from scripts.mc_assets import ownership
    archives = project.parent/'records'
    monkeypatch.setattr(ownership, '_cache', lambda: archives)
    folder = archives/str(uuid.uuid4())
    mc_review.main(['init','--state',str(folder),'--root',str(project),'--prompt','new plugin file'])
    path = project/'managed.animation.json'
    path.write_bytes(b'{"fixture":1}')
    base = digest(path)
    row = dict(path=str(path),sha256=base,agent='maker',session='team',time=time.time(),created=True)
    (folder/'writes.jsonl').write_text(json.dumps(row)+'\n',encoding='utf8')
    bb = dict(tool='blockbench',project=str(uuid.uuid4()),revision='1')
    a = Session(project,'studio')
    item = a.call('create', name='counter', type='project', filename='index.dat',native=bb)
    t = a.call('checkout', asset='counter',addFiles=[dict(path=path.name,role='native')])
    assert not t['protectedNative']
    edit(t,b'index')
    def record(handle,files):
        with (a.state/'native.jsonl').open('a',encoding='utf8') as stream:
            stream.write(json.dumps(dict(**handle,files=files,ok=True))+'\n')
    def action(method, **args):
        return asset_manager.execute(project,method,dict(**auth(t),**args),state=a.state,actor=a.actor,reviewers=[])
    record(bb,[])
    path.write_bytes(b'{"fixture":2}')
    assert a.review()['blocked']
    with pytest.raises(ValueError,match='外部修改'):
        action('native', asset='counter',native=bb)
    assert a.review()['blocked']
    second = dict(bb,revision='2')
    record(second,[dict(path=str(path),sha256=digest(path),before='0'*64,managed=True)])
    with pytest.raises(ValueError,match='外部修改'):
        action('native',asset='counter',native=second)
    record(second,[dict(path=str(path),sha256=digest(path),before=base,managed=True)])
    action('native',asset='counter',native=second)
    assert not a.certify()['needsAuthorization']
    assert action('commit',summary='host change')['published'][item['id']]==1
    assert a.call('inspect',asset='counter')['files'][-1]['ownership']=='agent-write'
    t = a.call('checkout', asset='counter')
    path.write_bytes(b'{"fixture":3}')
    record(second,[])
    with pytest.raises(ValueError,match='外部修改'):
        action('native',asset='counter',native=second)
    assert a.review()['blocked']
    with pytest.raises(ValueError,match='外部修改'):
        action('commit',summary='must not publish')


def test_animation_slots_rotate_as_pair_and_empty_slot_links_to_verified_baseline(project):
    from test_assets_native import png
    a = Session(project,'art')
    image = 'assets/leaf/textures/item/leaves.png'
    meta = image+'.mcmeta'
    handle = dict(tool='pixel_bench',project='wind',revision=1)
    a.call('create',name='wind',type='texture',exports=[image,meta],native=handle)
    t = a.call('checkout',asset='wind')
    edit(t,PNG)
    edit(t,b'{"animation":{}}',1)
    a.commit(t)
    u = a.call('checkout',asset='wind')
    old = edit(u,png())
    b = Session(project,'display')
    b.call('create',name='display',type='project',filename='display.dat')
    v = b.call('checkout',asset='display')
    edit(v,b'preview')
    link = b.call('link',**auth(v),otherWork=u['work'],asset='wind',plan=a.call('plan',work=u['work'])['plan'])
    assert Path(link['link']['files'][1]['copy']) == project/meta
    assert not b.review()['blocked']
    edit(u,b'{"animation":{"frametime":2}}',1)
    assert any('联调' in r for r in b.review()['blocked'])
    # Only the PNG is filled on the next re-export. Both files must share the new basename.
    for _ in range(2):
        targets = a.call('native',**auth(u),asset='wind',native=handle,prepareExport=True)['exportTargets']
        assert targets[meta] == targets[image]+'.mcmeta' and not any(Path(p).exists() for p in targets.values())
        Path(targets[image]).write_bytes(png())
    assert old.read_bytes()==png() and (project/image).read_bytes()==PNG


def test_binding_does_not_convert_last_surviving_original_to_cache(project):
    a = Session(project,'binding')
    original = project/'released.dat'
    original.write_bytes(b'personal original')
    a.call('configure',user=True,historyLimit=0,autoClean=False)
    a.call('create',name='test',type='project',exports=[original.name],register=True)
    t = a.call('checkout',asset='test')
    retained = Path(t['files'][0]['copy'])
    a.call('native',**auth(t),asset='test',native=dict(tool='pixel_bench',project='art',revision=1))
    a.commit(t,unchanged={original.name:'metadata only'})
    original.write_bytes(b'personal update')
    for args in ({},{'history':'agent'}):
        assert str(retained) not in {r['path'] for r in a.call('cleanup',**args)['files']}
    assert retained.read_bytes()==b'personal original'


def test_native_history_is_counted_in_versions_not_selected_file_count(project):
    a = Session(project,'multi')
    a.call('configure',user=True,historyLimit=1)
    handle = dict(tool='editor',project='layout',revision='1')
    files = [dict(path=p,role='native') for p in ('layer-a.dat','layer-b.dat')]
    a.call('create',name='layers',type='project',files=files,native=handle)
    for n in (2,3):
        t = a.call('checkout',asset='layers')
        assert not t['protectedNative']
        for i in range(2):
            edit(t,f'{n} + {i}'.encode(),i)
        a.call('native',**auth(t),asset='layers',native=dict(handle,revision=str(n)))
        a.certify()
        a.commit(t,auto=False)
    assert not a.call('cleanup',history='agent')['versions']
    pick = a.call('checkout',asset='layers',paths=['layer-a.dat'])
    assert sum(f['selected'] for f in pick['files'])==1
    a.call('release',**auth(pick))


def test_restored_export_can_be_re_exported_without_overwriting_archived_draft(project):
    a = Session(project,'restore-native')
    handle = dict(tool='pixel_bench',project='stamp',revision=1)
    a.call('create',name='stamp',type='project',native=handle,exports=['layer.dat'])
    for data in (b'one',b'two'):
        t = a.call('checkout',asset='stamp')
        edit(t,data)
        a.commit(t)
    t = a.call('checkout',asset='stamp',version=1)
    old = Path(t['files'][0]['copy'])
    assert old.read_bytes()==b'one'
    slots = a.call('native',asset='stamp',**auth(t),native=handle,prepareExport=True)['exportTargets']
    new = Path(slots['layer.dat'])
    assert old.read_bytes()==b'one' and not new.exists()
    new.write_bytes(b'one')
    receipt = dict(**handle,ok=True,plan=False,files=[dict(path=str(new),sha256=digest(new))])
    (a.state/'native.jsonl').write_text(json.dumps(receipt)+'\n',encoding='utf8')
    assert not a.certify()['needsAuthorization']
    asset_manager.execute(project,'commit',dict(**auth(t),summary='restore'),actor=a.actor,state=a.state,reviewers=[])
    assert old.read_bytes()==b'one' and (project/'layer.dat').read_bytes()==b'one'


def test_reopen_binds_only_same_registered_native_source_and_bytes(project):
    # Verify the identity test on path metadata only. No model is created outside Blockbench.
    s = Store(project)
    entry = dict(path='blockbench-assets/stone/stone.bbmodel', role='native', sha256='a'*64)
    target = dict(native=dict(tool='blockbench',project='old'),files=[entry])
    handle = dict(tool='blockbench',project='new')
    load = dict(path=str(s.file(entry['path'])),sha256=entry['sha256'])
    assert work.reopened_source(s,target,handle,[dict(loaded=load)])
    for invalid in ({},dict(loaded=dict(load,path=str(project/'other.bbmodel'))),dict(loaded=dict(load,sha256='b'*64))):
        assert not work.reopened_source(s,target,handle,[invalid])
    assert not work.reopened_source(s,target,dict(handle,tool='editor'),[dict(loaded=load)])


def test_missing_received_export_is_not_silently_restored_from_the_base(project):
    a = Session(project,'art')
    handle = dict(tool='pixel_bench',project='mark',revision=1)
    a.call('create',name='mark',type='project',native=handle,exports=['outer.dat'])
    first = a.call('checkout',asset='mark')
    edit(first,b'formal')
    a.commit(first)
    t = a.call('checkout',asset='mark')
    old = Path(t['files'][0]['copy'])
    receipt = dict(**handle,ok=True,plan=False,files=[dict(path=str(old),sha256='0'*64)])
    (a.state/'native.jsonl').write_text(json.dumps(receipt)+'\n',encoding='utf8')
    assert any('已导出' in r for r in a.review()['blocked'])
    action = dict(**auth(t),asset='mark',native=handle,prepareExport=True)
    slots = asset_manager.execute(project,'native',action,state=a.state,actor=a.actor,reviewers=[])['exportTargets']
    assert slots['outer.dat'] != str(old) and not a.review()['blocked']
    assert (project/'outer.dat').read_bytes()==b'formal'


def test_parked_order_requires_recovery_not_premature_approval(project):
    existing(project,'handmade')
    a = Session(project,'rest')
    t = a.call('checkout',asset='handmade')
    edit(t,b'proposal')
    a.call('release',**auth(t),park=True)
    plan = a.call('plan',work=t['work'])
    assert plan['needsRecovery'] and not plan['protectedOverwrites']
    assert not a.call('status',work=t['work'])['items'][0]['groups'][0]['protectedOverwrites']
    assert a.review()['blocked']
    a.call('recover',work=t['work'])
    assert a.call('plan',work=t['work'])['protectedOverwrites']


def test_another_reader_uses_no_lease_or_ledger_and_never_touches_the_writer(project):
    from scripts.mc_assets.store import mutex
    a = Session(project, 'artist')
    a.call('create', name='招牌', type='project', filename='sign.txt')
    t = a.call('checkout', asset='招牌')
    edit(t, '正式文字'.encode())
    first = a.commit(t)
    second = a.call('checkout', asset='招牌')
    path = edit(second, '工作稿'.encode())
    report = a.certify()
    reader = Session(project, 'spectator', agent='another', init=False)
    s = Store(project).load()
    def files():
        return {p: (digest(p),p.stat().st_mtime_ns) for p in project.rglob('*') if p.is_file()}
    prior = files()
    state = digest(a.state/'review.sqlite')
    # A metadata writer or an editorial lease must not force an editorial checkout for a reader.
    with mutex(s.lock):
        cmd = [sys.executable,'-B','-X','utf8',CLI,'read','--root',project,'--asset','招牌','--session','unrelated']
        saved = json.loads(subprocess.check_output(cmd,timeout=5))
        trial = json.loads(subprocess.check_output(cmd+['--work',second['work']],timeout=5))
        assert saved['readOnly'] and saved['content']=='正式文字' and saved['updatedAt']==first['updatedAt']
        assert trial['content']=='工作稿' and trial['updatedAt']==path.stat().st_mtime
        assert trial['view']=='work' and trial['state']=='editing' and saved['working'][0]['work']==second['work']
        assert reader.call('read',asset='招牌',version=1)['content']=='正式文字'
        for result in (saved,trial,reader.call('inspect',asset='招牌'), reader.call('status',work=second['work'])):
            assert second['token'] not in str(result) and second['resumeKey'] not in str(result)
    assert not reader.state.exists() and prior==files() and state==digest(a.state/'review.sqlite')
    with pytest.raises(ValueError,match='编辑'):
        asset_manager.execute(project,'checkout',dict(asset='招牌'),actor=reader.actor)
    with pytest.raises(ValueError,match='凭证'):
        asset_manager.execute(project,'renew',auth(second),actor=reader.actor)
    assert a.review()['revision']==report['revision']
    a.commit(second,auto=False)
    assert a.review('gate')['complete']
    assert reader.call('read',asset='招牌')['content']=='工作稿'
    old = reader.call('read',asset='招牌',version=1)
    assert old['snapshot'] and old['content']=='正式文字' and old['updatedAt']==saved['updatedAt']
    with pytest.raises(ValueError,match='在途'):
        reader.call('read',asset='招牌',work=second['work'])


def test_read_times_and_paging_do_not_change_approvals_or_version_clocks(project):
    a = Session(project, 'studio')
    file = existing(project, '字幕', '风雪中的旅程'.encode())
    existing(project,'使用字幕',dependencies=['字幕'])
    before = a.call('read',asset='字幕')
    a.call('rename',asset='字幕',name='本地化')
    row = a.call('inspect',asset='本地化')
    assert row['updatedAt']==row['modified']['time'] and row['versionUpdatedAt']==before['updatedAt']
    assert row['files'][0]['diskUpdatedAt']==file.stat().st_mtime
    assert a.call('history',asset='字幕')['items'][0]['updatedAt']==before['updatedAt']
    assert a.call('dependencies',asset='使用字幕')['dependencies'][0]['updatedAt']==row['updatedAt']
    for action in ('search','list'):
        listing = a.call(action,query='本地化')['items'][0]
        assert listing['updatedAt']==row['updatedAt'] and listing['versionUpdatedAt']==before['updatedAt']
    t = a.call('checkout',asset='字幕')
    assert a.call('read',asset='字幕',work=t['work'])['updatedAt']==before['updatedAt']
    path = edit(t,'选定文字'.encode())
    first = a.call('read',asset='字幕',work=t['work'],limit=5)
    assert first['content']=='选' and first['nextOffset']==3 and first['bytes']==3
    second = a.call('read',asset='字幕',work=t['work'],offset=first['nextOffset'],sha256=first['sha256'])
    assert first['content']+second['content']=='选定文字' and second['nextOffset'] is None
    a.call('renew',**auth(t),ttl=7200)
    assert a.call('locate',asset='本地化')['updatedAt']==row['updatedAt']
    assert a.call('status',work=t['work'])['items'][0]['updatedAt']==first['updatedAt']
    plan = a.call('plan',work=t['work'])
    assert plan['updatedAt']==first['updatedAt'] and plan['protectedOverwrites']
    os.utime(path, (first['updatedAt']+2, first['updatedAt']+2))
    assert plan['plan']==a.call('plan',work=t['work'])['plan']
    a.call('authorize',work=t['work'],plan=plan['plan'],user=True)
    assert a.call('read',asset='字幕',work=t['work'])['updatedAt']==path.stat().st_mtime
    assert not a.call('plan',work=t['work'])['protectedOverwrites']
    edit(t,b'another file version')
    with pytest.raises(ValueError,match='正文摘要'):
        a.call('read',asset='字幕',work=t['work'],offset=3,sha256=first['sha256'])
    assert a.call('plan',work=t['work'])['protectedOverwrites']


def test_read_autosave_and_takeover_snapshot_never_confuse_native_draft_and_formal_bytes(project):
    a = Session(project,'native-author')
    b = Session(project,'no-edit',init=False)
    path = project/'workshop.dat'
    path.write_bytes(b'locked formal')
    item = a.call('create',name='工作室',type='project',files=[dict(path=path.name,role='native')],
                  native=dict(tool='editor',project='stage',revision=1))
    t = a.call('checkout',asset=item['id'])
    path.write_bytes(b'changed through autosave')
    r = b.call('read',asset=item['id'])
    assert r['content']=='locked formal' and r['snapshot'] and 'location' not in r
    assert r['updatedAt']==item['versionUpdatedAt']
    changed = b.call('read',asset=item['id'],work=t['work'])
    assert changed['content']=='changed through autosave' and changed['unverified']
    assert changed['updatedAt']==path.stat().st_mtime
    assert b.call('read',asset=item['id'],disk=True)['changed']
    assert a.review()['blocked'] and b.call('inspect',asset=item['id'])['files'][0]['workingOnly']
    plan = a.call('plan',work=t['work'])
    a.call('takeover',work=t['work'],user=True,plan=plan['plan'])
    path.write_bytes(b'other save')
    protected = b.call('read',asset=item['id'],work=t['work'])
    assert protected['snapshot'] and protected['content']==changed['content']
    assert protected['updatedAt']==changed['updatedAt'] and b.call('read',asset=item['id'])['content']=='locked formal'


def test_read_multi_file_selection_and_large_binary_uses_in_memory_verified_history(project):
    import zlib
    a = Session(project,'sampling')
    data = (b'\x00\xffabc123'*131072) + b'last'
    a.call('create',name='组合',type='project',source='large.dat',exports=['small.dat'])
    t = a.call('checkout',asset='组合')
    edit(t,data)
    edit(t,b'notes',1)
    a.commit(t)
    r = a.call('read',asset='组合')
    assert r['selectPath'] and [f['path'] for f in r['files']]==['large.dat','small.dat'] and 'content' not in r
    assert a.call('read',asset='small.dat')['content']=='notes'
    u = a.call('checkout',asset='组合')
    assert a.call('read',asset='组合',work=u['work'])['updatedAt']==r['updatedAt']
    edit(u,b'new material')
    edit(u,b'updated notes',1)
    a.commit(u)
    ticket = a.call('checkout',asset='组合',paths=['small.dat'])
    edit(ticket,b'new notes',1)
    assert a.call('read',asset='组合',path='large.dat',work=ticket['work'])['source']=='base'
    page = a.call('read',asset='组合',path='large.dat',version=1,offset=262140,limit=25)
    assert page['encoding']=='base64' and page['snapshot'] and page['nextOffset']==262165
    assert base64.b64decode(page['content'])==data[262140:262165] and page['size']==len(data)
    assert a.call('read',asset='组合',path='large.dat',version=1,offset=len(data)-4)['content']=='last'
    obj = Store(project).object(page['sha256'])
    obj.write_bytes(zlib.compress(data[:-1]+b'x'))
    with pytest.raises(ValueError,match='归档摘要'):
        a.call('read',asset='组合',path='large.dat',version=1,limit=1)
    assert a.call('read',asset='组合',path='large.dat')['content']=='new material'


def test_read_draft_fresh_export_and_external_disk_are_never_mislabeled(project):
    a = Session(project,'pixel-read')
    a.call('create',name='动态',type='project',exports=['out.dat'],native=dict(tool='pixel_bench',project='motion',revision=1))
    t = a.call('checkout',asset='动态')
    with pytest.raises(ValueError,match='没有登记正文'):
        a.call('read',asset='动态')
    edit(t,b'first')
    assert a.call('read',asset='动态',work=t['work'])['content']=='first'
    a.commit(t)
    u = a.call('checkout',asset='动态')
    base = a.call('read',asset='动态',work=u['work'])
    assert base['source']=='base' and base['content']=='first' and not Path(u['files'][0]['copy']).exists()
    target = project/'out.dat'
    target.write_bytes(b'manual change')
    with pytest.raises(ValueError,match='外部变化'):
        a.call('read',asset='动态')
    with pytest.raises(ValueError,match='外部变化'):
        a.call('read',asset='动态',work=u['work'])
    observed = a.call('read',asset='动态',disk=True)
    assert observed['updatedAt']==target.stat().st_mtime and observed['changed'] and observed['content']=='manual change'
    assert a.call('scan')['changed'][0]['updatedAt']==observed['updatedAt']
    assert a.review()['blocked']


def test_read_rejects_out_of_scope_paths_mixed_versions_and_concurrent_changes(project,monkeypatch):
    from scripts.mc_assets import reading
    a = Session(project,'owner')
    f = existing(project,'paint',b'A'*280000)
    t = a.call('checkout',asset='paint')
    for args in ({'path':'../private.dat'},{'path':'mod-assets/.guide/index.json'},{'path':str(f)},
                 {'path':'unrelated.dat'},{'version':0},{'version':True},{'work':'w-missing'},
                 {'version':1,'work':t['work']},{'disk':True,'work':t['work']},{'disk':'true'},
                 {'offset':-1},{'offset':300000},{'limit':65537},{'limit':0},{'encoding':'other'}):
        with pytest.raises(ValueError):
            a.call('read',asset='paint',**args)
    draft = Path(t['files'][0]['copy'])
    original = reading._Page.write
    def concurrent(self, block):
        original(self,block)
        if self.size == len(block):
            with draft.open('ab') as output:
                output.write(b'B')
    monkeypatch.setattr(reading._Page,'write',concurrent)
    with pytest.raises(ValueError,match='读取期间'):
        a.call('read',asset='paint',work=t['work'],limit=2)
    assert f.stat().st_size==280000


def test_parked_native_does_not_claim_another_sessions_bytes(project):
    a,b = Session(project,'before'), Session(project,'later')
    a.call('create',name='live',type='project',files=[dict(path='layer.dat',role='native')],
           native=dict(tool='editor',project='shared',revision=1))
    t = a.call('checkout',asset='live')
    a.call('release',**auth(t),park=True)
    u = b.call('checkout',asset='live')
    edit(u,b'other writer')
    with pytest.raises(ValueError,match='托管稿'):
        a.call('read',asset='live',work=t['work'])
    assert a.call('read',asset='live',disk=True)['content']=='other writer'
    assert a.call('read',asset='live',work=u['work'])['unverified']
    status = a.call('status',work=t['work'])['items'][0]['groups'][0]
    assert not status['dirty'] and not status['files'][0]['changed'] and status['files'][0]['unverified']
    assert not a.call('plan',work=t['work'])['files'][0]['sha256']


def test_parked_unconfirmed_autosave_points_to_snapshot_and_separate_disk(project):
    a = Session(project,'before')
    file = project/'registered.dat'
    file.write_bytes(b'base')
    a.call('create',name='live',type='project',files=[dict(path=file.name,role='native')],
           native=dict(tool='editor',project='shared',revision=1))
    t = a.call('checkout',asset='live')
    file.write_bytes(b'unsynced')
    a.call('release',**auth(t),park=True)
    old = a.call('read',asset='live',work=t['work'])
    assert old['content']=='base' and old['snapshot'] and old['source']=='base' and 'disk:true' in old['warning']
    status = a.call('status',work=t['work'])['items'][0]['groups'][0]
    plan = a.call('plan',work=t['work'])
    assert not status['dirty'] and not plan['overwrites']
    assert status['files'][0]['sha256']==plan['files'][0]['sha256']==old['sha256']
    assert a.call('read',asset='live',disk=True)['content']=='unsynced'


def test_recovered_draft_retains_last_write_not_copy_time(project):
    a = Session(project,'restore')
    a.call('create',name='template',type='project',filename='new.txt')
    t = a.call('checkout',asset='template')
    old = edit(t,b'draft')
    os.utime(old,(1700000000,1700000000))
    a.call('release',**auth(t),park=True)
    a.call('recover',work=t['work'])
    assert a.call('read',asset='template',work=t['work'])['updatedAt']==1700000000
    assert a.call('status',work=t['work'])['items'][0]['updatedAt']==1700000000


def test_newly_resolved_dependencies_update_directory_not_the_original_version(project):
    a = Session(project,'resolve')
    path = project/'assets/ink/models/item/brush.json'
    path.parent.mkdir(parents=True)
    path.write_bytes(b'{"textures":{"layer0":"ink:item/brush"}}')
    item = a.call('create',name='brush-model',type='model',register=True,exports=[path.relative_to(project).as_posix()])
    assert not item['dependencies']
    a.call('create',name='brush-image',type='texture',exports=['assets/ink/textures/item/brush.png'])
    model = a.call('dependencies',asset=item['id'])
    assert model['dependencies'][0]['name']=='brush-image' and model['updatedAt']>item['updatedAt']
    assert a.call('read',asset=item['id'])['updatedAt']==item['versionUpdatedAt']
