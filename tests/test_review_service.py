"""验收服务与两个实际调用方的边界；所有项目、证据和写入均为隔离夹具。"""
from collections import Counter
import json
from pathlib import Path

import pytest

from scripts import asset_manager, mc_review as cli, mc_review_service as service
from scripts.mc_assets import ledger
from scripts.mc_review_service import ReviewService, ScopeUpdate


@pytest.fixture
def task(tmp_path, monkeypatch):
    root = tmp_path / '待核工程'
    root.mkdir()
    monkeypatch.setenv('HOME', str(tmp_path))
    monkeypatch.setenv('USERPROFILE', str(tmp_path))
    return root, tmp_path / '本轮'


def result(folder, revision, *rows):
    (folder / 'proof.log').write_text('fixture: compare expected and observed inputs', encoding='utf8')
    core = dict(id='core.verify', status='PASS', note='核对输入与结果', evidence=['proof.log'])
    return dict(revision=revision, results=[core, *rows])


def test_only_advisory_status_reuses_scan_and_legacy_cache_is_optional(task, monkeypatch):
    root, folder = task
    (root / 'product.txt').write_bytes(b'original')
    scanned = []

    def scan(base, tracked, run_dirs, *, private, cache, reuse=False):
        # 用不透明的递增标记模拟任意平台的可复用信息，避免假定文件系统能提供版本号。
        scanned.append((reuse, cache.get('marker')))
        cache['marker'] = len(scanned)
        return service.snapshot(base, tracked, run_dirs, private=private)

    monkeypatch.setattr(cli, 'snapshot', scan)

    def run(action, *args):
        return cli.main([action, '--state', str(folder), *map(str, args)])[0]

    start = run('init', '--root', root, '--prompt', '交付清单', '--file', 'product.txt')
    assert scanned == [(False, None)]  # 已存在的跟踪件可沿用同次基线。
    revision = start['revision']
    assert run('status')['revision'] == revision
    assert run('sync')['revision'] == revision
    accepted = ReviewService(scan=scan).record(folder, result(folder, revision))
    assert accepted['complete'] and 'scanCache' not in accepted
    assert run('gate') == run('gate', '--candidate') == accepted
    assert scanned == [(False, None), (True, 1), (False, 2), (False, 3), (False, 4), (False, 5)]
    original = ledger.read(folder)
    assert original.pop('scanCache') == {'marker': 6}
    assert 'scanCache' not in json.loads((folder / 'review.json').read_bytes())
    legacy = folder.with_name('旧任务')
    legacy.mkdir()
    (legacy / 'review.json').write_text(json.dumps(dict(original, checksum=cli.token(original))), encoding='utf8')
    assert ReviewService(scan=scan).status(legacy) == accepted
    assert scanned[-1] == (True, None)
    migrated = ledger.read(legacy)
    assert migrated.pop('scanCache') == {'marker': 7} and migrated == original
    (root / 'product.txt').write_bytes(b'replaced')
    with pytest.raises(ValueError, match='版本已变'):
        ReviewService(scan=scan).record(folder, result(folder, revision))
    assert ledger.read(folder) == dict(original, scanCache={'marker': 6})
    assert run('gate')['checks']['core.verify']['status'] == 'STALE'


def test_publish_reuses_transactional_service_without_cli(task, monkeypatch):
    root, folder = task
    actor = dict(session='order', agent='lead', task='fixture')
    scans = []

    def scan(*args, **kwargs):
        scans.append(kwargs.get('reuse', False))
        return service.snapshot(*args, **kwargs)

    def call(action, **args):
        return asset_manager.execute(root, action, args, state=folder, actor=actor)

    review = ReviewService(scan=scan)
    review.init(folder, root, ScopeUpdate(prompt='更新原始清单'))
    monkeypatch.setattr(cli, 'main', lambda *_: pytest.fail('发布不能重新进入命令行'))
    monkeypatch.setattr(service, 'ReviewService', lambda: review)
    info = call('create', type='project', name='清单', filename='delivery.dat')
    ticket = call('checkout', asset='清单')
    draft = Path(ticket['files'][0]['copy'])
    draft.write_bytes(b'candidate')
    current = review.status(folder)
    accepted = review.record(folder, result(folder, current['revision']))
    assert accepted['candidateReady'] and not accepted['complete']
    with pytest.raises(ValueError, match='工作区'):
        review.gate(folder, workspace=root / 'other', candidate=True)
    commit = dict(work=ticket['work'], token=ticket['token'], summary='已比对候选内容')
    draft.write_bytes(b'new bytes')
    with pytest.raises(ValueError, match='验收未完成'):
        call('commit', **commit)
    assert not Path(info['originals'][0]).exists()
    draft.write_bytes(b'candidate')
    published = call('commit', **commit)
    assert published['published'] == {info['id']: 1}
    assert Path(info['originals'][0]).read_bytes() == b'candidate'
    assert scans == [False, True, False, False, False]
    assert review.gate(folder)['complete']


