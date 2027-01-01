"""Journalled promotion of a reviewed candidate set. File replacement is never blind."""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import shutil

from .catalog import (AssetLinks, check_unique, identity, providers,
                      refresh_links, resolve, snapshot, strings)
from .native import discover, game_image, provides, references, resource_id, validate_file
from .ownership import approval_rows, published_origin
from .storage import preserve, proof_paths, receipts, reclaimable, recycle, state_info, storage_plan
from .store import checked, digest, flush_dir, mutex, require, stamp, unique, write_json
from .work import candidate_file, dirty, file_rows, lease, mark_duplicates, native_writes, order_for, person


class ProtectedOverwrite(ValueError):
    """An actual decision is outstanding on one or more protected originals."""


def gate(s, order, folder, reviewers, *, textures_only=False):
    if __package__.startswith('scripts.'):
        from ..mc_review_service import ReviewService
    else:
        from mc_review_service import ReviewService
    require(folder and str(folder) in order['reviews'], '提交前须绑定本工作单的 Guide 台账')
    state_info(s.root, folder)
    report = ReviewService().gate(folder, workspace=s.root, candidate=True)
    require(report.get('work') == order['id'], '台账工作单不符')
    missing = [k for k, row in report['checks'].items() if row['status'] not in ('PASS', 'N/A')]
    texture = report['checks'].get('risk.texture')
    if textures_only:
        require(texture and texture['status'] == 'PASS' and texture.get('textureSigned'), '先完成本版纹理独立盲审')
        require(not report['blocked'] and not report['missing'] and not report['foreignFailures'],
                '先解决工作单阻塞、缺件和归属问题')
        report['texturesOnly'] = True
    else:
        require(report['complete'] and not report.get('blocked'),
                '验收未完成，保留工作稿：' + '；'.join(missing + report.get('blocked', []) + report.get('missing', [])))
    if reviewers is not None and texture:
        required = {texture.get('textureReviewer'), *texture.get('textureSigned', {}).values()}
        confirmed = {name for name in reviewers if isinstance(name, str)}
        partial = {item.get('partial') for item in reviewers if isinstance(item, dict)}
        confirmed.update(partial.intersection(texture.get('reusedAfterBlock', ())))
        require(required <= confirmed, '未核实独立纹理委派和二次对照')
    return report


def _same_review(s, order, folder, report):
    ledger = state_info(s.root, folder)
    latest = {r['id']: r for r in ledger['history'] if r['id'] in report['checks']}
    require(ledger['revision'] == report['revision'] and (ledger.get('trial') or {}) == order.get('trialInputs', {}) and
            all(report['checks'][key].get('time') == row['time'] for key, row in latest.items()),
            '核销结果已变化，请重新核对本轮 gate')
    for key, row in report['checks'].items():
        if report.get('texturesOnly') and key != 'risk.texture':
            continue
        for path, sha in row.get('evidence', {}).items():
            if Path(path).is_absolute():
                require(digest(Path(path)) == sha, '验收证据已变化，请重新核销')
    return ledger


def _record_writes(s, order, folder, report, actor):
    """Attest actual non-asset deltas only after acceptance, never on a naked path claim."""
    ledger = state_info(s.root, folder)
    observed = {Path(r['path']): r for r in receipts(folder, 'writes.jsonl')}
    managed = {f['path'] for a in s.assets.values() for f in a['files']}
    event = s.event(actor, 'finish')
    written = []
    for name in set(report['owned']) - managed:
        before, after = ledger['baseline'].get(name), report['manifest'].get(name)
        if before == after or name.startswith('@library/'):
            continue
        path = s.file(name)
        row = observed.get(path)
        declared = order['tracks'].get(name)
        if not (row and row['sha256'] == after or declared and declared['sha256'] == before):
            continue
        require(digest(path) == after, '写入归属核对时发现外改：' + name)
        last = next((r for r in reversed(s.db['changes']) if r['path'] == name), None)
        if last and last['work'] == order['id'] and last['sha256'] == after:
            continue
        s.db['changes'].append(dict(work=order['id'], asset='file', path=name, before=before,
                                    sha256=after, time=event['time'], revision=report['revision']))
        written.append(name)
    if written:
        order['events'].append({**event, 'files': sorted(written)})
    return sorted(written)


