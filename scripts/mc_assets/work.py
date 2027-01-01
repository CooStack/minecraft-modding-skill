"""Work orders outlive sessions. Lease credentials never occur in query results."""
from __future__ import annotations

import os
from pathlib import Path
import secrets
import shutil
import time

from .catalog import (AssetLinks, active, check_native, check_unique, dependencies_of, editing,
                      file_info, page, providers, public_lock, resolve, strings)
from .native import normalize_native
from .ownership import approval_rows, native_locked
from .storage import preserve, receipts, scratch, state_info, unpack
from .store import digest, relative, require, safe_name, stamp, unique


def person(actor):
    return actor['session'], actor['agent']


def order_for(s, ref):
    require(ref in s.orders, '工作单不存在，请用 status 查询')
    return s.orders[ref]


def linked_order(s, folder):
    return next((o for o in s.orders.values() if str(folder) in o['reviews']), None) if folder else None


def attach(s, order, folder):
    if folder and str(folder) not in order['reviews']:
        report = state_info(s.root, folder)
        require(not linked_order(s, folder) and report.get('work') in (None, order['id']), '本台账已关联另一工作单')
        order['reviews'].append(str(folder))


def new_order(s, actor, folder, title):
    oid = unique('w-')
    order = dict(id=oid, title=safe_name(title), owner=dict(actor), groups={}, reviews=[], delegates=[],
                 links=[], temp={}, tracks={}, events=[s.event(actor, 'open')])
    s.orders[oid] = order
    attach(s, order, folder)
    return order


def owned(order, actor, ids=()):
    if person(order['owner']) == person(actor):
        return True
    return any(person(d) == person(actor) and set(ids) <= set(d['assets']) for d in order['delegates'])


def lease(order, actor, token, *, allow_preparing=False):
    require(isinstance(token, str) and token, '缺少编辑凭证')
    group = next((g for g in order['groups'].values() if g.get('key') == stamp(token)), None)
    require(group and active(group) and person(actor) == person(group['holder']) and
            (allow_preparing or group['state'] != 'preparing'), '编辑凭证失效、已过期或不属于当前持有者')
    return group


def deadline(args):
    ttl = args.get('ttl', 3600)
    require(type(ttl) is int and 1 <= ttl <= 86400, 'ttl 为 1–86400 秒，长任务使用 renew')
    return time.time() + ttl


def issue(g, actor, args):
    token, resume = secrets.token_urlsafe(24), secrets.token_urlsafe(24)
    g.update(key=stamp(token), resume=stamp(resume), holder=dict(actor), expires=deadline(args),
             epoch=g.get('epoch', 0)+1, state='preparing')
    g.pop('approved', None)
    g.pop('approvedProtected', None)
    return dict(token=token, resumeKey=resume)


def check_free(s, aids, *, ignore=None):
    for aid in aids:
        for order, g in editing(s, aid):
            require(g is ignore or not active(g), f'{s.assets[aid]["name"]} 正由 {g["holder"]["agent"]} 在 {order["id"]} 编辑')
            if g is not ignore and g['state'] in ('preparing', 'editing', 'rework'):
                # Fence the previous writer permanently, even if the system clock moves backwards.
                g.update(state='interrupted' if g['state'] == 'preparing' else 'expired', key=None, expires=0)


def staged(s, f):
    return s.temp_file(f['copy']) if f.get('copy') else s.file(f['path'])


def candidate_file(s, f):
    """An unfilled native export slot is not a deletion of the last accepted file."""
    path = staged(s, f)
    if f.get('fresh') and f['sha256'] and not path.exists():
        return s.file(f['path'])
    return path


def native_output(handle, item, *, include_restore=False):
    tool = (handle or {}).get('tool')
    return bool(item.get('copy') and (include_restore or not item.get('restore')) and (
        tool in ('pixel_bench', 'blockbench') and item['role'] == 'export' or
        tool == 'pixel_bench' and item['role'] == 'source' and item['path'].lower().endswith('.pixel.json')))


def protected_native(s, group):
    return [f['path'] for aid, target in group['targets'].items() for f in target['files']
            if native_locked(s, group, aid, f)]


