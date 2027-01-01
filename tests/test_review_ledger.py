"""从审查与资产入口验证分库存储、旧账升级和事务边界。"""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import json
import sqlite3
import subprocess
import sys

import pytest

from scripts import mc_review as review
from scripts.mc_assets import ledger, storage


def run(folder, action, *args):
    return review.main([action, '--state', str(folder), *map(str, args)])[0]


@pytest.fixture
def task(tmp_path):
    root, folder = tmp_path / '同一工程', tmp_path / '任务 #1'
    root.mkdir()
    (root / 'Code.java').write_text('void work(){ drawIcon(); }', encoding='utf8')
    (root / 'Other.kt').write_text('fun answer() = 42', encoding='utf8')
    report = run(folder, 'init', '--root', root, '--prompt', '交付检查')
    (folder / 'proof.log').write_text('fixture: expected and observed', encoding='utf8')
    return root, folder, report['revision']


def record(folder, revision, note):
    return run(folder, 'record', '--revision', revision, '--note', note, '--evidence', 'proof.log')


@pytest.fixture
def legacy(task):
    root, folder, revision = task
    record(folder, revision, '旧账记录')
    state = ledger.read(folder)
    state['sources'] = {name:review.source_index(root/name) for name in state['baseline']}
    (folder / 'review.sqlite').rename(folder / 'fixture.sqlite')
    (folder / 'review.json').write_text(json.dumps(dict(state, checksum=review.token(state)),
                                                  ensure_ascii=False, indent=2), encoding='utf8')
    return root, folder, state


def test_auto_migration_keeps_history_baseline_and_revision(legacy):
    root, folder, original = legacy
    db, old = folder / 'review.sqlite', folder / 'review.json'
    before = old.read_bytes()
    assert storage.state_info(root, folder)['history'] == original['history']
    with pytest.raises(ValueError, match='工作区'):
        run(folder, 'gate', '--workspace', root / 'other')
    with pytest.raises(ValueError, match='不得覆盖'):
        run(folder, 'init', '--root', root, '--prompt', '覆盖')
    assert not db.exists() and old.read_bytes() == before
    result = run(folder, 'gate', '--workspace', root)
    assert result['complete'] and result['revision'] == original['revision']
    assert db.is_file() and not {'baseline', 'sources', 'history'} & json.loads(old.read_bytes()).keys()
    with ledger.opened(folder) as store:
        state = store.load()
        state['sources'] = {name:state['sources'].get(name) for name in original['sources']}
        assert state == original
    (root/'Code.java').write_text('void work(){}', encoding='utf8')
    assert run(folder, 'gate')['risks']['risk.visual'] == ['Code.java']
    assert storage.state_info(root, folder)['history'] == original['history']


def test_failed_legacy_import_leaves_original_retryable(legacy, monkeypatch):
    _, folder, _ = legacy
    db, old = folder / 'review.sqlite', folder / 'review.json'
    raw = old.read_bytes()
    with monkeypatch.context() as patch:
        patch.setattr(ledger._Sources, 'get', lambda *args: None)
        with pytest.raises(ValueError, match='校验失败'):
            run(folder, 'status')
    assert old.read_bytes() == raw and not db.exists() and not list(folder.glob('review-*.tmp'))
    old.write_bytes(raw.replace('旧账记录'.encode(), b'invalid'))
    with pytest.raises(ValueError, match='台账内容异常'):
        run(folder, 'status')
    assert not db.exists()
    old.write_bytes(raw)
    assert run(folder, 'status')['complete']


def test_noop_and_single_file_index_read(task, monkeypatch):
    root, folder, revision = task
    record(folder, revision, '第一条')
    db, view = folder / 'review.sqlite', folder / 'review.json'
    def snapshot():
        return [(p.stat().st_mtime_ns, review.digest(p)) for p in (db, view)]
    prior = snapshot()
    original = ledger.zlib.decompress
    reads = []
    def observe(data):
        reads.append(data)
        return original(data)
    monkeypatch.setattr(ledger.zlib, 'decompress', observe)
    assert run(folder, 'status')['complete'] and run(folder, 'gate')['complete']
    assert snapshot() == prior and not reads
    record(folder, revision, '第二条')
    assert not reads
    assert [r['note'] for r in ledger.read(folder)['history']] == ['第一条', '第二条']
    (root / 'Other.kt').write_text('fun answer() = 7', encoding='utf8')
    assert run(folder, 'status')['changed'] == ['Other.kt'] and len(reads) == 1
    with pytest.raises(ValueError, match='版本已变'):
        record(folder, revision, '过期')