def finish_tracking(s, args, actor, folder, reviewers):
    order = order_for(s.load(), args['work'])
    require(person(order['owner']) == person(actor), '仅工作单所有者可核销工程文件')
    report = gate(s, order, folder, reviewers)
    require(not report['pending'], '请先提交已验资产')
    with mutex(folder / 'review.lock'), s.edit():
        order = order_for(s, args['work'])
        require(person(order['owner']) == person(actor), '工作单归属已变')
        ledger = _same_review(s, order, folder, report)
        accepted = []
        for ref in strings(args.get('assets', [])):
            a = resolve(s, ref)
            require(a['version'] and a['status'] != 'archived', '请先完成正式资产的登记或恢复')
            for f in a['files']:
                name = f['path']
                require(name in ledger['tracked'] and report['manifest'].get(name) == f['sha256'] == digest(s.file(name)),
                        '原件复验请逐件 sync --file，且不得有待处理的外改：' + name)
                validate_file(s.file(name), name, f['role'])
            evidence = {p: h for row in report['checks'].values() for p, h in row.get('evidence', {}).items()}
            a['acceptance'] = dict(status='PASS', revision=report['revision'], evidence=evidence)
            a['status'] = 'published'
            a['history'][-1]['acceptance'] = a['acceptance']
            a['modified'] = s.event(actor, 'accept', asset=a['id'], version=a['version'])
            order['events'].append(a['modified'])
            accepted.append(a['id'])
        return dict(work=order['id'], verified=_record_writes(s, order, folder, report, actor), accepted=accepted)


def _validate_dependencies(s, versions, report, baseline):
    for aid, old in versions.items():
        dep = s.assets[aid]
        require(dep['version'] and dep['status'] != 'archived', '依赖没有可用的正式版：' + dep['name'])
        for f in dep['files']:
            require(digest(s.file(f['path'])) == f['sha256'], '依赖在外部发生变化：' + f['path'])
            require(report['manifest'].get(f['path'], baseline.get(f['path'])) == f['sha256'],
                    '发布前依赖版本已变，先完成关联复验或成组提交：' + f['path'])
        if old != dep['version']:
            require(any(f['path'] in report['affected'] or any(f['path'] in v for v in report['affected'].values())
                        for f in dep['files']), '依赖基准已变，需复验：' + dep['name'])


def _validate_native(s, target, rows, folder, host):
    n = target['native']
    if not n:
        require(not any(r['role'] == 'native' and r['changed'] for r in rows), '原生源变化，须先登记实际工具版本')
        return
    if not host or n['tool'] not in ('pixel_bench', 'blockbench'):
        return
    observed = [r for r in receipts(folder, 'native.jsonl') if r['tool'] == n['tool'] and r['project'] == n['project']]
    require(observed and observed[-1]['revision'] == n['revision'], '原生工程版本与本轮回执不符，请重新核对')
    outputs = {(str(Path(f['path'])), f['sha256']) for r in observed if r['revision'] == n['revision']
               for f in r.get('files', [])}
    for row in rows:
        if row['copy'] and any(path == row['copy'] for path, _ in outputs):
            require(Path(row['copy']).is_file(), '已导出的工作稿缺失：' + row['path'])
        if row['changed'] and row['role'] == 'native':
            require(native_writes(observed, s.file(row['path']), row['base'], row['sha256'], n['revision']),
                    '缺少本次托管源的原生写入回执：' + row['path'])
        if row['changed'] and (row['role'] == 'export' or n['tool'] == 'pixel_bench' and row['role'] == 'source'):
            require((row['copy'], row['sha256']) in outputs, '缺少这一版本的原生导出回执：' + row['path'])


def _texture_scope(s, rows, candidates, report, ledger):
    """只接入逐件通过的游戏贴图及其配套画源，不放行混合组或工程文件。"""
    reviewed = report['checks']['risk.texture'].get('riskTargets', {})
    # 展示为 STALE 的旧失败也保留。只有实际换图后才允许接入复测，终验仍须新结果。
    latest = {r['id']: r for r in ledger['history'] if r['id'] in report['checks']}
    for failure in latest.values():
        if failure['status'] in ('FAIL', 'BLOCKED'):
            require(failure['status'] == 'FAIL' and 'failedTextures' in failure and any(
                r['changed'] and r['path'] in reviewed and failure['failedTextures'].get(r['path']) != r['sha256']
                for r in rows), '仍有失败或受阻，先核实并解决原问题')
    exports = set()
    for row in rows:
        if not row['changed']:
            continue
        name = row['path']
        if row['role'] == 'source' and s.file(name).is_relative_to(s.library) and name.lower().endswith(
                ('.pixel.json', '.ase', '.aseprite', '.psd', '.psb', '.kra', '.xcf')):
            continue
        require(row['role'] == 'export' and game_image(name) and
                reviewed.get(name) == row['sha256'], '仅可先提交已盲审的贴图导出及配套画源：' + name)
        exports.add(row['asset'])
    require(exports == candidates.keys(), '每件资产均须有本版已盲审的贴图导出')
    for aid, update in candidates.items():
        require(update['explicit'] == s.assets[aid]['explicit'], '依赖映射变更须完整验收后提交')