def file_rows(s, group):
    rows = []
    for aid, target in group['targets'].items():
        for f in target['files']:
            path = f['path']
            candidate = staged(s, f)
            source = candidate_file(s, f)
            original = s.file(path)
            actual = digest(source)
            rows.append(dict(asset=aid, path=path, role=f['role'], base=f['sha256'], sha256=actual,
                             current=actual if source == original else digest(original), selected=f['selected'],
                             copy=str(candidate) if f['selected'] else None, changed=actual != f['sha256']))
    return rows


def materialize(s, group):
    for target in group['targets'].values():
        for f in target['files']:
            original = s.file(f['path'])
            sha = f['sha256']
            require(digest(original) == sha, f'原件有外部变化，请 scan：{original}')
            if not f['selected']:
                continue
            if f['role'] == 'native':
                if sha:
                    preserve(s, original, sha)
                continue
            path = staged(s, f)
            path.parent.mkdir(parents=True, exist_ok=True)
            if native_output(target['native'], f):
                require(not path.exists(), '原生导出目标已占用，请重新核对工作稿')
                f['fresh'] = True
            elif f.get('restore'):
                with path.open('xb') as output:
                    unpack(s, f['restore'], output)
            elif sha:
                with original.open('rb') as src, path.open('xb') as output:
                    shutil.copyfileobj(src, output)
                require(digest(path) == sha, f'提取期间原件发生变化：{original}')


def dependency_versions(assets, targets):
    """签出和恢复按同一版本锁定新显式依赖及现有推导依赖的上游。"""
    roots, lookup = set(), None
    for aid, target in targets.items():
        asset = assets[aid]
        if set(asset['explicit']) <= set(target['explicit']):
            roots.update(asset['dependencies'])
            roots.update(target['explicit'])
        else:
            if lookup is None:
                lookup = providers(assets)
            roots.update(dependencies_of(aid, target['explicit'], asset['references'], lookup))
    deps = AssetLinks(assets).reachable(roots, exclude=targets)
    return {key: assets[key]['version'] for key in deps}


