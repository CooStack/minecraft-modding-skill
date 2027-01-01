"""Asset identities and file ownership. Discovery never moves or edits originals."""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import re
import time

from .native import discover, normalize_native, provides, references, resource_id
from .ownership import governed, origin
from .store import checked, digest, key, relative, require, safe_name, stamp, unique


FOLDERS = {'icon': 'icons', 'texture': 'textures', 'model': 'models', 'animation': 'animations',
           'gui': 'gui', 'sound': 'sounds', 'vfx': 'vfx', 'reference': 'references',
           'project': 'projects', 'evidence': 'evidence', 'delivery': 'deliveries'}
ROLES = {'source', 'export', 'native', 'preview', 'evidence'}


def strings(values):
    require(isinstance(values, list), '请传字符串数组')
    return list(dict.fromkeys(safe_name(v) for v in values))


def names(asset):
    return {key(n) for n in [asset['name'], asset.get('nameEn'), *asset['aliases']] if n}


def identity(asset):
    return {asset['resourceId'], *asset.get('provides', ()), *(resource_id(f['path']) for f in asset['files'])} - {''}


def match_values(s, a):
    values = names(a) | {key(a['id']), *(key(r) for r in identity(a))}
    for item in a['files']:
        values.update([key(item['path']), key(s.file(item['path']).as_posix())])
    if a.get('native'):
        values.add(key(a['native']['project']))
    return values


def resolve(s, ref):
    require(isinstance(ref, str) and ref.strip(), '请指定资产名、资源 ID 或路径')
    if ref in s.assets:
        return s.assets[ref]
    needle = key(ref.replace('\\', '/'))
    found = [a for a in s.assets.values() if needle in match_values(s, a)]
    require(found, f'索引未命中 {ref}，可用 search、scan 核对原件')
    require(len(found) == 1, '命中多个资产，请按路径或 ID 选择：' + '、'.join(a['name'] for a in found[:12]))
    return found[0]


def groups(s):
    for order in s.orders.values():
        for group in order['groups'].values():
            yield order, group


def active(group):
    return group['state'] in ('editing', 'preparing', 'rework') and group['expires'] > time.time()


def editing(s, aid):
    return [(o, g) for o, g in groups(s) if aid in g['targets'] and g['state'] not in ('committed', 'released')]


def public_lock(order, group):
    status = group['state']
    if status in ('editing', 'preparing', 'rework') and not active(group):
        status = 'expired'
    return dict(work=order['id'], holder=group['holder'], state=status, expires=group['expires'],
                base={aid: t['version'] for aid, t in group['targets'].items()}, epoch=group['epoch'])


def page(items, args):
    start, size = int(args.get('offset', 0)), int(args.get('limit', 30))
    require(start >= 0 and 1 <= size <= 200, 'offset 须非负，limit 为 1–200')
    return dict(items=items[start:start+size], total=len(items),
                nextOffset=start + size if start + size < len(items) else None)


def version_time(asset, version=None):
    """Unix seconds. A lease or a catalog rename is not a new content version."""
    if version is None:
        version = asset['version']
    return next((row['time'] for row in reversed(asset['history']) if row['version'] == version),
                asset['created']['time'] if version == 0 else None)


def asset_times(asset):
    return dict(updatedAt=asset['modified']['time'], versionUpdatedAt=version_time(asset))


def disk_time(path):
    try:
        return path.stat().st_mtime
    except FileNotFoundError:
        return None


