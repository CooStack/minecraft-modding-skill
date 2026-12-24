"""Minecraft delivery review: local, evidence-backed checklist, not a quality oracle."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from collections import Counter
from contextlib import contextmanager
from datetime import datetime, timezone

if __package__:
    from .mc_review_detect import detect, include_related
else:
    from mc_review_detect import detect, include_related

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'.git', '.gradle', '.idea', '.venv', '__pycache__', 'node_modules', '.pytest_cache'}
STATES = {'PASS', 'FAIL', 'BLOCKED', 'N/A'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def token(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def load_catalog():
    result = {}
    for name in ('art', 'game'):
        table = json.loads((ROOT / 'assets/review' / (name + '.json')).read_text(encoding='utf8'))
        require(not result.keys() & table.keys(), '重复领域')
        result.update(table)
    for category, group in result.items():
        guide = ROOT / group['guide'].split('#')[0]
        require(guide.is_file() and group['checks'], '缺指导或检查项：' + category)
    return result


def categories(raw, catalog):
    keys = [s.strip() for s in raw.split(',')] if raw else []
    require(set(keys) <= catalog.keys(), '未知类别：' + ','.join(sorted(set(keys) - catalog.keys())))
    return keys


def checklist(catalog, scope):
    rows = {}
    for group in sorted(scope):
        for name, title in catalog[group]['checks'].items():
            rows[group + '.' + name] = title
    return rows


def fail_scan(error):
    raise error


def snapshot(root, tracked):
    require(root.is_dir(), '找不到工程')
    files = {}
    for base, dirs, names in os.walk(root, onerror=fail_scan):
        folder = Path(base)
        dirs[:] = [d for d in dirs if d not in SKIP and not (folder / d).is_symlink()
                   and not (folder == root and d in {'build', 'out', 'run', 'runs', 'target', 'dist'})]
        for name in names:
            path = folder / name
            if not path.is_symlink() and path.is_file():
                files[path.relative_to(root).as_posix()] = digest(path)
    for key in tracked:
        path = root / key
        files[key] = digest(path) if path.is_file() else None
    return files


def refresh(state, catalog):
    root = Path(state['root'])
    files = snapshot(root, state['tracked'])
    changed = {k for k in state['baseline'].keys() | files.keys() if state['baseline'].get(k) != files.get(k)}
    changed.update(state['tracked'])
    reasons = detect(state['prompt'], [root / k for k in sorted(changed)
                                       if not (root / k).is_symlink() and root in (root / k).resolve().parents])
    for key, why in reasons.items():
        require(key in catalog, '无验收清单：' + key)
        state['scope'][key] = sorted(set(state['scope'].get(key, [])) | set(why))
    include_related(state['scope'])
    checks = checklist(catalog, state['scope'])
    checks.update(state['extra'])
    guides = {g: catalog[g]['guide'] for g in state['scope']}
    fingerprint = token([files, state['generation'], state['prompt'], state['tracked'], checks, guides,
                     {g: digest(ROOT / guide.split('#')[0]) for g, guide in guides.items()}])
    if state.get('fingerprint') != fingerprint:
        state['revision'] = token([state.get('revision'), fingerprint])
        state['fingerprint'] = fingerprint
    state['changed'] = sorted(changed)
    state['missing'] = sorted(k for k in state['tracked'] if not files.get(k))
    state['guides'] = guides
    # Never drop an old obligation when the catalog changes.
    state['checks'].update(checks)


def evidence(paths, folder):
    require(isinstance(paths, list), 'evidence 必须是文件路径列表')
    result = {}
    for name in paths:
        path = (folder / name).resolve()
        require(path.is_file() and path.stat().st_size > 0, '证据缺失或为空：' + str(path))
        result[str(path)] = digest(path)
    return result


def record(state, data, folder):
    require(data['revision'] == state['revision'], '版本已变，请先读 status 并重新验证')
    require(isinstance(data['results'], list) and data['results'], '缺少逐项结果')
    seen = set()
    for row in data['results']:
        key, status = row['id'], row['status']
        require(key in state['checks'] and key not in seen, '未知或重复检查项：' + key)
        seen.add(key)
        require(status in STATES and isinstance(row['note'], str) and row['note'].strip(), '需有效状态和实测结论或原因')
        proof = evidence(row.get('evidence', []), folder)
        require(str(folder / 'review.json') not in proof, '审查台账不能自证')
        if status == 'PASS':
            require(proof, '通过须提供独立证据文件')
        if status == 'N/A':
            require(not key.startswith('core.') and proof, '核心项不可豁免；不适用须提供范围依据文件')
        state['history'].append(dict(id=key, status=status, note=row['note'], evidence=proof,
                                     revision=state['revision'], time=datetime.now(timezone.utc).isoformat()))


def report(state):
    latest = {r['id']: r for r in state['history']}
    checks, hashes = {}, {}
    for key, title in state['checks'].items():
        row = latest.get(key, {})
        status = row.get('status', 'PENDING')
        if row and row['revision'] != state['revision']:
            status = 'STALE'
        for path, expected in row.get('evidence', {}).items():
            if path not in hashes:
                hashes[path] = digest(Path(path)) if Path(path).is_file() else None
            if hashes[path] != expected:
                status = 'STALE'
        checks[key] = dict(title=title, **{**row, 'status': status})
    counts = Counter(c['status'] for c in checks.values())
    ready = bool(checks and not state['missing'] and counts.keys() <= {'PASS', 'N/A'})
    return {**{k: state[k] for k in ('root','prompt','revision','scope','guides','changed','missing','replacements')},
            'complete': ready, 'counts': dict(counts), 'checks': checks}


@contextmanager
def exclusive(folder):
    lock = folder / 'review.lock'
    lock.touch(exist_ok=False)
    try:
        yield
    finally:
        lock.unlink()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['list','init','sync','record','status','gate'])
    parser.add_argument('--category', default='')
    parser.add_argument('--stage', choices=['acceptance'], default='acceptance')
    parser.add_argument('--root', type=Path)
    parser.add_argument('--workspace', type=Path, help='DSH 交付检查：核对台账工程归属')
    parser.add_argument('--state', type=Path, help='独立任务目录，必须在工程外')
    parser.add_argument('--prompt', default='')
    parser.add_argument('--file', action='append', default=[], help='工程相对路径，追加跟踪原有或生成的交付物')
    parser.add_argument('--replace-file', action='append', nargs=3, default=[], metavar=('OLD','NEW','REASON'), help='留痕替换已更名的交付物')
    parser.add_argument('--add', action='append', default=[], help='自定义项 name=验收要求')
    parser.add_argument('--invalidate', action='store_true', help='外部环境或未落盘动作变化后强制作废')
    parser.add_argument('--input', type=Path, help='逐项记录 JSON；省略从 stdin 读取')
    args = parser.parse_args(argv)
    catalog = load_catalog()
    groups = categories(args.category, catalog)
    if args.action == 'list':
        scope = {g: [] for g in ['core', *groups]}
        include_related(scope)
        return {'categories': sorted(catalog), 'checks': checklist(catalog, scope),
                'guides': {g: catalog[g]['guide'] for g in scope}}, 0
    require(args.state, '必须指定 --state')
    folder = args.state.resolve()
    path = folder / 'review.json'
    if args.action == 'init':
        require(args.root and args.prompt.strip(), 'init 必须指定 --root 和 --prompt')
        root = args.root.resolve()
        require(root not in folder.parents and root != folder, '任务目录必须在工程外')
        require(not path.exists(), '不得覆盖既有审查，请使用 sync')
        folder.mkdir(parents=True, exist_ok=True)
    else:
        require(path.is_file(), '请先 init')
        require(not args.root, '不能更换工程')
    with exclusive(folder):
        def update():
            if args.action == 'init':
                require(not path.exists(), '任务已存在')
                root = args.root.resolve()
                state = dict(root=str(root), prompt='', scope={'core':['必审']}, baseline=snapshot(root, []),
                             tracked=[], extra={}, checks={}, generation=0, history=[], replacements=[])
            else:
                state = json.loads(path.read_text(encoding='utf8'))
                require(state.pop('checksum', None) == token(state), '台账内容异常，请核对原始记录')
                root = Path(state['root'])
                if args.workspace:
                    workspace = args.workspace.resolve()
                    require(root.resolve() == workspace or workspace in root.resolve().parents, '台账不属于当前工作区')
            if args.action in ('init', 'sync'):
                if args.prompt.strip():
                    state['prompt'] = (state['prompt'] + '\n' + args.prompt).strip()
                state['generation'] += int(args.invalidate)
                for key in groups:
                    state['scope'].setdefault(key, ['手动补充'])
                for old, new, reason in args.replace_file:
                    old_path = (root / old).resolve()
                    key = old_path.relative_to(root).as_posix()
                    require(key in state['tracked'] and not old_path.exists() and reason.strip(), '仅替换已移走的跟踪文件并注明原因')
                    state['tracked'].remove(key)
                    state['replacements'].append(dict(old=key, new=new, reason=reason, revision=state['revision']))
                    args.file.append(new)
                    state['generation'] += 1
                for f in args.file:
                    item = (root / f).resolve()
                    require(item.is_file() and root in item.parents, '需工程内已有产物：' + f)
                    state['tracked'] = sorted(set(state['tracked']) | {item.relative_to(root).as_posix()})
                for entry in args.add:
                    name, _, title = entry.partition('=')
                    require(re.fullmatch('[a-z][a-z0-9_]*',name) and title.strip() and 'extra.'+name not in state['extra'], '自定义项须唯一 name=要求')
                    state['extra']['extra.' + name] = title
            else:
                require(not (args.prompt or args.category or args.file or args.replace_file or args.add or args.invalidate), '增补范围用 sync')
            refresh(state, catalog)
            if args.action == 'record':
                data = args.input.read_text(encoding='utf8') if args.input else sys.stdin.buffer.read().decode('utf8')
                record(state, json.loads(data), folder)
            output = report(state)
            temp = folder / 'review.tmp'
            state['checksum'] = token(state)
            temp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding='utf8')
            temp.replace(path)
            return output, int(args.action == 'gate' and not output['complete'])
        return update()


if __name__ == '__main__':
    try:
        value, code = main()
        print(json.dumps(value, ensure_ascii=False, indent=2))
        sys.exit(code)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print('审查未通过：' + str(exc), file=sys.stderr)
        sys.exit(2)