def checkout(s, args, actor, folder):
    # Reservation becomes visible first. Copies and compression happen outside the metadata transaction.
    with s.edit():
        refs = strings(args.get('assets', [args.get('asset')]))
        aids = list(dict.fromkeys(resolve(s, ref)['id'] for ref in refs))
        require(aids, '请指定资产或同步修改的资产组')
        check_free(s, aids)
        order = order_for(s, args['work']) if args.get('work') else linked_order(s, folder)
        if order is None:
            order = new_order(s, actor, folder, args.get('title', s.assets[aids[0]]['name']))
        else:
            require(owned(order, actor, aids), '本工作单未向当前执行者委派这些资产')
            attach(s, order, folder)
        oid = order['id']
        gid = unique('edit-')
        group = dict(id=gid, targets={})
        require(len(aids) == 1 or not {'addFiles', 'dependencies'}.intersection(args), '文件或依赖映射变更须指定单一资产')
        paths = {relative(n) for n in args.get('paths', [])}
        found = set()
        for aid in aids:
            a = s.assets[aid]
            require(a['status'] != 'archived', '请先恢复归档资产')
            require(not any(o['id'] == oid for o, _ in editing(s, aid)), '同一工作单已有未完工作稿，请用 recover')
            # Auto-saving tools need a protected pre-edit image even when no ordinary archive is requested.
            # Stop before repeated edits could turn this safety requirement into unbounded full copies.
            native = [f for f in a['files'] if f['role'] == 'native' and f['sha256'] and (not paths or f['path'] in paths)]
            if native and any(not s.object(f['sha256']).is_file() for f in native):
                held = {h['version'] for h in a['history'][:-1] if not h.get('pruned') and not h['keep']
                        and any(f['role'] == 'native' and f['sha256'] and s.object(f['sha256']).is_file()
                                for f in h['files'])}
                require(len(held) <= s.policy['historyLimit'],
                        '历史已满，先预览并按计划回收 history:agent 的可回收旧版；仍不足时保留现场')
            additions = [dict(file_info(s, f), added=True, introduced=time.time()) for f in args.get('addFiles', [])]
            if additions:
                check_unique(s, dict(a, files=a['files'] + additions))
            explicit = a['explicit']
            if 'dependencies' in args:
                explicit = sorted({resolve(s, dep)['id'] for dep in strings(args['dependencies'])})
                require(aid not in explicit, '不能将当前资产设为自身依赖')
            files = []
            for f in a['files'] + additions:
                name = f['path']
                require(digest(s.file(name)) == f['sha256'], '正式文件有外部变化，先 scan：' + name)
                selected = not paths or name in paths or f.get('added', False)
                item = dict(f, selected=selected)
                if selected:
                    found.add(name)
                    if f['role'] != 'native':
                        item['copy'] = f'{oid}/{gid}/files/{name}'
                files.append(item)
            require(any(f['selected'] for f in files), f'未选中 {a["name"]} 的任何文件')
            if args.get('version') is not None:
                require(len(aids) == 1, '历史提取请每次选择一个资产')
                old = next((h for h in a['history'] if h['version'] == args['version']), None)
                require(old and not old.get('pruned'), '指定版本正文未保留')
                for f in files:
                    if f['selected']:
                        require(f['role'] != 'native', '原生工程请在原工具历史中按登记版本恢复')
                        prior = next((old_file for old_file in old['files'] if old_file['path'] == f['path']), None)
                        require(prior, '版本文件映射已变化，先核对 history')
                        if prior['sha256'] != f['sha256']:
                            require(s.object(prior['sha256']).is_file(), '该历史版本仅保留摘要')
                            f['restore'] = prior['sha256']
                            f['restoreSize'] = prior['size']
            group['targets'][aid] = dict(version=a['version'], files=files, native=a.get('native'),
                                         explicit=explicit, references=a['references'])
        group['dependencies'] = dependency_versions(s.assets, group['targets'])
        require(not paths - found, 'paths 中包含不属于该组的文件')
        if s.policy['maxBytes']:
            from .storage import storage_plan
            size = sum(f.get('restoreSize', f['size']) for t in group['targets'].values() for f in t['files']
                       if f.get('copy') and not native_output(t['native'], f))
            require(storage_plan(s, {})['usage']['total'] + size <= s.policy['maxBytes'],
                    '提取后将超过空间上限，先预览 cleanup 或请用户调整限额')
        credentials = issue(group, actor, args)
        order['groups'][gid] = group
        order['events'].append(s.event(actor, 'checkout', assets=aids, group=gid))
    try:
        materialize(s, group)
        s.temp_file(oid+'/scratch').mkdir(parents=True, exist_ok=True)
        with s.edit():
            order = s.orders[oid]
            group = lease(order, actor, credentials['token'], allow_preparing=True)
            group.update(state='editing', ready=True)
            for aid, t in group['targets'].items():
                for f in t['files']:
                    if native_output(t['native'], f):
                        f['fresh'] = True
                if t['explicit'] != s.assets[aid]['explicit']:
                    order.setdefault('trialInputs', {}).update({f['path']: stamp([gid, t['explicit']]) for f in t['files']})
            rows = file_rows(s, group)
            require(all(r['base'] == r['current'] for r in rows), '提取时原件变化，请保留工作现场并核对')
            return {**public_lock(order, group), **credentials, 'files': rows,
                    'protectedNative': protected_native(s, group),
                    'scratch': str(s.temp_file(oid+'/scratch')), 'dependencies': group['dependencies']}
    except BaseException:
        with s.edit():
            g = s.orders[oid]['groups'][gid]
            if g.get('key') == stamp(credentials['token']):
                # No credential was issued. A failed reservation cannot keep an empty, unresolvable draft.
                g.update(state='released', key=None, resume=None, expires=0)
                mark_duplicates(s, s.orders[oid], g)
        raise


def status(s, args):
    orders = [order_for(s, args['work'])] if args.get('work') else list(s.orders.values())
    aid = resolve(s, args['asset'])['id'] if args.get('asset') else None
    items = []
    for order in orders:
        locks = []
        for g in order['groups'].values():
            if aid and aid not in g['targets']:
                continue
            row = public_lock(order, g)
            if g['state'] not in ('released', 'committed'):
                row['files'] = file_rows(s, g)
                row['protectedNative'] = protected_native(s, g)
                row['protectedOverwrites'] = ([f['path'] for f in approval_rows(s, g, row['files'])]
                                              if active(g) and g['state'] != 'preparing' else [])
                row['dirty'] = dirty(s, g, row['files'])
                row['native'] = {i: t['native'] for i, t in g['targets'].items() if t['native']}
                legacy_prompt = g.get('reason') == '覆盖正式版需用户核对 plan 并 authorize；工作稿变化后须重新确认'
                if g.get('reason') and (row['protectedOverwrites'] or not (legacy_prompt or g.get('reasonKind') == 'approval')):
                    row['reason'] = g['reason']
            locks.append(row)
        if aid and not locks:
            continue
        if args.get('status') and not any(r['state'] == args['status'] for r in locks):
            continue
        items.append(dict(work=order['id'], title=order['title'], owner=order['owner'], groups=locks,
                          links=order['links'], tracks=order['tracks'], recent=order['events'][-5:]))
    return {**page(sorted(items, key=lambda i: i['recent'][-1]['time'], reverse=True), args),
            'interruptedPublication': s.pending.is_file(), 'policy': s.policy}