def validate(s, g, order, args, report, folder, host):
    rows = file_rows(s, g)
    require(dirty(s, g, rows), '没有实际修改，使用 release')
    ledger = _same_review(s, order, folder, report)
    require(not order['links'], '临时联调不能直接发布；改用已确认的正式依赖并解除临时引用')
    _validate_dependencies(s, g['dependencies'], report, ledger['baseline'])
    candidates = {}
    for aid, target in g['targets'].items():
        a = s.assets[aid]
        require(a['version'] == target['version'], '正式版本已变化：' + a['name'])
        own = [r for r in rows if r['asset'] == aid]
        _validate_native(s, target, own, folder, host)
        changed_source = any(r['changed'] and r['role'] in ('source', 'native') for r in own) or target['native'] != a.get('native')
        files, refs, sprites = [], set(), set()
        for f, row in zip(target['files'], own, strict=True):
            path, source = f['path'], candidate_file(s, f)
            require(row['current'] == f.get('observed', f['sha256']), '发现外部修改，双方成果已保留：' + path)
            require(row['sha256'] and (f['selected'] or not row['changed']), '缺失或越过所选文件：' + path)
            validate_file(source, path, f['role'])
            if target['native'] != a.get('native'):
                require(report['nativeInputs'].get(path) == stamp(target['native']), '原生工程验收版本已变化')
            if row['changed']:
                require(report['manifest'].get(path) == row['sha256'], '候选字节未通过同版验收：' + path)
            if changed_source and f['role'] == 'export' and not row['changed']:
                reason = args.get('unchanged', {}).get(path)
                require(isinstance(reason, str) and reason.strip(), '请同步导出或逐文件说明原版仍适用：' + path)
            refs.update(references(source, path))
            sprites.update(provides(source, path))
            files.append(dict(path=path, role=f['role'], sha256=row['sha256'], size=source.stat().st_size,
                              origin=published_origin(s, a, f)))
        if (any(r['changed'] for r in own) or a.get('native') != target['native'] or a['explicit'] != target['explicit']
                or any(f.get('added') for f in target['files'])):
            candidates[aid] = dict(files=files, native=target['native'], explicit=target['explicit'],
                                   references=sorted(refs), provides=sorted(sprites))
    if report.get('texturesOnly'):
        _texture_scope(s, rows, candidates, report, ledger)
    manual = approval_rows(s, g, rows)
    if manual:
        raise ProtectedOverwrite('仅以下受保护或来源未确认的原件需用户 authorize：' + '、'.join(r['path'] for r in manual))
    available = {rid for aid in g['targets'] for rid in identity({**s.assets[aid], **candidates.get(aid, {})})}
    discovered = lookup = None
    roots = set()
    for update in candidates.values():
        roots.update(update['explicit'])
        for ref in update['references']:
            if ref in available:
                continue
            if lookup is None:
                lookup = providers(s.assets)
            matches = sorted(lookup.get(ref, set()) - candidates.keys())
            if matches:
                # 已锁定的直接提供者在入口处已验。新增引用只取真正可用的提供者。
                for key in matches:
                    asset = s.assets[key]
                    if key in g['dependencies'] or (asset['version'] and asset['status'] != 'archived' and
                            all(digest(s.file(f['path'])) == f['sha256'] for f in asset['files'])):
                        roots.add(key)
                        break
                else:
                    raise ValueError('引用了缺失或变更中的正式文件：' + ref)
                continue
            namespace = ref.partition(':')[0]
            if namespace != 'minecraft' and any(resource_id(f['path']).partition(':')[0] == namespace for f in update['files']):
                if discovered is None:
                    discovered = set()
                    for item in discover(s.root, s.library):
                        if item['role'] == 'export' and s.logical(item['path']) not in report['pending']:
                            discovered.add(item['resourceId'])
                            discovered.update(provides(Path(item['path']), s.logical(item['path'])))
                require(ref in discovered, '本命名空间引用尚未登记或缺件：' + ref)
    # 旧工作单或新添加的引用可能不在签出版本表。按实选引用复核传递上游。
    extra = AssetLinks(s.assets).reachable(roots, exclude=candidates) - g['dependencies'].keys()
    if extra:
        _validate_dependencies(s, {key: s.assets[key]['version'] for key in extra}, report, ledger['baseline'])
    return rows, candidates