def query(s, action, args):
    if action in ('inspect', 'locate', 'dependencies', 'history'):
        a = resolve(s, args.get('asset') or args.get('query'))
        if action == 'history':
            result = page(list(reversed(a['history'])), args)
            result['items'] = [dict(row, updatedAt=row['time']) for row in result['items']]
            return {**result, **asset_times(a), 'name': a['name'], 'id': a['id']}
        def simple(asset):
            return {**{k: asset[k] for k in ('id', 'name', 'version', 'status')}, **asset_times(asset)}
        deps = dict(dependencies=[simple(s.assets[k]) for k in a['dependencies']],
                    referencedBy=[simple(x) for x in s.assets.values() if a['id'] in x['dependencies']])
        if action == 'dependencies':
            return {**simple(a), **deps}
        result = {k: v for k, v in a.items() if k != 'history'}
        result.update(deps, **asset_times(a), working=[public_lock(o, g) for o, g in editing(s, a['id'])])
        result['files'] = [{**f, 'location': str(s.file(f['path'])), 'ownership': governed(s, a['id'], f),
                            'externalChange': digest(s.file(f['path'])) != f['sha256']} for f in a['files']]
        for f in result['files']:
            f['diskUpdatedAt'] = disk_time(Path(f['location']))
            if f['role'] == 'native' and f['externalChange'] and f['sha256'] and s.object(f['sha256']).exists():
                f['workingOnly'] = True
                f['formalVersion'] = a['version']
                f['formalObject'] = f['sha256']
        result['originals'] = [f['location'] for f in result['files'] if f['role'] in ('native', 'source') and not f.get('workingOnly')]
        result['exports'] = [f['location'] for f in result['files'] if f['role'] == 'export']
        if not result['originals'] and not a.get('native'):
            result['sourceNotice'] = '仅登记现有文件，未确认独立可编辑原件'
        result['next'] = 'read'
        return result
    needle = key(args.get('query', '').replace('\\', '/'))
    items = []
    for a in s.assets.values():
        if any(args.get(k) and key(args[k]) != key(a[k]) for k in ('project', 'type', 'namespace')):
            continue
        tags = {key(tag) for tag in a['tags']}
        if args.get('tag') and key(args['tag']) not in tags:
            continue
        if needle and not any(needle in n for n in match_values(s, a) | tags | {key(a['type'])}):
            continue
        locks = [public_lock(o, g) for o, g in editing(s, a['id'])]
        if args.get('status') and args['status'] not in [a['status'], *(g['state'] for g in locks)]:
            continue
        row = {k: a[k] for k in ('id', 'name', 'nameEn', 'type', 'project', 'resourceId', 'version', 'status')}
        items.append({**row, **asset_times(a), 'files': [{'role': f['role'], 'path': f['path']} for f in a['files']],
                      'working': locks})
    items.sort(key=lambda a: (a['type'], key(a['name'])))
    return page(items, args)


class AssetLinks:
    """一份目录投影的依赖关系。正查沿现有边走；只有反查时才构造逆向表。"""

    def __init__(self, assets):
        self.assets = assets
        self.reverse = None

    def reachable(self, roots, *, reverse=False, exclude=()):
        # 同组正在替换的节点不沿旧边继续；其新边由调用方作为起点统一提交。
        seen = set(roots).difference(exclude)
        if not seen:
            return seen
        if reverse and self.reverse is None:
            self.reverse = defaultdict(set)
            for key, asset in self.assets.items():
                for dependency in asset['dependencies']:
                    self.reverse[dependency].add(key)
        todo = list(seen)
        while todo:
            key = todo.pop()
            edges = self.reverse.get(key, ()) if reverse else self.assets[key]['dependencies']
            for target in edges:
                if target not in seen and target not in exclude:
                    seen.add(target)
                    todo.append(target)
        return seen


def graph(s, aid, *, reverse=False):
    return AssetLinks(s.assets).reachable([aid], reverse=reverse) - {aid}


def providers(assets, *, paths=False):
    """保留同一资源的所有提供者。省略命名空间只供源码路径线索查漏，不用于正式引用。"""
    index = defaultdict(set)
    for aid, asset in assets.items():
        for rid in identity(asset):
            index[rid].add(aid)
            if paths and '/' in rid and ':' in rid:
                index[rid.partition(':')[2]].add(aid)
    return index


def dependencies_of(aid, explicit, references, lookup):
    """显式关系与文件引用共同决定直接依赖，取消其中一种不抹去另一种。"""
    inferred = {key for rid in references for key in lookup.get(rid, ())}
    return (set(explicit) | inferred) - {aid}


def refresh_links(s, *, actor=None):
    paths = providers(s.assets)
    affected = set()
    for aid, a in s.assets.items():
        linked = sorted(dependencies_of(aid, a['explicit'], a['references'], paths))
        if linked != a['dependencies']:
            affected.add(aid)
            affected.update(set(linked) ^ set(a['dependencies']))
            a['dependencies'] = linked
    if actor and affected:
        event = s.event(actor, 'dependencies')
        for aid in affected:
            if aid in s.assets:
                s.assets[aid]['modified'] = event


def snapshot(a, event):
    fields = ('version', 'files', 'native', 'dependencies', 'acceptance')
    a['history'].append({**event, **{k: a.get(k) for k in fields}, 'keep': False})
    a['modified'] = event


def check_native(s, aid, handle):
    if not handle:
        return
    handles = [(a['id'], a.get('native')) for a in s.assets.values()]
    handles.extend((other, t['native']) for _, g in groups(s) if g['state'] not in ('committed', 'released')
                   for other, t in g['targets'].items())
    for other, ref in handles:
        if other != aid and ref:
            require(any(ref[k] != handle[k] for k in ('tool', 'project')), '原生工程已被另一资产或工作稿占用')