def work_plan(s, order):
    files, leases, native, dependencies, protected = [], [], {}, {}, []
    for g in order['groups'].values():
        if g['state'] in ('committed', 'released'):
            continue
        leases.append(public_lock(order, g))
        rows = file_rows(s, g)
        files.extend(rows)
        if active(g) and g['state'] != 'preparing':
            protected.extend(approval_rows(s, g, rows))
        for aid, target in g['targets'].items():
            dependencies[aid] = target['explicit']
            if target['native']:
                native[aid] = target['native']
    require(leases, '工作单没有未完成的资产组')
    data = dict(work=order['id'], groups=leases, files=files, native=native, dependencies=dependencies, links=order['links'],
                overwrites=[f['path'] for f in files if f['base'] and f['selected'] and f['changed']],
                needsRecovery=any(l['state'] not in ('editing', 'rework') for l in leases),
                inPlaceEdits=[r['path'] for r in protected if r['role'] == 'native' and not r['changed']],
                protectedOverwrites=[r['path'] for r in protected],
                historyPolicy=s.policy)
    return dict(**data, plan=stamp(data))


def user_action(s, action, args, actor):
    order = order_for(s, args['work'])
    plan = work_plan(s, order)
    require(args.get('plan') == plan['plan'], '请先核对当前工作单 plan、覆盖清单和接管影响')
    pending = [g for g in order['groups'].values() if g['state'] not in ('committed', 'released')]
    if action == 'authorize':
        for g in pending:
            protected = [r for r in plan['files'] if r['asset'] in g['targets'] and r['path'] in plan['protectedOverwrites']]
            if protected:
                require(active(g), '请先恢复过期的工作单后复核授权')
                for row in protected:
                    if row['path'] in plan['inPlaceEdits']:
                        aid = row['asset']
                        f = next(f for f in g['targets'][aid]['files'] if f['path'] == row['path'])
                        f['editPermit'] = stamp([g['epoch'], aid, f['path'], f['sha256']])
                        f.pop('prepareEdit', None)
                changes = [r for r in protected if r['changed']]
                if changes:
                    g['approvedProtected'] = stamp(changes)
        if not plan['protectedOverwrites']:
            return dict(work=order['id'], action=action, required=False)
    else:
        # Protect *every* selected draft first. A single failure leaves all credentials in force.
        for g in pending:
            require(g['state'] != 'preparing' or not active(g), '正在提取，请先等待提取完成')
            for item in g['targets'].values():
                for f in item['files']:
                    if f['selected']:
                        path = staged(s, f)
                        sha = digest(path)
                        require(sha or not f['sha256'] or f.get('fresh') or not g.get('ready'), f'缺失待保护文件：{path}')
                        if sha:
                            preserve(s, path, sha)
                            f['protected'] = sha
                            f['protectedAt'] = path.stat().st_mtime
        require(plan['plan'] == work_plan(s, order)['plan'], '保护期间工作稿已变化，未接管')
        order.update(owner=dict(actor), delegates=[])
        for g in pending:
            g.update(state='taken', key=None, resume=None, expires=0)
    order['events'].append(s.event(actor, action, plan=plan['plan']))
    return dict(work=order['id'], action=action, protected=action == 'takeover')