def _swap(s, journal, item, suffix):
    # Staging is on the target volume, always outside game resource roots.
    where = s.library if item['path'].startswith('@library/') else s.root
    base = s.temp if s.temp.stat().st_dev == where.stat().st_dev else where
    require(re.fullmatch('publish-[0-9a-f]{16}', journal['id']), '无效事务编号')
    return checked(base, '.' + journal['id'] + '/' + stamp(item['path']) + suffix)


def _prepare(s, journal, rows):
    outputs = [r for r in rows if r['changed'] and r['role'] != 'native']
    journal['files'] = [dict(path=r['path'], before=r['base'], sha256=r['sha256']) for r in outputs]
    write_json(s.pending, {**journal, 'checksum': stamp(journal)})
    for row, item in zip(outputs, journal['files'], strict=True):
        staged_file = _swap(s, journal, item, '.new')
        staged_file.parent.mkdir(parents=True, exist_ok=True)
        with Path(row['copy']).open('rb') as src, staged_file.open('xb') as dest:
            shutil.copyfileobj(src, dest)
            dest.flush()
            os.fsync(dest.fileno())
        require(digest(staged_file) == row['sha256'], '准备发布时工作副本有变化')


def _install(s, journal, item):
    target = s.file(item['path'])
    before = item['before']
    old, new = (_swap(s, journal, item, ext) for ext in ('.old', '.new'))
    target.parent.mkdir(parents=True, exist_ok=True)
    require(not old.exists() and digest(target) == before, '切换前发现外部修改：' + item['path'])
    if before:
        target.rename(old)
        require(digest(old) == before, '切换期间发现外部修改：' + item['path'])
    # Exclusive create, including if another editor recreated the name after the rename.
    os.link(new, target)
    flush_dir(target.parent)


def _finish(s, journal, committed):
    conflicts, parents = [], set()
    for item in reversed(journal['files']):
        target = s.file(item['path'])
        old, new = (_swap(s, journal, item, ext) for ext in ('.old', '.new'))
        parents.add(new.parent)
        if not committed:
            if new.is_file() and target.exists() and target.samefile(new):
                if digest(target) != item['sha256']:
                    conflicts.append(str(target))
                    continue
                target.unlink()
            if old.exists() and not target.exists():
                os.link(old, target)
            if old.exists() and not old.samefile(target):
                conflicts.append(str(target))
                continue
        elif old.exists() and digest(old) != item['before']:
            conflicts.append(str(old))
            continue
        for path in (old, new):
            if path.is_file():
                path.unlink()
    for folder in parents:
        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
    require(not conflicts, '发布期间有外部写入，保留双方，请核对冲突后 recover：' + '、'.join(conflicts))
    if s.pending.exists():
        s.pending.unlink()
        flush_dir(s.meta)


def recover_publication(s):
    with mutex(s.lock):
        s.load()
        if not s.pending.is_file():
            return {'recovered': False, 'next': 'status'}
        journal = json.loads(s.pending.read_bytes())
        require(journal.pop('checksum') == stamp(journal) and journal['project'] == s.project, '请从原工程核对事务记录')
        order = s.orders[journal['work']]
        group = order['groups'][journal['group']]
        committed = group.get('published') == journal['id']
        if committed:
            s.save()
        _finish(s, journal, committed)
        if not committed:
            group.update(state='interrupted', expires=0)
            s.save()
        return dict(recovered=True, committed=committed, work=order['id'])


def _keep_versions(s, candidates):
    for aid in candidates:
        a = s.assets[aid]
        past = [h for h in a['history'][:-1] if h.get('stored') and not h.get('pruned') and not h.get('keep')]
        previous = a['history'][-1] if a['history'] else None
        if previous and (previous.get('keep') or len(past) < s.policy['historyLimit']):
            for old in previous['files']:
                if old['role'] != 'native':
                    preserve(s, s.file(old['path']), old['sha256'])
            previous['stored'] = True


