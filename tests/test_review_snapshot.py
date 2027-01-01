"""Raw review snapshots, using only projects and links inside the test fixture."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from hashlib import sha256
import json
import mmap
import os

import pytest

from scripts import mc_review_snapshot as scan


def put(root, name, content=b'fixture'):
    path = root / name
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_bytes(content)
    return path


def observe(monkeypatch):
    reads, original = [], scan.digest

    def digest(path):
        reads.append(path)
        return original(path)

    monkeypatch.setattr(scan, 'digest', digest)
    return reads


def test_pruning_depends_on_context_and_tracking_wins(tmp_path, monkeypatch):
    root = tmp_path / '工程'
    kept = {'module/build.gradle.kts', 'tools/build/output', 'module/src/run/logs/result',
            'module/resources/build.gradle', 'module/resources/build/output', 'module/run/config/pack',
            'qa/custom/resourcepacks/a.zip', 'qa/custom/minecraft-tests/logs/fixture', 'qa/custom/options.txt.bak',
            'docs/logs/changelog', 'mod-assets/Temp/other', 'build.gradle'}
    skipped = {'out/obj', 'build/out', 'runs/mine/a', '.gradle/data', '.git/data', 'module/build/artifact.jar',
               'module/run/options.txt', 'module/runs/game/saves/world', 'qa/custom/logs/latest.log',
               'qa/custom/usercache.json', 'private/a', 'private/b'}
    for name in kept | skipped:
        put(root, name)
    reads = observe(monkeypatch)
    tracked = ['build.gradle', 'build.gradle', 'module/build/artifact.jar', 'private/a', 'missing', '@library/demo']
    actual = scan.snapshot(root, tracked, ['qa/custom'], private={root / 'private'})
    assert set(actual) == kept | {'module/build/artifact.jar', 'private/a', 'missing'}
    assert actual['missing'] is None
    assert len(reads) == len(set(reads)) == len(actual) - 1
    assert set(actual.values()) == {sha256(b'fixture').hexdigest(), None}


def test_missing_deleted_and_changed_scope_prune_previous_rows(tmp_path, monkeypatch):
    root = tmp_path / 'root'
    file = put(root, 'old.dat')
    put(root, 'qa/session/options.txt')
    put(root, 'build/explicit')
    put(root, '.pixel-bench/hidden')
    monkeypatch.setattr(scan, '_version', lambda *args: 123)
    cache = {}
    first = scan.snapshot(root, ['build/explicit'], cache=cache)
    assert set(first) == set(cache) == {'old.dat', 'qa/session/options.txt', 'build/explicit'}
    file.rename(root / 'new.dat')
    current = scan.snapshot(root, ['old.dat'], ['qa/session'], cache=cache, reuse=True)
    assert current == {'new.dat': first['old.dat'], 'old.dat': None}
    assert set(cache) == {'new.dat'}
    assert scan.snapshot(root, [], ['qa/session'], cache=cache, reuse=True) == {'new.dat': first['old.dat']}
    with pytest.raises(ValueError, match='找不到工程'):
        scan.snapshot(tmp_path / 'missing', [])
    with pytest.raises(ValueError, match='越出工程'):
        scan.snapshot(root, ['../outside'])


def test_link_boundaries_and_explicit_aliases(tmp_path, monkeypatch):
    root = tmp_path / 'repo'
    target = put(root, 'build/in.dat')
    outsider = put(tmp_path, 'outside/secret')
    try:
        (root / 'in-link').symlink_to(target)
        (root / 'out-link').symlink_to(outsider)
        (root / 'external').symlink_to(outsider.parent, target_is_directory=True)
        (root / 'loop').symlink_to(root, target_is_directory=True)
    except OSError as exc:
        pytest.skip(f'host cannot create symbolic links: {exc}')
    reads = observe(monkeypatch)
    assert scan.snapshot(root, []) == {}
    result = scan.snapshot(root, ['in-link', 'build/in.dat'])
    assert result == dict.fromkeys(['in-link', 'build/in.dat'], sha256(b'fixture').hexdigest())
    assert reads == [target]
    for name in ('out-link', 'external/secret'):
        with pytest.raises(ValueError, match='越出工程'):
            scan.snapshot(root, [name])


def test_directory_replaced_by_link_after_enumeration(tmp_path, monkeypatch):
    root = tmp_path / 'repo'
    child = root / 'child'
    child.mkdir(parents=True)
    outside = put(tmp_path, 'elsewhere/private')
    try:
        link = tmp_path / 'swap'
        link.symlink_to(outside.parent, target_is_directory=True)
    except OSError as exc:
        pytest.skip(f'host cannot create symbolic links: {exc}')
    scandir = os.scandir

    @contextmanager
    def swap_after_listing(folder):
        with scandir(folder) as entries:
            yield entries
        if folder == root:
            child.rename(tmp_path / 'original')
            link.rename(child)

    monkeypatch.setattr(os, 'scandir', swap_after_listing)
    assert scan.snapshot(root, []) == {}


def test_hardlinks_share_one_read_but_both_paths_survive(tmp_path, monkeypatch):
    target = put(tmp_path, 'first')
    try:
        os.link(target, tmp_path / 'second')
    except OSError as exc:
        pytest.skip(f'host cannot create hard links: {exc}')
    reads = observe(monkeypatch)
    result = scan.snapshot(tmp_path, ['second'])
    assert result == dict.fromkeys(['first', 'second'], sha256(b'fixture').hexdigest())
    assert len(reads) == 1


def test_cache_roundtrip_status_only_and_invalid_entries(tmp_path, monkeypatch):
    root = tmp_path / 'project'
    a, b = put(root, 'a'), put(root, 'b')
    versions = {a: 1, b: 1}
    monkeypatch.setattr(scan, '_version', lambda path, _: versions[path])
    reads = observe(monkeypatch)
    cache = {}
    expected = scan.snapshot(root, ['b'], cache=cache)
    assert sorted(reads) == [a, b]
    cache = json.loads(json.dumps(cache))
    row = cache['b']
    reads.clear()
    assert scan.snapshot(root, ['b'], cache=cache, reuse=True) == expected
    assert not reads and cache['b'] is row
    versions[a] += 1
    assert scan.snapshot(root, [], cache=cache, reuse=True) == expected
    assert reads == [a]
    reads.clear()
    cache['b'][-1] = 'broken'
    assert scan.snapshot(root, [], cache=cache, reuse=True) == expected
    assert reads == [b]
    for options in ({'cache': cache}, {'reuse': True}, {}):
        reads.clear()
        cache['a'][-1] = '0' * 64  # a plausible but stale digest must never pass a full scan
        assert scan.snapshot(root, ['a'], **options) == expected
        assert sorted(reads) == [a, b]


def test_same_size_restored_time_and_atomic_replacement(tmp_path):
    root = tmp_path / 'root'
    file = put(root, 'pack.dat', b'A' * (scan._BLOCK + 1))
    stamp, cache = file.stat(), {}
    original = scan.snapshot(root, [], cache=cache)
    for mode, content in [('overwrite', b'B'), ('replace', b'C')]:
        data = content * stamp.st_size
        path = file if mode == 'overwrite' else tmp_path / 'pending'
        path.write_bytes(data)
        os.utime(path, ns=(stamp.st_atime_ns, stamp.st_mtime_ns))
        if mode == 'replace':
            path.replace(file)
        assert file.stat().st_mtime_ns == stamp.st_mtime_ns
        current = scan.snapshot(root, [], cache=cache, reuse=True)
        assert current == {file.name: sha256(data).hexdigest()} and current != original
        original = current


def test_no_reliable_version_falls_back_to_full_reads(tmp_path, monkeypatch):
    file = put(tmp_path, 'large', b'0' * (scan._BLOCK + 1))
    reads = observe(monkeypatch)
    cache = {'large': ['obsolete']}
    if os.name == 'nt':
        monkeypatch.setattr(scan, '_usn', lambda *args: None)
    expected = sha256(file.read_bytes()).hexdigest()
    for _ in range(2):
        assert scan.snapshot(tmp_path, [], cache=cache, reuse=True) == {'large': expected}
        assert cache == {}
    assert reads == [file, file]


@pytest.mark.skipif(os.name != 'nt', reason='Windows file version and sharing modes')
def test_windows_usn_and_active_memory_mapping(tmp_path, monkeypatch):
    file = put(tmp_path, 'large', b'0' * (scan._BLOCK + 1))
    if not scan._usn(file, file.stat().st_ino):
        pytest.skip('volume does not provide USN_RECORD_V2')
    cache = {}
    reads = observe(monkeypatch)
    before = scan.snapshot(tmp_path, [], cache=cache)
    assert scan.snapshot(tmp_path, [], cache=cache, reuse=True) == before
    assert reads == [file]
    with file.open('r+b') as stream:
        mapping = mmap.mmap(stream.fileno(), 0)
    with mapping:
        for byte in b'abc':
            mapping[0] = byte
            mapping.flush()
            assert scan.snapshot(tmp_path, [], cache=cache, reuse=True)['large'] == sha256(mapping).hexdigest()
            assert not cache
    assert len(reads) == 4
    assert scan.snapshot(tmp_path, [], cache=cache, reuse=True) != before
    assert cache


def test_concurrent_ledger_instances_are_disjoint(tmp_path, monkeypatch):
    roots = [tmp_path / name for name in ('left', 'right')]
    for index, root in enumerate(roots):
        put(root, 'asset', bytes([index]))
    monkeypatch.setattr(scan, '_version', lambda *args: 101)
    caches = [{}, {}]

    def verify(i):
        return scan.snapshot(roots[i], [], cache=caches[i], reuse=True)['asset']

    with ThreadPoolExecutor(max_workers=2) as pool:
        first = list(pool.map(verify, (0, 1)))
        before = json.dumps(caches[1])
        put(roots[0], 'asset', b'new')
        second = list(pool.map(verify, (0, 1)))
    assert first[0] != second[0] and first[1] == second[1] and json.dumps(caches[1]) == before
    assert scan.snapshot(roots[1], [], cache=caches[0], reuse=True)['asset'] == first[1]


@pytest.mark.parametrize('fault', ['read', 'walk', 'concurrent'])
def test_failed_scan_preserves_last_complete_cache(tmp_path, monkeypatch, fault):
    file = put(tmp_path, 'nested/item')
    monkeypatch.setattr(scan, '_version', lambda *args: 33)
    cache = {}
    scan.snapshot(tmp_path, [], cache=cache)
    old = json.dumps(cache)
    put(tmp_path, 'new', b'new')
    digest, scandir = scan.digest, os.scandir

    def fail_read(path):
        if path == file and fault == 'read':
            raise PermissionError('read')
        value = digest(path)
        if path == file and fault == 'concurrent':
            file.write_bytes(b'changed while hashing')
        return value

    def fail_walk(folder):
        if folder == file.parent and fault == 'walk':
            raise PermissionError('walk')
        return scandir(folder)

    monkeypatch.setattr(scan, 'digest', fail_read)
    monkeypatch.setattr(os, 'scandir', fail_walk)
    with pytest.raises(ValueError if fault == 'concurrent' else PermissionError):
        scan.snapshot(tmp_path, [], cache=cache)
    assert json.dumps(cache) == old