def recover_order(s, args, actor, folder):
    order = order_for(s, args['work'])
    ref = resolve(s, args['asset'])['id'] if args.get('asset') else None
    groups_to_resume = [g for g in order['groups'].values() if g['state'] not in ('released', 'committed') and
                        (not ref or ref in g['targets']) and (not args.get('resumeKey') or g.get('resume') == stamp(args['resumeKey']))]
    require(len(groups_to_resume) == 1, '请指定唯一的待恢复资产组或正确的 resumeKey')
    g = groups_to_resume[0]
    require(not active(g), '有效锁不能由恢复操作抢占，请原持有者先 park 或由用户保护后接管')
    is_owner = person(actor) == person(order['owner']) or (g['state'] != 'taken' and person(actor) == person(g['holder']))
    require(is_owner or bool(args.get('resumeKey')), '跨会话恢复需要原恢复凭证或用户接管')
    check_free(s, g['targets'], ignore=g)
    attach(s, order, folder)
    episode = unique('resume-')
    prior_drafts = []
    for aid, target in g['targets'].items():
        current_asset = s.assets[aid]
        require(current_asset['status'] != 'archived', '请先恢复归档资产')
        if current_asset['version'] != target['version'] or not g.get('ready'):
            require(args.get('rebase') or current_asset['version'] == target['version'],
                    '该资产已有新版，旧稿保留。用 rebase:true 提取新版并手工对照合并')
            require({f['path'] for f in target['files'] if not f.get('added')} == {f['path'] for f in current_asset['files']},
                    '正式文件已移动，请按原件映射逐项处理')
            prior_drafts.append({'asset': aid, 'base': target['version'], 'native': target['native'],
                                 'files': [str(staged(s, f)) for f in target['files'] if f['selected']]})
            current_files = {f['path']: f for f in current_asset['files']}
            for f in target['files']:
                if f.get('copy') and staged(s, f).is_file():
                    order['temp'][f['copy']] = dict(kind='creation', sha256=digest(staged(s, f)))
                if not f.get('added'):
                    f.update(current_files[f['path']])
                for transient in ('observed', 'observedAt', 'protected', 'protectedAt', 'fresh', 'exported', 'prepareEdit', 'editPermit'):
                    f.pop(transient, None)
                if f.get('copy'):
                    f['copy'] = f'{order["id"]}/{episode}/files/{f["path"]}'
                    if current_asset['version'] != target['version']:
                        f.pop('restore', None)
                        f.pop('restoreSize', None)
            if current_asset['version'] != target['version']:
                target['explicit'] = current_asset['explicit']
                target['references'] = current_asset['references']
            target.update(version=current_asset['version'], native=current_asset['native'])
            materialize(s, {'targets': {aid: target}})
            continue
        for f in target['files']:
            path = s.file(f['path'])
            require(digest(path) == f.get('observed', f['sha256']) or f['role'] == 'native' and
                    digest(path) == f.get('protected'), f'正式文件变化，先核对双方：{path}')
            if not f.get('copy'):
                continue
            previous = staged(s, f)
            # Fence stale editor tabs at the filesystem level too. Keep divergent old drafts.
            next_copy = f'{order["id"]}/{episode}/files/{f["path"]}'
            current = s.temp_file(next_copy)
            current.parent.mkdir(parents=True, exist_ok=True)
            if f.get('protected'):
                with current.open('xb') as out:
                    unpack(s, f['protected'], out)
                if 'protectedAt' in f:
                    os.utime(current, (f['protectedAt'], f['protectedAt']))
            elif previous.is_file():
                modified_ns = previous.stat().st_mtime_ns
                with previous.open('rb') as src, current.open('xb') as dest:
                    shutil.copyfileobj(src, dest)
                os.utime(current, ns=(modified_ns, modified_ns))
            elif f['sha256'] and g['state'] in ('interrupted', 'preparing'):
                with path.open('rb') as src, current.open('xb') as dest:
                    shutil.copyfileobj(src, dest)
            else:
                require(not f['sha256'] or f.get('fresh'), '工作稿缺失，未恢复：' + str(previous))
            if previous.exists():
                order['temp'][f['copy']] = dict(kind='duplicate' if digest(previous) == digest(current) else 'creation',
                                                original=f['path'], sha256=digest(previous))
            f['copy'] = next_copy
            f.pop('protected', None)
            f.pop('protectedAt', None)
    if person(order['owner']) == person(g['holder']) and args.get('resumeKey'):
        order['owner'] = dict(actor)
    if prior_drafts:
        g['dependencies'] = dependency_versions(s.assets, g['targets'])
        for target in g['targets'].values():
            order.setdefault('trialInputs', {}).update({f['path']: stamp([episode, target['version'], target['explicit']])
                                                        for f in target['files']})
    credentials = issue(g, actor, args)
    g.update(state='editing', ready=True)
    order['events'].append(s.event(actor, 'recover', group=g['id'], priorDrafts=prior_drafts))
    return {**public_lock(order, g), **credentials, 'files': file_rows(s, g), 'priorDrafts': prior_drafts,
            'protectedNative': protected_native(s, g),
            'scratch': str(s.temp_file(order['id']+'/scratch'))}