def check_unique(s, a):
    taken = {key(f['path']) for f in a['files']}
    shared = {key(name) for f in a['files'] if (name := s.library_key(s.db, f['path']))}
    require(len(taken) == len(a['files']), '同组的文件路径重复')
    check_native(s, a['id'], a.get('native'))
    for project, db in s.data['projects'].items():
        def claim(f, db=db, project=project):
            common = s.library_key(db, f['path'])
            return (common and key(common) in shared) or project == s.project and key(f['path']) in taken

        for order in db['orders'].values():
            for g in order['groups'].values():
                if g['state'] not in ('committed', 'released'):
                    for other, t in g['targets'].items():
                        if other != a['id']:
                            require(not any(f.get('added') and claim(f) for f in t['files']), '新路径已被其他工作稿占用')
        for other in db['assets'].values():
            if project == s.project and a['id'] == other['id']:
                continue
            if project == s.project:
                require(not names(a) & names(other), '名称或别名已登记：' + other['name'])
                if a['resourceId'] and a['type'] == other['type'] and a['resourceId'] == other['resourceId']:
                    # Loader-specific overrides are distinct physical locations, never a shared implicit target.
                    require(all(any(f['role'] == 'export' and resource_id(f['path']) == a['resourceId']
                                    for f in entry['files']) for entry in (a, other)),
                            '同类型资源 ID 已登记：' + other['name'])
            for f in other['files']:
                require(not claim(f), '路径已被 ' + other['name'] + ' 占用：' + f['path'])


def file_info(s, entry, *, import_existing=False):
    role, logical = entry['role'], relative(entry['path'])
    require(role in ROLES, '文件职责须为 source、export、native、preview 或 evidence')
    path = s.file(logical)
    require(not path.exists() or import_existing or role == 'native', '目标已存在，先核对并原位登记：' + logical)
    if path.is_relative_to(s.root):
        require(role == 'export' or not (resource_id(logical) or 'resources' in path.relative_to(s.root).parts),
                '运行目录只接收正式 export')
    sha = digest(path)
    return dict(path=logical, role=role, sha256=sha, size=path.stat().st_size if sha else 0)


def register(s, args, actor, *, import_existing=False):
    name = safe_name(args['name'])
    kind = safe_name(args['type'])
    rid = args.get('resourceId', '')
    require(not rid or re.fullmatch('[a-z0-9_.-]+:[a-z0-9_./-]+', rid), '资源 ID 须为 namespace:path')
    entries = list(args.get('files', []))
    if args.get('source'):
        entries.append(dict(role='source', path=args['source']))
    if args.get('filename'):
        directory = s.categories.get(kind, FOLDERS.get(kind, kind))
        source = checked(s.library, relative(directory) + '/' + relative(args['filename']))
        entries.append(dict(role='source', path=s.logical(source)))
    for path in args.get('exports', []):
        entries.append(dict(role='export', path=path))
    files, refs, sprites = [], set(), set()
    for entry in entries:
        f = file_info(s, entry, import_existing=import_existing)
        if f['sha256']:
            refs.update(references(s.file(f['path']), f['path']))
            sprites.update(provides(s.file(f['path']), f['path']))
        files.append(f)
    require(files, '请列出需管理的原件、托管文件或正式导出目标')
    explicit = [resolve(s, dep)['id'] for dep in strings(args.get('dependencies', []))]
    version = int(all(f['sha256'] for f in files))
    event = s.event(actor, 'register' if version else 'create')
    aid = unique('a-')
    a = dict(id=aid, name=name, nameEn=safe_name(args['nameEn']) if args.get('nameEn') else '',
             aliases=strings(args.get('aliases', [])), tags=strings(args.get('tags', [])), type=kind,
             project=s.project, namespace=rid.partition(':')[0] or args.get('namespace', ''), resourceId=rid,
             native=normalize_native(args['native']) if args.get('native') else None, files=files,
             created=event, modified=event, history=[], version=version, status='registered' if version else 'draft',
             explicit=sorted(set(explicit)), dependencies=sorted(set(explicit)), references=sorted(refs), provides=sorted(sprites),
             acceptance={'status': 'unverified'})
    check_unique(s, a)
    s.assets[aid] = a
    if version or any(f['sha256'] for f in files):
        snapshot(a, event)
        if not version:
            a['history'][-1]['files'] = [f for f in files if f['sha256']]
    return a