def test_concurrent_cli_appends_and_same_workspace_isolation(task):
    root, folder, revision = task
    other = folder.with_name('任务二')
    run(other, 'init', '--root', root, '--prompt', '另一次交付')
    prior = review.digest(other/'review.sqlite')
    def append(note):
        subprocess.run([sys.executable, '-B', '-X', 'utf8', review.__file__, 'record', '--state', folder,
                        '--revision', revision, '--note', note, '--evidence', 'proof.log'],
                       check=True, timeout=30, stdout=subprocess.DEVNULL)
    notes = ['检查一', '检查二', '检查三']
    with ThreadPoolExecutor(max_workers=len(notes)) as pool:
        list(pool.map(append, notes))
    assert sorted(r['note'] for r in ledger.read(folder)['history']) == sorted(notes)
    assert not ledger.read(other)['history'] and not run(other, 'gate')['complete']
    assert review.digest(other/'review.sqlite') == prior
    assert run(folder, 'gate')['complete']


def test_append_rollback_and_no_fallback_after_damage(task):
    root, folder, revision = task
    path = folder / 'review.sqlite'
    record(folder, revision, '保留')
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TRIGGER stop BEFORE UPDATE ON review BEGIN SELECT RAISE(ABORT, 'interrupted'); END")
    with pytest.raises(ValueError, match='interrupted'):
        record(folder, revision, '应回滚')
    assert [r['note'] for r in ledger.read(folder)['history']] == ['保留']
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("UPDATE history SET body='{}'")
    for check in [lambda: run(folder, 'gate'), lambda: storage.state_info(root, folder)]:
        with pytest.raises(ValueError, match='台账内容异常'):
            check()
    path.rename(folder / 'damaged.sqlite')
    with pytest.raises(ValueError, match='缺少审查数据库'):
        run(folder, 'status')
    assert not path.exists()


def test_reject_changed_index_and_ledger_copies(task):
    root, folder, revision = task
    for name in ('review.json', 'review.sqlite'):
        (folder/'copy.bin').write_bytes((folder/name).read_bytes())
        for proof in (name, 'copy.bin'):
            with pytest.raises(ValueError, match='自证'):
                run(folder, 'record', '--revision', revision, '--note', '自证', '--evidence', proof)
    with closing(sqlite3.connect(folder/'review.sqlite')) as db, db:
        db.execute("UPDATE sources SET data=x'42' WHERE path='Code.java'")
    (root / 'Code.java').write_text('void work(){}', encoding='utf8')
    with pytest.raises(ValueError, match='索引异常'):
        run(folder, 'gate')


def test_old_or_foreign_ledgers_are_not_results_but_unrelated_sqlite_is(legacy):
    root, folder, _ = legacy
    other = folder.with_name('另一单')
    run(other, 'init', '--root', root, '--prompt', '复查')
    old = other/'previous.log'
    old.write_bytes((folder/'review.json').read_bytes())
    run(folder, 'status')
    copies = [old]
    for name in ('review.sqlite', 'review.json'):
        copy = folder / (name + '.copy')
        copy.write_bytes((folder/name).read_bytes())
        copies.append(copy)
    (root/'Other.kt').write_text('fun answer() = 9', encoding='utf8')
    def submit(task, path):
        row = dict(id='risk.result', status='PASS', evidence=[str(path)], note='fixture', expected='9', observed='9')
        source = task/'results.json'
        source.write_text(json.dumps(dict(revision=run(task, 'status')['revision'], results=[row])), encoding='utf8')
        return run(task, 'record', '--input', source)
    for target in (folder, other):
        for copy in copies:
            with pytest.raises(ValueError, match='自证'):
                submit(target, copy)
    proof = other/'measurements.sqlite'
    with closing(sqlite3.connect(proof)) as db, db:
        db.execute('CREATE TABLE measurements AS SELECT 9 AS observed')
    assert submit(other, proof)['checks']['risk.result']['status'] == 'PASS'