def _export_slots(s, order, target, handle, prepare, records):
    """Rotate related outputs together. Never repurpose or remove a prior draft."""
    outputs = [f for f in target['files'] if native_output(handle, f, include_restore=prepare)]
    values = {f['path']: digest(staged(s, f)) for f in outputs}
    recorded = {Path(item['path']) for r in records for item in r.get('files', [])}
    for f in outputs:
        if staged(s, f) in recorded:
            f['exported'] = True
    rotate = {f['path'] for f in outputs if (prepare and (values[f['path']] or f.get('exported'))) or
              (values[f['path']] and not f.get('fresh') and values[f['path']] == f['sha256'] and not f.get('exported'))}
    # Animation sidecars are derived from the same target basename by the editor.
    if handle['tool'] == 'pixel_bench':
        pairs = {p.removesuffix('.mcmeta') for p in rotate}
        rotate.update(p for p in values if p.removesuffix('.mcmeta') in pairs)
    exports = {}
    slot = unique('export-')
    for f in outputs:
        name = f['path']
        if name in rotate:
            sha = values[name]
            if sha:
                order['temp'][f['copy']] = dict(kind='duplicate' if sha == f['sha256'] else 'creation',
                                                original=name, sha256=sha)
            f['copy'] = f'{order["id"]}/{slot}/files/{name}'
            for key in ('restore', 'restoreSize', 'exported'):
                f.pop(key, None)
            path = staged(s, f)
            require(not path.exists(), '原生导出目标已占用，请重新核对工作稿')
            path.parent.mkdir(parents=True, exist_ok=True)
        path = staged(s, f)
        if not path.exists():
            require(not f.get('exported'), '已导出的工作稿缺失，请核对：' + name)
            f['fresh'] = True
            exports[name] = str(path)
        else:
            f.pop('fresh', None)
            f['exported'] = True
    return exports


def native_writes(records, path, base, current, revision):
    """Read-only inspections cannot turn a change on disk into an editor write."""
    sha = base
    for r in records:
        for item in r.get('files', []):
            if (item.get('managed') and Path(item['path']) == path and
                    (sha and item.get('before') == sha or not sha and item.get('created'))):
                sha = item['sha256']
        if r['revision'] == revision and sha == current:
            return True
    return False


def reopened_source(s, target, handle, records):
    # Reopening a closed Blockbench tab can issue a new UUID. Only the same registered
    # source loaded at its exact pre-edit digest justifies this change of handle.
    if target['native']['tool'] != 'blockbench' or handle['tool'] != 'blockbench':
        return False
    originals = {(s.file(f['path']), f.get('observed', f['sha256'])) for f in target['files']
                 if f['role'] == 'native' and f['path'].lower().endswith('.bbmodel') and f.get('observed', f['sha256'])}
    return any((Path(r['loaded']['path']), r['loaded']['sha256']) in originals for r in records if r.get('loaded'))


