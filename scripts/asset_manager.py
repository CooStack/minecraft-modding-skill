"""Guide asset manager. See references/asset-manager.md for the JSON action contract."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
import zlib

if __package__:
    from .mc_assets import catalog, publish, reading, storage, work
    from .mc_assets.store import Store, digest, relative, require, safe_name
else:
    from mc_assets import catalog, publish, reading, storage, work
    from mc_assets.store import Store, digest, relative, require, safe_name


QUERIES = {'search', 'list', 'inspect', 'locate', 'read', 'dependencies', 'history', 'status', 'scan', 'plan'}
EDITS = {'renew', 'delegate', 'native', 'scratch', 'link', 'unlink', 'release'}
ACTIONS = sorted(QUERIES | EDITS | {'create', 'checkout', 'track', 'commit', 'recover', 'repair', 'archive',
                                    'restore', 'rename', 'cleanup', 'pin', 'authorize', 'takeover', 'configure'})


def human_only(action, args):
    return (action in ('authorize', 'takeover', 'configure') or action == 'pin' and args.get('keep') is False
            or action == 'repair' and args.get('adopt') or action == 'cleanup' and args.get('apply') and args.get('history') is True)


def _metadata(s, action, args, actor):
    if action == 'configure':
        require(args and set(args) <= s.policy.keys(), '可设置 historyLimit、maxBytes、autoClean')
        for k, v in args.items():
            require(type(v) is bool if k == 'autoClean' else type(v) is int and v >= 0, '请核对清理策略类型和范围')
        s.policy.update(args)
        return {'policy': s.policy}
    if action == 'create':
        a = catalog.register(s, args, actor, import_existing=args.get('register') is True)
        catalog.refresh_links(s, actor=actor)
        if a['history']:
            a['history'][-1]['dependencies'] = a['dependencies']
    else:
        a = catalog.resolve(s, args.get('asset'))
        require(not any(catalog.active(g) for _, g in catalog.editing(s, a['id'])), '该资产仍在编辑，请先完成或挂起')
        if action == 'archive':
            require(not catalog.graph(s, a['id'], reverse=True), '仍有资产依赖本项，不能归档')
            if a['status'] != 'archived':
                a['previousStatus'], a['status'] = a['status'], 'archived'
        elif action == 'restore':
            require(a['status'] == 'archived', '该资产未归档')
            a['status'] = a.pop('previousStatus')
        elif action == 'rename':
            name = safe_name(args['name'])
            a['aliases'] = catalog.strings([*a['aliases'], a['name'], *args.get('aliases', [])])
            a['name'] = name
            if args.get('nameEn'):
                a['nameEn'] = safe_name(args['nameEn'])
            catalog.check_unique(s, a)
        elif action == 'pin':
            h = next((r for r in a['history'] if r['version'] == args.get('version')), None)
            require(h and not h.get('pruned'), '版本正文缺失或已回收')
            if args.get('keep', True):
                for f in h['files']:
                    sha = f['sha256']
                    if not s.object(sha).exists():
                        require(digest(s.file(f['path'])) == sha, '该版本正文不存在，不能只保留摘要冒充已保留')
                        storage.preserve(s, s.file(f['path']), sha)
                h['stored'] = True
            h['keep'] = args.get('keep', True)
        else:
            raise ValueError('不支持的操作')
        a['modified'] = s.event(actor, action)
    result = catalog.query(s, 'inspect', {'asset': a['id']})
    if action == 'create' and not a['version']:
        result['next'] = 'checkout'
    if action == 'pin':
        result.update(pinnedVersion=h['version'], keep=h['keep'])
    return result


def _track(s, args, actor, folder):
    order = work.order_for(s, args['work']) if args.get('work') else work.linked_order(s, folder)
    if not order:
        order = work.new_order(s, actor, folder, args.get('title', '工程文件'))
    require(work.owned(order, actor), '本工作单未委派给当前执行者')
    work.attach(s, order, folder)
    for raw in args.get('paths', []):
        name = relative(raw)
        path = s.file(name)
        order['tracks'].setdefault(name, dict(by=actor, sha256=digest(path)))
    order['events'].append(s.event(actor, 'track', paths=list(order['tracks'])))
    return dict(work=order['id'], tracks=order['tracks'])


def execute(root, action, args=None, *, actor=None, state=None, user=False, reviewers=None):
    """One entry for CLI and DSH; caller authority is not read from action parameters."""
    args = {} if args is None else args
    require(action in ACTIONS and isinstance(args, dict), '请选择有效操作和 JSON 对象参数')
    for k in ('apply', 'history', 'adopt', 'keep', 'park', 'register', 'finish', 'rebase', 'prepareExport', 'prepareEdit', 'texturesOnly'):
        if k == 'history' and action == 'cleanup' and args.get(k) == 'agent':
            continue
        require(k not in args or type(args[k]) is bool, k + ' 必须为布尔值')
    require(not human_only(action, args) or user, '需要用户核对并确认，智能体无权代签')
    folder = Path(state).resolve() if state else None
    s = Store(root)
    actor = actor or {'session': 'local', 'agent': 'lead', 'task': folder.name if folder else 'local'}
    actor = {k: safe_name(actor[k]) for k in ('session', 'agent', 'task')}
    if action in QUERIES or action == 'cleanup' and not args.get('apply'):
        try:
            s.load()
        except (ValueError, OSError) as exc:
            if action != 'scan':
                raise
            from_source = [dict(row, path=s.logical(row['path'])) for row in catalog.discover(s.root, s.library)]
            return reading.annotate_query(s, action, dict(warning=str(exc), files=from_source, recoverIndex=True))
        if action == 'read':
            result = reading.read_asset(s, args)
        elif action == 'status':
            result = work.status(s, args)
        elif action == 'plan':
            result = work.work_plan(s, work.order_for(s, args['work']))
        elif action == 'cleanup':
            require(not (args.get('work') and args.get('history')), '历史回收按工程预览，不能按工作单截取清单')
            result = storage.storage_plan(s, args)
        elif action == 'scan':
            result = catalog.reconcile(s)
        else:
            result = catalog.query(s, action, args)
        if s.warning:
            result['warning'] = s.warning
        if s.pending.exists():
            result['interruptedPublication'] = True
        return reading.annotate_query(s, action, result)
    if folder:
        storage.state_info(s.root, folder)
    if action == 'checkout':
        return work.checkout(s, args, actor, folder)
    if action == 'commit':
        return publish.commit(s, args, actor, folder, reviewers)
    if action == 'track' and args.get('finish'):
        return publish.finish_tracking(s, args, actor, folder, reviewers)
    if action == 'recover' and not args.get('work'):
        return publish.recover_publication(s)
    with s.edit(repair=action == 'repair'):
        if action == 'recover':
            return work.recover_order(s, args, actor, folder)
        if action == 'repair':
            return catalog.repair(s, args, actor, catalog.reconcile(s))
        if action == 'track':
            return _track(s, args, actor, folder)
        if action in ('authorize', 'takeover'):
            return work.user_action(s, action, args, actor)
        if action == 'cleanup':
            return storage.clean(s, args, actor, user)
        if action in EDITS:
            return work.operation(s, action, args, actor, folder, reviewers is not None)
        return _metadata(s, action, args, actor)


def main(*, confirmed=False):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', nargs='?', choices=ACTIONS)
    p.add_argument('--root', type=Path, default=Path.cwd())
    p.add_argument('--state', type=Path, help='工程外的 Guide 验收目录')
    p.add_argument('--args', help='JSON 对象；- 表示标准输入')
    p.add_argument('--query', help='中文名、别名、文件路径或资源 ID')
    p.add_argument('--asset')
    p.add_argument('--work')
    p.add_argument('--version', type=int, help='read：已保留的版本号')
    p.add_argument('--path', help='read：已登记的逻辑文件路径')
    p.add_argument('--offset', type=int)
    p.add_argument('--limit', type=int)
    p.add_argument('--session', default=os.getenv('DSH_SESSION_ID', 'local'))
    p.add_argument('--agent', default='lead')
    p.add_argument('--host', action='store_true', help=argparse.SUPPRESS)
    ns = p.parse_args()
    if ns.host:
        data = json.load(sys.stdin)
        require(data.get('user', False) is confirmed, '人工操作必须由 DSH 用户命令二次确认')
        return execute(ns.root, data['action'], data['args'], actor=data['actor'], state=data.get('state'),
                       user=confirmed, reviewers=data.get('reviewers', []))
    if not ns.action:
        p.error('请选择操作')
    args = json.load(sys.stdin) if ns.args == '-' else json.loads(ns.args or '{}')
    require(isinstance(args, dict), 'args 必须为 JSON 对象')
    args.update({k: v for k in ('query', 'asset', 'work', 'version', 'path', 'offset', 'limit')
                 if (v := getattr(ns, k)) is not None})
    manual = human_only(ns.action, args)
    if manual:
        require(sys.stdin.isatty() and sys.stdout.isatty(), '此操作必须由用户在交互终端或 DSH 原生命令中确认')
        preview = {'authorize': 'plan', 'takeover': 'plan', 'cleanup': 'cleanup', 'repair': 'scan'}.get(ns.action)
        if preview:
            plan = execute(ns.root, preview, {**args, 'apply': False, 'adopt': False})
            require(plan['plan'] == args.get('plan'), '请先查看最新预览并传入 plan 摘要')
            print(json.dumps(plan, ensure_ascii=False, indent=2), file=sys.stderr)
        require(input(f'{ns.root.resolve()} {ns.action} {args} 确认请输入 CONFIRM：') == 'CONFIRM', '用户未确认')
    actor = dict(agent=ns.agent, session=ns.session, task=ns.state.name if ns.state else 'local')
    return execute(ns.root, ns.action, args, state=ns.state, actor=actor, user=manual)


def run(*, confirmed=False):
    try:
        print(json.dumps(main(confirmed=confirmed), ensure_ascii=False, indent=2))
    except (ValueError, TypeError, KeyError, OSError, IndexError, zlib.error) as exc:
        print(json.dumps({'error': str(exc)}, ensure_ascii=False))
        sys.exit(2)


if __name__ == '__main__':
    run()