def reconcile(s):
    """Hash matches are proposals. Only unambiguous moves may be accepted automatically."""
    known, missing, added, changed, conflicts = {}, [], [], [], []
    for db in s.data['projects'].values():
        for a in db['assets'].values():
            for f in a['files']:
                if db is not s.db:
                    if shared := s.library_key(db, f['path']):
                        known[key(s.logical(checked(s.library, shared)))] = f
                    continue
                known[key(f['path'])] = f
                actual = digest(s.file(f['path']))
                if actual != f['sha256']:
                    (changed if actual else missing).append(dict(asset=a['id'], path=f['path'],
                                                                before=f['sha256'], sha256=actual))
    for item in discover(s.root, s.library):
        logical = s.logical(item['path'])
        if key(logical) not in known:
            candidate = dict(item, path=logical, sha256=digest(s.file(logical)))
            added.append(candidate)
            known[key(logical)] = candidate
    moves = []
    for old in list(missing):
        matches = [n for n in added if n['sha256'] == old['before']]
        prior = known[key(old['path'])]
        if (matches and len(matches) == sum(m['before'] == old['before'] for m in missing) == 1
                and prior['role'] == matches[0]['role'] and
                Path(old['path']).suffix.lower() == Path(matches[0]['path']).suffix.lower()):
            moves.append({**old, 'to': matches[0]['path']})
            missing.remove(old)
            added.remove(matches[0])
        elif matches:
            conflicts.append({'path': old['path'], 'candidates': [n['path'] for n in matches]})
    report = dict(added=sorted(added, key=lambda n: n['path']), missing=missing, changed=changed, moves=moves,
                  conflicts=conflicts, warning=s.warning)
    return {**report, 'plan': stamp(report)}


def repair(s, args, actor, report):
    require(args.get('plan') == report['plan'], '先 scan，再提交当前 plan；扫描后文件或索引有变化须重查')
    imported, skipped = [], []
    ambiguous = {path for c in report['conflicts'] for path in c['candidates']}
    by_asset = defaultdict(list)
    for row in report['moves'] + (report['changed'] if args.get('adopt') else []):
        by_asset[row['asset']].append(row)
    for aid, updates in by_asset.items():
        a = s.assets[aid]
        pending = editing(s, aid)
        require(not pending or (args.get('adopt') and not any(active(g) for _, g in pending)),
                '尚有未处理的工作副本，请先保护并挂起：' + a['name'])
        updated = {u['path']: u for u in updates}
        files, refs, sprites = [], set(), set()
        for f in a['files']:
            row = updated.get(f['path'], {})
            logical = row.get('to', f['path'])
            path = s.file(logical)
            sha = digest(path)
            require(sha and sha == (row.get('sha256') or f['sha256']), f'缺件或再次发生外部变更：{path}')
            # Moves retain authorship; adopting an external edit never inherits the old author.
            source = origin(s, a, f) if sha == f['sha256'] else 'protected'
            files.append({**f, 'path': logical, 'sha256': sha, 'size': path.stat().st_size, 'origin': source})
            refs.update(references(path, logical))
            sprites.update(provides(path, logical))
        previous = a['resourceId']
        moved_ids = {resource_id(u['path']): resource_id(u['to']) for u in updates if u.get('to')}
        if previous and moved_ids.get(previous):
            a['resourceId'] = moved_ids[previous]
            a['namespace'] = a['resourceId'].partition(':')[0]
        a.update(files=files, references=sorted(refs), provides=sorted(sprites), version=a['version']+1, status='registered',
                 acceptance={'status': 'unverified'})
        check_unique(s, a)
        snapshot(a, s.event(actor, 'repair', changes=updates))
    for row in report['added']:
        if row['path'] in ambiguous or (args.get('paths') is not None and row['path'] not in args['paths']):
            skipped.append(row['path'])
            continue
        name = Path(row['path']).stem
        if any(key(name) in names(a) for a in s.assets.values()):
            name = row.get('resourceId') or row['path']
            if any(key(name) in names(a) for a in s.assets.values()):
                name = row['path']
        try:
            a = register(s, dict(name=name, type=row['type'], resourceId=row.get('resourceId', ''), files=[row]),
                         actor, import_existing=True)
        except ValueError as exc:
            skipped.append({'path': row['path'], 'reason': str(exc)})
        else:
            require(a['files'][0]['sha256'] == row['sha256'], '扫描后发生变化，请重查')
            # 扫描分类供检索使用，不代表作者确认了交付用途。
            a['typeInferred'] = True
            imported.append(a['id'])
    refresh_links(s, actor=actor)
    for aid in [*imported, *by_asset]:
        a = s.assets[aid]
        if a['history']:
            a['history'][-1]['dependencies'] = a['dependencies']
    return dict(registered=imported, updated=sorted(by_asset), skipped=skipped, missing=report['missing'],
                conflicts=report['conflicts'], external=[] if args.get('adopt') else report['changed'])