def native_edit(s, order, group, args, folder, host):
    aid = resolve(s, args['asset'])['id']
    require(aid in group['targets'], '原生工程与工作单不匹配')
    target = group['targets'][aid]
    handle = normalize_native(args['native'])
    before = target['native']
    recent = []
    if host and handle['tool'] in ('blockbench', 'pixel_bench'):
        recent = [r for r in receipts(folder, 'native.jsonl') if r['tool'] == handle['tool'] and r['project'] == handle['project']]
    if before and (before['tool'], before['project']) != (handle['tool'], handle['project']):
        require(reopened_source(s, target, handle, recent),
                '请沿用原生工程；关闭后重开须有同一托管源的 bb_load 回执')
    check_native(s, aid, handle)
    if host and handle['tool'] in ('blockbench', 'pixel_bench'):
        require(recent and recent[-1]['revision'] == handle['revision'], '请先在原生工具读取当前工程版本并核对回执')
    for f in target['files']:
        if f['role'] == 'native' and f['selected']:
            path = s.file(f['path'])
            sha = digest(path)
            require(sha or not f['sha256'], '托管源不存在：' + f['path'])
            old = f.get('observed', f['sha256'])
            if native_locked(s, group, aid, f):
                require(sha == old, '受保护托管源已在外部变化，请保留双方并核对：' + f['path'])
                if args.get('prepareEdit'):
                    f['prepareEdit'] = True
            if sha != old:
                if host and handle['tool'] in ('blockbench', 'pixel_bench'):
                    require(native_writes(recent, path, old, sha, handle['revision']),
                            '托管源有外部修改或缺少同版原生写入回执：' + f['path'])
                else:
                    require(not before or before['revision'] != handle['revision'], '托管源变化，需核对真实编辑版本')
                f['observed'] = sha
                f['observedAt'] = path.stat().st_mtime if sha else None
    exports = _export_slots(s, order, target, handle, args.get('prepareExport'), recent)
    target['native'] = handle
    if before != handle:
        group.pop('approved', None)  # 5.2.4 bound its approval to the complete prior plan.
    return dict(work=order['id'], asset=aid, native=handle, exportTargets=exports,
                protectedNative=protected_native(s, group))


def dirty(s, group, rows):
    return any(f['selected'] and f['changed'] for f in rows) or any(
        t['native'] != s.assets[aid]['native'] or t['explicit'] != s.assets[aid]['explicit'] or
        any(f.get('added') and f['sha256'] for f in t['files'])
        for aid, t in group['targets'].items())


def operation(s, action, args, actor, folder, host):
    order = order_for(s, args['work'])
    g = lease(order, actor, args.get('token'))
    result = {}
    if action == 'renew':
        g['expires'] = deadline(args)
    elif action == 'delegate':
        require(person(order['owner']) == person(actor), '仅工作单所有者可以委派')
        aids = [resolve(s, x)['id'] for x in strings(args['assets'])]
        grant = dict(agent=safe_name(args['agent']), session=actor['session'], assets=aids)
        order['delegates'].append(grant)
        result = dict(grant=grant)
    elif action == 'release':
        require(not dirty(s, g, file_rows(s, g)) or args.get('park') is True, '有未提交创作，使用 park:true 保留并挂起或先提交')
        g.update(state='parked' if args.get('park') else 'released', expires=0, key=None)
        if g['state'] == 'released':
            g['resume'] = None
            mark_duplicates(s, order, g)
    elif action == 'native':
        result = native_edit(s, order, g, args, folder, host)
    elif action == 'scratch':
        result = scratch(s, order, args)
    elif action == 'link':
        remote = order_for(s, args['otherWork'])
        require(remote != order, '同单内直接按依赖组核对')
        plan = work_plan(s, remote)
        require(args.get('plan') == plan['plan'], '临时联调必须指定对方当前工作单和版本')
        aid = resolve(s, args['asset'])['id']
        rows = [f for f in plan['files'] if f['asset'] == aid and f['selected']]
        require(rows and all(r['sha256'] for r in rows), '引用的临时版本缺件')
        for row in rows:
            if not Path(row['copy']).exists() and row['base'] == row['sha256'] == row['current']:
                row['slot'], row['copy'] = row['copy'], str(s.file(row['path']))
        link = dict(work=remote['id'], asset=aid, plan=plan['plan'], files=rows)
        order['links'] = [r for r in order['links'] if r['asset'] != aid] + [link]
        result = dict(link=link)
    elif action == 'unlink':
        aid = resolve(s, args['asset'])['id']
        require(any(r['asset'] == aid for r in order['links']), '找不到本单临时引用')
        order['links'] = [r for r in order['links'] if r['asset'] != aid]
    else:
        raise ValueError('未知编辑动作：' + action)
    if action in ('link', 'unlink'):
        previous = order.setdefault('trialInputs', {})
        version = stamp([g['id'], len(order['events']), order['links']])
        previous.update({f['path']: version for t in g['targets'].values() for f in t['files']})
    order['events'].append(s.event(actor, action, group=g['id']))
    return {**public_lock(order, g), **result}


def mark_duplicates(s, order, g):
    for target in g['targets'].values():
        for f in target['files']:
            if f.get('copy'):
                sha = digest(staged(s, f))
                if sha and sha == digest(s.file(f['path'])):
                    order['temp'][f['copy']] = dict(kind='duplicate', sha256=sha, original=f['path'])
