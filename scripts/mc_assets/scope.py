"""Read-only bridge from verified publications and host receipts to Guide review."""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import re

from .store import Store, digest, require, stamp
from .ownership import approval_rows


_LITERAL_PAIR = re.compile(
    r'\b(?:ResourceLocation|Identifier)(?:\s*\.\s*(?:fromNamespaceAndPath|of|tryBuild))?\s*\(\s*'
    r'"([a-z0-9_.-]+)"\s*,\s*"([a-z0-9_./-]+)"\s*\)')


def private_dirs(root):
    s = Store(root)
    # Only a real library owns these locations. Never exempt a generic Temp or user's other files.
    result = {s.meta, s.temp} if s.index.is_file() or s.mirror.is_file() or s.lock.is_file() else set()
    if (root / '.pixel-bench').is_dir():
        result.add(root / '.pixel-bench')
    return result


def _lineage(changes, baseline, files, mine):
    """Require an uninterrupted chain from this exact baseline to the bytes on disk."""
    foreign = {}
    for name, entries in changes.items():
        before, current = baseline.get(name), files.get(name)
        latest = entries[-1]
        if before == current or latest['sha256'] != current:
            continue
        for item in reversed(entries):
            if item['sha256'] != current or item['work'] == mine:
                break
            current = item['before']
            if current == before:
                foreign[name] = {k: latest[k] for k in ('work', 'sha256', 'asset')}
                break
    return foreign


def _public_inputs(s, foreign, consumers):
    # Public API changes, build logic and imports into this delivery need a fresh impact decision.
    for name in list(foreign):
        p = Path(name)
        if p.suffix not in {'.java', '.kt', '.kts', '.gradle', '.ts', '.js', '.py', '.groovy', '.scala'}:
            continue
        path = s.file(name)
        if (not path.is_file() or p.suffix in ('.kts', '.gradle') or path.stat().st_size > 2**21
                or p.stem in consumers or re.search(r'\b(public|protected|interface|abstract|open|export|class|fun)\b',
                                                    path.read_text(encoding='utf-8-sig', errors='replace'))):
            del foreign[name]


def _read_sources(s, files, staged, paths):
    from .native import references
    for name in paths:
        if name == '.mod-assets.json' or Path(name).suffix not in (
                '.java', '.kt', '.scala', '.js', '.ts', '.kts', '.groovy', '.json', '.mcmeta', '.glsl'):
            continue
        if not files.get(name) and name not in staged:
            continue
        if name not in staged and (name.startswith('.pixel-bench/') or
                any((s.root / name).is_relative_to(base) for base in (s.temp, s.meta))):
            continue
        path = Path(staged[name]) if name in staged else s.file(name) if name.startswith('@library/') else s.root / name
        if not path.is_file() or path.stat().st_size > 2**21:
            continue
        text = path.read_text(encoding='utf-8-sig', errors='replace')
        yield name, text, set(references(path, name))