def test_legacy_first_record_after_replace_reports_visible_commit_and_no_replay(task, monkeypatch):
    root, folder, revision = task
    data = ledger.read(folder)
    data['sources'] = {name: review.source_index(root / name) for name in data['baseline']}
    (folder / 'review.sqlite').rename(folder / 'original.sqlite')
    (folder / 'review.json').write_text(json.dumps(dict(data, checksum=review.token(data))), encoding='utf8')

    def fail_flush(path):
        assert path == folder
        raise OSError('fixture: directory flush failed')

    with monkeypatch.context() as patch:
        patch.setattr(ledger, 'flush_dir', fail_flush)
        with pytest.raises(ValueError, match='已可见.*status.*勿重复提交'):
            record(folder, revision, '首次核销')
    assert [r['note'] for r in ledger.read(folder)['history']] == ['首次核销']
    assert run(folder, 'status')['complete'] and len(ledger.read(folder)['history']) == 1
    assert json.loads((folder / 'review.json').read_bytes())['database'] == 'review.sqlite'


def test_foreign_database_prefilter_skips_python_metadata_and_never_grants_authority(task, monkeypatch):
    root, folder, _ = task
    with closing(sqlite3.connect(':memory:')) as db:
        try:
            db.execute("SELECT json_extract('{}', '$.root')")
        except sqlite3.OperationalError:
            pytest.skip('SQLite 未提供 JSON1，保留完整 Python 校验')
    with monkeypatch.context() as patch:
        patch.setattr(ledger.json, 'loads', lambda *_: pytest.fail('无关工作区不应反序列化完整元数据'))
        with pytest.raises(ValueError, match='不属于本项目'):
            ledger.read(folder, root / 'other')
        assert ledger.read(folder, root, legacy_only=True) is None
    with closing(sqlite3.connect(folder / 'review.sqlite')) as db, db:
        db.execute("UPDATE review SET body=json_set(body, '$.root', ?)", (str(root / 'other'),))
    with pytest.raises(ValueError, match='台账内容异常'):
        ledger.read(folder, root / 'other')


def test_project_prefilter_respects_native_case_rules_and_resolved_aliases(tmp_path):
    root, folder = tmp_path / 'Case #100% [项目]', tmp_path / 'ledger'
    root.mkdir()
    run(folder, 'init', '--root', root, '--prompt', '交付')
    alternate = root.with_name(root.name.swapcase())
    if alternate == root:
        assert ledger.read(folder, alternate)['root'] == str(root)
    else:
        with pytest.raises(ValueError, match='不属于本项目'):
            ledger.read(folder, alternate)
    alias = tmp_path / 'alias'
    try:
        alias.symlink_to(root, target_is_directory=True)
    except OSError:
        return  # Windows 上创建链接可能需要专门的权限。
    # 调用方持有已确认的工程根，旧账可能记下的是解析前的别名。
    alias_folder = tmp_path / 'alias-ledger'
    alias_folder.mkdir()
    state = ledger.read(folder)
    state['root'] = str(alias)
    with review.exclusive(alias_folder), ledger.opened(alias_folder, writable=True) as store:
        store.save(state)
    assert ledger.read(alias_folder, root)['root'] == str(alias)


def test_sqlite_without_json1_still_checks_ownership_and_integrity(task):
    root, folder, revision = task

    def read_without_json1(project):
        with ledger.opened(folder) as store:
            store.db.create_function('json_extract', 2, None)
            return store.load(project)

    assert read_without_json1(root)['revision'] == revision
    with pytest.raises(ValueError, match='不属于本项目'):
        read_without_json1(root / 'another')
    with closing(sqlite3.connect(folder / 'review.sqlite')) as db, db:
        db.execute("UPDATE review SET checksum='invalid'")
    with pytest.raises(ValueError, match='台账内容异常'):
        read_without_json1(root)
