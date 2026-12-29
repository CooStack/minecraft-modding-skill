"""Content-addressed history and exact, version-bound reclamation plans."""
from __future__ import annotations

from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import zlib

from .store import checked, digest, flush_dir, key, relative, require, stamp, unique
from .ownership import AGENT_ORIGINS, origin


def preserve(s, source, sha):
    """Store immutable bytes once, never link a writable original into the object store."""
    obj = s.object(sha)
    if obj.exists():
        unpack(s, sha)
        return
    obj.parent.mkdir(parents=True, exist_ok=True)
    temp = obj.with_name(unique('save-'))
    try:
        h = hashlib.sha256()
        compressor = zlib.compressobj()
        with source.open('rb') as src, temp.open('xb') as dest:
            for block in iter(lambda: src.read(256 * 1024), b''):
                h.update(block)
                dest.write(compressor.compress(block))
            dest.write(compressor.flush())
            dest.flush()
            os.fsync(dest.fileno())
        require(h.hexdigest() == sha, f'保护时内容发生变化：{source}')
        os.replace(temp, obj)
        flush_dir(obj.parent)
    finally:
        temp.unlink(missing_ok=True)


def unpack(s, sha, output=None):
    h = hashlib.sha256()
    reader = zlib.decompressobj()
    with s.object(sha).open('rb') as src:
        for block in iter(lambda: src.read(65536), b''):
            while block:
                buf = reader.decompress(block, 256 * 1024)
                require(not reader.unused_data, '归档尾部异常：' + sha)
                h.update(buf)
                if output is not None:
                    output.write(buf)
                block = reader.unconsumed_tail
    require(reader.eof and h.hexdigest() == sha, '归档摘要异常：' + sha)


def receipts(folder, name):
    if folder:
        path = checked(folder, name)
        if path.is_file():
            for line in path.read_bytes().splitlines():
                if line.strip():
                    yield json.loads(line)


def state_info(root, folder):
    if folder is None:
        return None
    ledger = checked(folder, 'review.json')
    require(ledger.is_file() and not folder.is_relative_to(root), '须先在工程外初始化本轮验收台账')
    report = json.loads(ledger.read_bytes())
    checksum = report.pop('checksum')
    require(hashlib.sha256(json.dumps(report, sort_keys=True).encode()).hexdigest() == checksum and
            Path(report['root']).resolve() == root, '验收台账异常或不属于本项目')
    return report


def proof_paths(s):
    # A test result from one order can be independent evidence for a different order.
    paths = set()
    for db in s.data['projects'].values():
        for order in db['orders'].values():
            paths.update(order.get('evidence', ()))
            for name in order['reviews']:
                folder = Path(name)
                if not (folder / 'review.json').is_file():
                    if 'evidence' not in order:
                        return None
                    continue
                if db is s.db:
                    report = state_info(s.root, folder)
                else:
                    report = json.loads(checked(folder, 'review.json').read_bytes())
                for row in [*report.get('history', []), *report.get('corrections', [])]:
                    paths.update(row.get('evidence', {}))
                for path in report.get('tracked', []):
                    paths.add(str(Path(report['root']) / path))
    return {os.path.normcase(os.path.normpath(p)) for p in paths}


def scratch(s, order, args):
    name = args['path']
    if Path(name).is_absolute():
        name = Path(name).relative_to(s.temp / order['id'] / 'scratch').as_posix()
    logical = order['id'] + '/scratch/' + relative(name)
    path = s.temp_file(logical)
    kind = args['kind']
    require(kind in ('cache', 'preview', 'test', 'evidence', 'creation'), '未知临时产物类别')
    require(path.is_file(), '仅登记本工作单 scratch 目录内现有的文件')
    prior = next((n for n in order['temp'] if key(n) == key(logical)), logical)
    old = order['temp'].get(prior, {})
    require(old.get('kind') not in ('creation', 'evidence'), '已受保护，不得改作缓存')
    if prior != logical:
        require(s.temp_file(prior).samefile(path), '存在另一大小写不同的登记文件')
        del order['temp'][prior]
    order['temp'][logical] = dict(sha256=digest(path), kind=kind)
    return dict(path=str(path), kind=kind)


def reclaimable(s, order, proofs):
    if any(g['state'] not in ('released', 'committed') for g in order['groups'].values()):
        return []
    if any(link['work'] == order['id'] for other in s.orders.values() for link in other.get('links', [])):
        return []
    if proofs is None:
        return []
    rows = []
    for logical, rec in order['temp'].items():
        if rec['kind'] not in ('cache', 'preview', 'test', 'duplicate') or not logical.startswith(order['id'] + '/'):
            continue
        path = s.temp_file(logical)
        if os.path.normcase(str(path)) in proofs or not path.is_file() or digest(path) != rec['sha256']:
            continue
        if rec['kind'] == 'duplicate' and digest(s.file(rec['original'])) != rec['sha256']:
            continue
        rows.append(dict(work=order['id'], path=str(path), kind=rec['kind'], sha256=rec['sha256'],
                         bytes=path.stat().st_size, relative=logical))
    return rows