def review_scope(root, folder, work, baseline, files, tracked, joint, *, since=None):
    s = Store(root).load()
    from .storage import receipts
    from .catalog import AssetLinks, active, groups, providers, refresh_links
    from .work import candidate_file, file_rows, linked_order, order_for, staged
    owned, targets = set(), set()
    for row in receipts(folder, 'writes.jsonl'):
        path = Path(row['path'])
        if path.is_absolute() and path.is_relative_to(root) and not any(path.is_relative_to(d) for d in (s.temp, s.meta)):
            name = path.relative_to(root).as_posix()
            if name in files or name in baseline:
                owned.add(name)
    scope = dict(work=work, staged={}, owned=[], foreign={}, affected={}, blocked=[], pending=[], pendingAssets={}, hidden={}, external={},
                 managed=bool(s.orders or s.assets), library=None if s.library.is_relative_to(root) else str(s.library))
    if not scope['managed']:
        require(not work, '工作单不存在，检查资产库及恢复记录')
        scope['owned'] = sorted(owned)
        return scope

    linked = linked_order(s, folder)
    order = order_for(s, work) if work else linked
    require(not linked or order is linked, '不能切换本轮已关联的工作单')
    if order:
        work = scope['work'] = order['id']
        scope['nativeInputs'] = dict(order.get('nativeInputs', {}))
        scope['trial'] = order.get('trialInputs', {})
    blocked = scope['blocked']
    if s.pending.exists():
        blocked.append('发现未恢复的多文件发布，请先 asset_manager recover')
    if s.warning:
        blocked.append(s.warning)
    external = {f['path']: f['sha256'] for a in s.assets.values() for f in a['files']
                if f['path'].startswith('@library/') and f['sha256']}
    if external:
        scope['external'] = external
        files.update({n: digest(s.file(n)) for n in external})
    changes = defaultdict(list)
    for receipt in s.db['changes']:
        path = receipt['path']
        if since is not None and receipt['time'] >= since:
            changes[path].append(receipt)
        if receipt['work'] == work:
            owned.add(path)
            if receipt['asset'] in s.assets:
                targets.add(receipt['asset'])
    if order:
        owned.update(order['tracks'])
        exported = {Path(item['path']) for r in receipts(folder, 'native.jsonl') for item in r.get('files', [])}
        for link in order['links']:
            for item in link['files']:
                if digest(Path(item['copy'])) != item['sha256'] or (item.get('slot') and Path(item['slot']).exists()):
                    blocked.append('临时联调版本已变：' + item['path'])
                targets.add(link['asset'])
    remapped = False
    for owner, g in groups(s):
        if g['state'] in ('released', 'committed'):
            continue
        mine = owner is order
        initial_pending = len(scope['pending'])
        if mine:
            targets.update(g['targets'])
            if not active(g) or g['state'] == 'preparing':
                blocked.append('本单存在未恢复的工作稿：' + g['id'])
            else:
                rows = file_rows(s, g)
                manual = approval_rows(s, g, rows)
                if manual:
                    scope['needsAuthorization'] = work
                    scope['textureApproval'] = scope.get('textureApproval', True) and g.get('textureApproval', False)
                    scope.setdefault('protectedOverwrites', []).extend(r['path'] for r in manual)
        for aid, target in g['targets'].items():
            first_pending = len(scope['pending'])
            new_handle = mine and target.get('native') != s.assets[aid].get('native')
            if mine and (target['explicit'] != s.assets[aid]['explicit'] or any(f.get('added') for f in target['files'])):
                scope['pending'].append('mapping:' + aid)
                # Project candidate relationships in memory; all other readers still see the published graph.
                s.assets[aid] = {**s.assets[aid], 'explicit': target['explicit'], 'files': target['files']}
                remapped = True
            if new_handle:
                scope['nativeInputs'].update({f['path']: stamp(target['native']) for f in target['files']})
                scope['pending'].append('native:' + aid)
            for f in target['files']:
                name = f['path']
                if not mine:
                    if (f['role'] == 'native' and f.get('observed') and f['observed'] == files.get(name)
                            and s.assets[aid]['version'] == target['version']):
                        scope['hidden'][name] = f['sha256']
                    continue
                if not f['selected']:
                    continue
                candidate = candidate_file(s, f)
                if f.get('fresh') and candidate != staged(s, f) and staged(s, f) in exported:
                    blocked.append('已导出的工作稿缺失，请核对：' + name)
                sha = digest(candidate)
                if not sha or f['sha256'] != sha:
                    scope['staged'][name] = str(candidate)
                    scope['pending'].append(name)
                if digest(s.file(name)) != f.get('observed', f['sha256']):
                    blocked.append('正式文件有外部修改：' + name)
            for name in scope['pending'][first_pending:]:
                scope['pendingAssets'][name] = aid
        if mine and active(g) and initial_pending == len(scope['pending']):
            scope['pending'].append('release:' + g['id'])
    if remapped:
        refresh_links(s)
    own_paths = owned | set(tracked) | set(scope['staged'])
    # 正式提交后的文件不能因“本轮新建、基线里也没有”而从缺件清单消失。
    scope['missingPublished'] = [f['path'] for aid in targets for f in s.assets[aid]['files']
                                 if f['path'] in owned and f['sha256'] and f['path'] not in scope['staged']
                                 and not files.get(f['path']) and not s.file(f['path']).is_file()]
    foreign = _lineage(changes, baseline, files, work)
    sources = {name for name in baseline.keys() | files.keys() if baseline.get(name) != files.get(name)} - foreign.keys()
    paths = {i: [f['path'] for f in a['files']] for i, a in s.assets.items()}
    # 只用实际登记的类型；物品目录也可能包含模型展开图或覆盖层。
    scope['icons'] = {name for aid, a in s.assets.items() if a['type'] == 'icon' and not a.get('typeInferred')
                      for name in paths[aid]}
    pertinent = own_paths | scope.get('nativeInputs', {}).keys() | scope.get('trial', {}).keys()
    targets.update(i for i, names in paths.items() if pertinent.intersection(names))
    # References in an unregistered consumer are still real. Confirm whole IDs or paths, not names.
    related = defaultdict(set)
    consumers = set()
    if sources or own_paths:
        lookup = None
        for name, text, refs in _read_sources(s, files, scope['staged'], sources | own_paths):
            if lookup is None:
                lookup = providers(s.assets, paths=True)
            consumers.update(re.findall(r'\b\w+\b', text))
            text = _LITERAL_PAIR.sub(r'"\1:\2"', text)
            tokens = set(re.findall(r'(?<![\w./:-])(?:[a-z0-9_.-]+:)?[a-z0-9_.-]+(?:/[a-z0-9_.-]+)*(?![\w./:-])', text))
            for aid in {i for ref in refs | tokens for i in lookup.get(ref, ())}:
                related[name].update(paths[aid])
                targets.add(aid)
    # 原图只取同件画源和上游依赖；消费者与下游变更由集成项双向追踪。
    scope['artInputs'] = {}
    links = AssetLinks(s.assets)
    for aid in targets:
        upstream = links.reachable([aid]) - {aid}
        inputs = [f['path'] for f in s.assets[aid]['files'] if f['role'] in ('source', 'native')]
        inputs.extend(name for dep in sorted(upstream) for name in paths[dep])
        for name in paths[aid]:
            scope['artInputs'][name] = inputs
        for dep in (upstream | links.reachable([aid], reverse=True)) - {aid}:
            for name in paths[aid]:
                related[name].update(paths[dep])
    _public_inputs(s, foreign, consumers)
    # Unclaimed media is an attribution question first. Do not assign a blind review by coincidence.
    if work and not joint:
        known = {name for aid in targets for name in paths[aid]}
        media = {'.png', '.gif', '.webp', '.bmp', '.jpg', '.jpeg', '.ogg', '.wav', '.flac', '.bbmodel', '.mp3'}
        scope['unassigned'] = sorted(name for name in sources - own_paths - known - scope['hidden'].keys()
                                     if Path(name).suffix.lower() in media or name.endswith(('.geo.json', '.animation.json')))
    scope.update(owned=sorted(owned), foreign=foreign, affected={k: sorted(v) for k, v in related.items()})
    return scope