def _publish(s, g, order, args, actor, report, rows, candidates):
    journal = dict(id=unique('publish-'), project=s.project, work=order['id'], group=g['id'], files=[])
    if s.policy['maxBytes']:
        before = storage_plan(s, {})['usage']['total']
        require(before <= s.policy['maxBytes'], '工作稿已超过存储上限，请先预览 cleanup 或请用户调整限额')
    _keep_versions(s, candidates)
    if s.policy['maxBytes']:
        used = storage_plan(s, {})['usage']['total']
        growth = sum(sum(f['size'] for f in update['files']) - sum(f['size'] for f in s.assets[aid]['files'])
                     for aid, update in candidates.items())
        require(used + max(0, growth) <= s.policy['maxBytes'], '发布和历史保留会超过空间上限，保留现有工作稿')
    event = s.event(actor, 'commit', work=order['id'], summary=args['summary'], unchanged=args.get('unchanged', {}))
    checks = [report['checks']['risk.texture']] if report.get('texturesOnly') else report['checks'].values()
    evidence = {p: h for row in checks for p, h in row.get('evidence', {}).items()}
    order['evidence'] = sorted(set(order.get('evidence', ())) | set(evidence))
    for aid, update in candidates.items():
        a = s.assets[aid]
        if a['native'] != update['native']:
            order.setdefault('nativeInputs', {}).update({f['path']: stamp(update['native']) for f in update['files']})
        a.update(update, version=a['version']+1, status='published',
                 acceptance=dict(status='PASS', revision=report['revision'], evidence=evidence))
        if report.get('texturesOnly'):
            a['acceptance']['scope'] = 'risk.texture'
        check_unique(s, a)
    refresh_links(s, actor=actor)
    for aid in candidates:
        snapshot(s.assets[aid], event)
    for row in rows:
        if row['changed']:
            s.db['changes'].append(dict(work=order['id'], asset=row['asset'], path=row['path'],
                                        before=row['base'], sha256=row['sha256'], time=event['time']))
    try:
        _prepare(s, journal, rows)
        require(rows == file_rows(s, g), '候选或正式文件已变化，请核对双方')
        lease(order, actor, args['token'])
        for item in journal['files']:
            _install(s, journal, item)
        require(all(digest(s.file(r['path'])) == r['sha256'] for r in rows), '发布期间检测到外部变更')
        lease(order, actor, args['token'])
        mark_duplicates(s, order, g)
        g.update(state='committed', expires=0, key=None, resume=None, published=journal['id'])
        order['events'].append(event)
        s.save()
    except BaseException:
        s.load()
        if s.orders[journal['work']]['groups'][journal['group']].get('published') != journal['id']:
            _finish(s, journal, False)
        raise
    _finish(s, journal, True)
    return dict(work=order['id'], updatedAt=event['time'], published={aid: s.assets[aid]['version'] for aid in candidates},
                affected=sorted(AssetLinks(s.assets).reachable(candidates, reverse=True) - candidates.keys()),
                revision=report['revision'])


def commit(s, args, actor, folder, reviewers):
    require(isinstance(args.get('summary'), str) and args['summary'].strip(), '请填写本次修改摘要')
    order = order_for(s.load(), args['work'])
    lease(order, actor, args.get('token'))
    try:
        # The potentially expensive full-project scan never runs inside a catalog write transaction.
        report = gate(s, order, folder, reviewers, textures_only=args.get('texturesOnly', False))
        with mutex(folder / 'review.lock'), mutex(s.lock):
            s.load()
            require(not s.warning and not s.pending.exists(), '请先恢复索引或中断发布')
            order = order_for(s, args['work'])
            g = lease(order, actor, args['token'])
            rows, candidates = validate(s, g, order, args, report, folder, reviewers is not None)
            if not report.get('texturesOnly'):
                _record_writes(s, order, folder, report, actor)
            result = _publish(s, g, order, args, actor, report, rows, candidates)
            if report.get('texturesOnly'):
                result['texturesOnly'] = True
    except (OSError, ValueError) as exc:
        with mutex(s.lock):
            s.load()
            if not s.pending.exists() and not s.warning:
                try:
                    failed = lease(s.orders[args['work']], actor, args['token'])
                except ValueError:
                    pass
                else:
                    failed.update(state='rework', reason=str(exc),
                                  textureApproval=bool(args.get('texturesOnly') and isinstance(exc, ProtectedOverwrite)),
                                  reasonKind='approval' if isinstance(exc, ProtectedOverwrite) else 'validation')
                    s.save()
        raise
    try:
        if s.policy['autoClean']:
            with s.edit():
                items = reclaimable(s, s.orders[args['work']], proof_paths(s))
                result['reclaimed'] = recycle(s, items)
    except (OSError, ValueError) as exc:
        result['cleanupWarning'] = str(exc)
    return result