def test_rule_documents_shared_only_within_one_refresh(task):
    root, folder = task
    skill = folder.with_name('指导夹具')
    catalog, docs = skill / 'assets/review', skill / 'references'
    catalog.mkdir(parents=True)
    docs.mkdir()
    (catalog / 'art.json').write_text('{}', encoding='utf8')
    groups = {
        'core': dict(guide='references/core.md', checks=dict(verify='核对')),
        'other': dict(guide='references/other.md', checks=dict(specific='无关领域')),
        'risk': dict(guide='references/delivery-review.md#风险', checks=dict(force='动作', texture='盲读')),
        'ingame': dict(guide='references/delivery-review.md#游戏内回归', checks=dict(run='实测', prepare='准备')),
    }
    (catalog / 'game.json').write_text(json.dumps(groups), encoding='utf8')
    names = ['core.md', 'delivery-review.md', 'visual-evidence.md', 'animation-authoring.md', 'texture-review.md']
    for name in names:
        (docs / name).write_text('内容甲', encoding='utf8')
    (docs / 'other.md').write_text('未选中时不读取', encoding='utf8')
    reads = Counter()

    def observe(path):
        reads[path.name] += 1
        return cli.rule_digest(path)

    review = ReviewService(skill_root=skill, read_rule=observe)
    scope = ScopeUpdate(prompt='验收', checks=('risk.force', 'risk.texture'))
    start = review.init(folder, root, scope)
    assert reads == Counter(names)
    review.record(folder, result(folder, start['revision']))
    assert reads == Counter(names * 2)
    (docs / 'visual-evidence.md').write_text('内容乙', encoding='utf8')
    changed = review.status(folder)
    assert reads == Counter(names * 3) and changed['revision'] != start['revision']
    assert changed['checks']['core.verify']['status'] == 'PASS'
    (docs / 'core.md').write_text('内容丙', encoding='utf8')
    updated = review.gate(folder)
    assert reads == Counter(names * 4) and updated['revision'] != changed['revision']
    assert updated['checks']['core.verify']['status'] == 'STALE'
    selected = review.sync(folder, ScopeUpdate(categories=('other',)))
    assert reads == Counter(names * 5 + ['other.md'])
    assert selected['checks']['other.specific']['status'] == 'PENDING'


@pytest.mark.parametrize('key,reason', [('risk.texture', 'textureReview'), ('risk.force', 'motionPlan'),
                                       ('risk.audio', '实际媒体'), ('risk.visual', '实际媒体')])
def test_invalid_specialty_rolls_back_whole_batch_but_blocked_is_recordable(task, key, reason):
    root, folder = task
    review = ReviewService()
    start = review.init(folder, root, ScopeUpdate(prompt='交付', checks=(key,)))
    bad = dict(id=key, status='PASS', note='只有文字', evidence=['proof.log'], expected='A', observed='A')
    with pytest.raises(ValueError, match=reason):
        review.record(folder, result(folder, start['revision'], bad))
    assert ledger.read(folder)['history'] == []
    blocked = dict(id=key, status='BLOCKED', note='待补证')
    saved = review.record(folder, result(folder, start['revision'], blocked))
    assert saved['counts'] == {'PASS': 1, 'BLOCKED': 1}
    assert not review.gate(folder, candidate=True)['complete']


def test_summary_failure_reports_committed_history_without_replay(task, monkeypatch):
    root, folder = task
    review = ReviewService()
    start = review.init(folder, root, ScopeUpdate(prompt='交付'))

    def unavailable(*_):
        raise OSError('fixture: unavailable')

    with monkeypatch.context() as patch:
        patch.setattr(ledger, 'summary', unavailable)
        with pytest.raises(ValueError, match='已提交.*勿重复提交'):
            review.record(folder, result(folder, start['revision']))
    assert review.status(folder)['complete'] and len(ledger.read(folder)['history']) == 1
    assert json.loads((folder / 'review.json').read_bytes())['counts'] == {'PASS': 1}