def recycle(s, items):
    # Only exact paths from a fresh plan are eligible. Never remove a directory tree.
    reclaimed = []
    for row in items:
        order = s.orders[row['work']]
        name = row['relative']
        path = s.temp_file(name)
        require(str(path) == row['path'] and name.startswith(order['id']+'/') and
                digest(path) == row['sha256'], '临时文件已变化，须重新预览')
        if row['kind'] == 'duplicate':
            require(digest(s.file(order['temp'][name]['original'])) == row['sha256'], '原件已变化，保留工作副本')
        path.unlink()
        del order['temp'][name]
        reclaimed.append(str(path))
        for parent in path.parents:
            if parent == s.temp:
                break
            try:
                parent.rmdir()  # empty, owned parents only
            except OSError:
                break
    for oid in {row['work'] for row in items}:
        for path in (s.temp_file(oid + '/scratch'), s.temp_file(oid)):
            if path.is_dir() and not any(path.iterdir()):
                path.rmdir()
    return reclaimed


def storage_plan(s, args):
    by_type, by_version, by_temp = Counter(), {}, Counter()
    keep, candidates, version_targets = set(), {}, []
    agent_only = args.get('history') == 'agent'
    proofs = proof_paths(s)
    evidence_hashes = {sha for db in s.data['projects'].values() for a in db['assets'].values()
                       for h in a['history'] for sha in h.get('acceptance', {}).get('evidence', {}).values()}
    for project, db in s.data['projects'].items():
        in_use = {dep for asset in db['assets'].values() for dep in asset['dependencies']}
        in_use.update(link['asset'] for o in db['orders'].values() for link in o['links'])
        for order in db['orders'].values():
            for group in order['groups'].values():
                if group['state'] not in ('committed', 'released'):
                    in_use.update(group['targets'])
                    in_use.update(group['dependencies'])
        for aid, a in db['assets'].items():
            latest = a['version']
            safe = (project == s.project and aid not in in_use and
                    (not agent_only or proofs is not None and all(f['sha256'] and
                     digest(s.file(f['path'])) == f['sha256'] for f in a['files'])))
            if project == s.project:
                by_type[a['type']] += sum(f['size'] for f in a['files'])
                by_version[aid] = {}
            for row in a['history']:
                number = row['version']
                shas = {f['sha256'] for f in row['files'] if f['sha256'] and not row.get('pruned')}
                if project == s.project:
                    by_version[aid][number] = sum(f['size'] for f in row['files'])
                if (not safe or row.get('keep') or number >= latest - s.policy['historyLimit'] or
                        any(f['role'] == 'evidence' for f in row['files']) or
                        agent_only and (shas & evidence_hashes or
                                        any(origin(s, a, f, number) not in AGENT_ORIGINS for f in row['files']))):
                    keep.update(shas)
                elif args.get('history') and not row.get('pruned'):
                    version_targets.append(dict(asset=aid, name=a['name'], version=number))
                    for sha in shas:
                        candidates.setdefault(sha, []).append([aid, number])
        for order in db['orders'].values():
            for group in order['groups'].values():
                if group['state'] not in ('committed', 'released'):
                    for target in group['targets'].values():
                        keep.update(f['sha256'] for f in target['files'])
                        keep.update(f.get('protected') for f in target['files'])
                        keep.update(f.get('restore') for f in target['files'])
    history, items = [], []
    objects = checked(s.meta, 'objects')
    physical = 0
    if objects.exists():
        for obj in objects.glob('*/*'):
            if len(obj.name) != 64 or s.object(obj.name) != obj or not obj.is_file():
                continue
            physical += obj.stat().st_size
            if obj.name in candidates and obj.name not in keep and proofs is not None and os.path.normcase(str(obj)) not in proofs:
                history.append(dict(path=str(obj), sha256=digest(obj), object=obj.name, bytes=obj.stat().st_size,
                                    versions=candidates[obj.name]))
    for order in s.orders.values():
        folder = s.temp_file(order['id'])
        if folder.exists():
            for base, dirs, paths in os.walk(folder):
                dirs[:] = [n for n in dirs if not (Path(base)/n).is_symlink() and
                           not getattr(Path(base)/n, 'is_junction', lambda: False)()]
                for name in paths:
                    p = Path(base) / name
                    if p.is_file() and not p.is_symlink():
                        by_temp[order['id']] += p.stat().st_size
        if not args.get('work') or args['work'] == order['id']:
            items.extend(reclaimable(s, order, proofs))
    items.sort(key=lambda row: row['path'])
    history.sort(key=lambda row: row['path'])
    plan = dict(files=items, history=history, versions=version_targets, policy=s.policy,
                historyScope='agent' if agent_only else 'all' if args.get('history') else 'none')
    size = sum(by_temp.values()) + sum(by_type.values()) + physical
    return dict(**plan, plan=stamp(plan), bytes=sum(r['bytes'] for r in items + history),
                usage=dict(categories=dict(by_type), versions=by_version, temporary=dict(by_temp),
                           objects=physical, total=size, overLimit=bool(s.policy['maxBytes'] and size > s.policy['maxBytes'])))


def clean(s, args, actor, user):
    require(not (args.get('work') and args.get('history')), '历史回收按工程预览，不能按工作单截取清单')
    plan = storage_plan(s, args)
    if not args.get('apply'):
        return plan
    require(user or args.get('history') in (None, False, 'agent'), '用户历史仅用户可授权回收')
    require(args.get('plan') == plan['plan'], '先核对当前回收清单，提交未变化的 plan')
    removed = recycle(s, plan['files'])
    for item in plan['history']:
        path = s.object(item['object'])
        require(str(path) == item['path'] and digest(path) == item['sha256'], '历史对象已变化')
        path.unlink()
        removed.append(str(path))
    for item in plan['versions']:
        version = next(r for r in s.assets[item['asset']]['history'] if r['version'] == item['version'])
        version['pruned'] = s.event(actor, 'prune', plan=plan['plan'])
    return dict(removed=removed, bytes=plan['bytes'], versions=plan['versions'])
