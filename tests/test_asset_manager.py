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

    def certify(self):
        report = self.review()
        assert not report['blocked'], report
        proof = self.state / ('proof-' + report['revision'] + '.log')
        proof.write_text('isolated fixture assertion: observed artifact digest ' + str(report['manifest']), encoding='utf8')
        rows = []
        for name, item in report['checks'].items():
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
                receipt = self.state / 'texture.json'
                receipt.write_text(json.dumps(dict(method='subagent', reviewer='fixture-reader', items=items)), encoding='utf8')
                row.update(authors=['fixture-owner'], textureReview=receipt.name)
                row['evidence'].append(receipt.name)
            rows.append(row)
        if rows:
            f = self.state / 'input.json'
            f.write_text(json.dumps(dict(revision=report['revision'], results=rows)), encoding='utf8')
            self.review('record', '--input', str(f))
        result = self.review('gate', '--candidate')
        assert result['complete'], result
        return result

    def approve(self, ticket):
        plan = self.call('plan', work=ticket['work'])
        return self.call('authorize', work=ticket['work'], plan=plan['plan'], user=True)

    def commit(self, ticket, *, auto=True, **kwargs):
        if auto:
            self.certify()
            if self.call('plan', work=ticket['work'])['overwrites']:
                self.approve(ticket)
        return self.call('commit', **auth(ticket), summary='verified fixture change', **kwargs)


def auth(ticket):
    return {k: ticket[k] for k in ('work', 'token')}


def edit(ticket, data, index=0):
    path = Path(ticket['files'][index]['copy'])
    path.write_bytes(data)
    return path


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


def test_create_search_publish_rename_archive_and_restore(project):
    a = Session(project, 'painter')
    output = 'fabric/src/main/resources/assets/tea/lang/zh_cn.json'
    info = a.call('create', type='project', name='铜镜', nameEn='Copper Mirror', tags=['antique'], aliases=['鉴'],
                  filename='mirror.dat', exports=[output], resourceId='tea:mirror')
    assert info['version'] == 0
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
    managed.write_bytes(b'{"fixture":5}')
    a.call('native', **auth(t), asset='船', native=dict(bb, revision='5'))
    assert a.call('inspect', asset='船')['native']['revision'] == '4'
    a.commit(t)
    assert managed.exists() and a.call('inspect', asset='船')['native']['revision'] == '5'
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
    data = json.loads(path.read_bytes())
    data.pop('checksum')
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
