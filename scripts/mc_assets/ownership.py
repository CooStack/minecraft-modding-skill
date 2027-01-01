"""File-level ownership for publication and retention, including pre-catalog Guide work."""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import re

from .store import checked, digest, stamp


AGENT_ORIGINS = {'agent-commit', 'agent-write', 'legacy-delivery'}


def _cache():
    return Path.home() / '.cache/minecraft-guide'


def _old_texture(folder, ledger, row):
    """Old ledgers lack write events. Match a changed delivery, author and independent signed receipt."""
    # A new review of an imported file must never turn it into an AI original.
    authors = row.get('authors', [])
    if ('startedAt' in ledger or row.get('status') != 'PASS' or not isinstance(authors, list) or not authors
            or not all(isinstance(a, str) and a.strip() for a in authors)):
        return
    core = next((r for r in reversed(ledger['history']) if r['id'] == 'core.verify'), None)
    if (not core or core['status'] != 'PASS' or core['revision'] != ledger['revision'] or
            ledger.get('missing') or ledger.get('blocked') or ledger.get('pending')):
        return
    completed = datetime.fromisoformat(core['time']).timestamp()
    if completed < datetime.fromisoformat(row['time']).timestamp():
        return
    reader = row.get('textureReviewer')
    receipt = Path(row['textureReview'])
    if (not reader or reader in {'lead', 'main', 'self', *(a.strip().casefold() for a in authors)}
            or reader not in row.get('textureSigned', {}).values()
            or receipt.parent != folder or checked(folder, receipt.name) != receipt or not receipt.is_file()
            or receipt.stat().st_size > 4 * 1024 * 1024 or row['evidence'].get(str(receipt)) != digest(receipt)
            or core['evidence'].get(str(receipt)) != row['evidence'][str(receipt)]):
        return
    data = json.loads(receipt.read_bytes())
    if data.get('method') != 'subagent' or data['reviewer'].strip().casefold() != reader:
        return
    changed = (set(ledger.get('changed', [])) & set(ledger.get('risks', {}).get('risk.texture', []))) - set(ledger['tracked'])
    # Old signing keys included rule hashes that change on upgrades. Check the intact receipt,
    # each item's file digest and the separate completion report instead of re-signing it.
    if (not data.get('items') or len(data['items']) != len(row['textureSigned'])
            or not all(re.fullmatch('[a-f0-9]{64}', k) for k in row['textureSigned'])):
        return
    # Require the final check to bind both the independent receipt and a separate frozen manifest.
    delivered = set()
    for name, frozen in core['evidence'].items():
        path = Path(name)
        if (path.parent == folder and path != receipt and path.suffix.lower() == '.json' and
                checked(folder, path.name) == path and path.is_file() and path.stat().st_size <= 4 * 1024 * 1024
                and digest(path) == frozen):
            manifest = json.loads(path.read_bytes())
            if isinstance(manifest, dict):
                for field in ('resources', 'manifest', 'inputs'):
                    if isinstance(manifest.get(field), dict):
                        delivered.update((p, h) for p, h in manifest[field].items() if isinstance(h, str))
    for item in data['items']:
        path, sha = item['asset'], item['sha256']
        packaged = path.partition('/resources/')[2] or path
        if (path not in changed or ledger['baseline'].get(path) == sha or item.get('reuse')
                or not re.fullmatch('[a-f0-9]{64}', sha)
                or path in ledger['baseline'] and not re.fullmatch('[a-f0-9]{64}', ledger['baseline'][path])
                or not ({(path, sha), (packaged, sha)} & delivered)
                or not all(isinstance(item.get(k), str) and item[k].strip() for k in ('blind', 'reference'))
                or not all(item[k]['verdict'] == 'PASS' for k in ('identity', 'material', 'style'))):
            continue
        view = folder / item['view']
        if (view.is_relative_to(folder) and checked(folder, view.relative_to(folder).as_posix()) == view and view.is_file()
                and row['evidence'].get(str(view)) == digest(view)):
            yield path, sha, completed, 'legacy-delivery', ledger['baseline'].get(path)


def preserve_legacy_delivery(state):
    """只冻结回执机制启用前的交付范围，旧证据仍须逐次核对。"""
    if 'startedAt' not in state and any(row.get('textureSigned') for row in state['history']):
        fields = ('revision', 'changed', 'risks', 'missing', 'blocked', 'pending')
        state['legacyDelivery'] = {key: state[key] for key in fields if key in state}
        state['legacyDelivery'].update(count=len(state['history']), tracked=state['tracked'].copy())


def _prior_deliveries(s):
    """Consult only Guide's own local records. Filter by project before reading the body."""
    from .ledger import read
    from .storage import receipts
    cache = _cache()
    if not cache.is_dir() or cache.resolve() != cache or cache.is_relative_to(s.root):
        return
    root_field = json.dumps(str(s.root), ensure_ascii=False).encode('utf8')
    for folder in cache.iterdir():
        if not re.fullmatch(r'[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}', folder.name):
            continue
        try:
            database = checked(cache, folder.name + '/review.sqlite')
            writes = checked(folder, 'writes.jsonl')
            if not database.is_file():
                file = checked(folder, 'review.json')
                if not file.is_file() or file.stat().st_size > 32 * 1024 * 1024:
                    continue
                with file.open('rb') as stream:
                    header = stream.read(4096)
                if not re.match(rb'\s*\{\s*"root"\s*:\s*' + re.escape(root_field) + rb'\s*,', header):
                    continue
                if not writes.is_file() and (b'"startedAt"' in header or b'"textureSigned"' not in _history_prefix(file)):
                    continue
            ledger = read(folder, s.root, legacy_only=not writes.is_file())
            if ledger is None:
                continue
            for write in receipts(folder, 'writes.jsonl'):
                path = Path(write['path'])
                if not path.is_absolute() or not path.is_relative_to(s.root):
                    continue
                name = path.relative_to(s.root).as_posix()
                if not (write.get('agent') and write.get('session') and isinstance(write.get('sha256'), str) and
                        re.fullmatch('[a-f0-9]{64}', write['sha256']) and isinstance(write.get('time'), (int, float))
                        and write['time'] >= ledger.get('startedAt', float('inf'))):
                    continue
                if write.get('created') is True and name not in ledger['baseline']:
                    yield name, write['sha256'], write['time'], 'agent-write', None
                elif isinstance(write.get('before'), str) and re.fullmatch('[a-f0-9]{64}', write['before']):
                    yield name, write['sha256'], write['time'], 'agent-write', write['before']
            if database.is_file() and 'legacyDelivery' in ledger:
                original = ledger['legacyDelivery']
                ledger = dict(original, baseline=ledger['baseline'], history=ledger['history'][:original['count']])
            if 'startedAt' not in ledger:
                last = next((r for r in reversed(ledger['history']) if r['id'] == 'risk.texture'), None)
                if last:
                    yield from _old_texture(folder, ledger, last)
        except (OSError, ValueError, TypeError, KeyError, AttributeError, RecursionError, OverflowError):
            # An inaccessible or malformed archive supplies no authority.
            continue


def _history_prefix(file):
    # History precedes the full source snapshot. Avoid parsing megabytes of unrelated baseline data.
    with file.open('rb') as stream:
        return stream.read(1024 * 1024).partition(b'\n  "baseline":')[0]


def _prior(s, name, sha, before):
    if not hasattr(s, '_prior_origins'):
        s._prior_origins = {}
        try:
            # A reviewed edit of a pre-existing user file is not a creation. Walk forward
            # from an empty target through exact same-path byte transitions, in time order.
            for path, content, when, source, base in sorted(_prior_deliveries(s), key=lambda r: r[2]):
                if base is None or (path, base) in s._prior_origins:
                    s._prior_origins.setdefault((path, content), (when, source))
        except OSError:
            pass
    when, source = s._prior_origins.get((name, sha), (None, None))
    return source if when is not None and when <= before else 'protected'


def origin(s, asset, file, version=None):
    """Only manager-created metadata counts; never trust an action's tags, role or claimed author."""
    if not file['sha256']:
        return 'new'
    if 'origin' in file:
        return file['origin'] if file['origin'] in AGENT_ORIGINS else 'protected'
    name, sha = file['path'], file['sha256']
    if file.get('added') and 'introduced' in file:
        return _prior(s, name, sha, file['introduced'])
    # Reconstruct old publications from the prior work order, not the new editor's identity.
    for revision in reversed(asset['history']):
        if version is not None and revision['version'] > version:
            continue
        previous = next((f for f in revision['files'] if f['path'] == name), None)
        if not previous or previous['sha256'] != sha:
            return 'protected'
        if 'origin' in previous:
            return previous['origin'] if previous['origin'] in AGENT_ORIGINS else 'protected'
        if revision['action'] == 'repair':
            change = next((c for c in revision['changes'] if c.get('to', c['path']) == name), None)
            if change:
                if not change.get('to') or change['before'] != sha:
                    return 'protected'
                name = change['path']
        elif revision['action'] == 'commit':
            order = s.orders.get(revision.get('work'))
            if not order or revision.get('acceptance', {}).get('status') != 'PASS':
                return 'protected'
            target = next((g['targets'][asset['id']] for g in order['groups'].values()
                           if g['state'] == 'committed' and g.get('published') and asset['id'] in g['targets']
                           and g['targets'][asset['id']]['version'] + 1 == revision['version']), None)
            prior = next((f for f in target['files'] if f['path'] == name), None) if target else None
            if not prior:
                return 'protected'
            if prior['sha256'] != sha:
                if not prior['selected'] or not any(c['asset'] == asset['id'] and c['path'] == name and
                        c['work'] == order['id'] and c['before'] == prior['sha256'] and c['sha256'] == sha
                        for c in s.db['changes']):
                    return 'protected'
                sha = prior['sha256']
                if not sha:
                    return 'agent-commit'
        elif revision['action'] in ('register', 'create'):
            return _prior(s, name, sha, revision['time'])
        else:
            return 'protected'
    return 'protected'


def governed(s, aid, file):
    a = s.assets[aid]
    if a['history'] and a['history'][-1].get('keep') and file['sha256'] and not file.get('added'):
        return 'protected'
    return origin(s, a, file)


def published_origin(s, asset, file):
    """A one-off approval never transfers control of an imported original to an agent."""
    return origin(s, asset, file) if file['sha256'] else 'agent-commit'


def native_locked(s, group, aid, f):
    """Only an explicitly selected, protected auto-saving file needs a decision before editing."""
    return (f['selected'] and f['role'] == 'native' and f['sha256'] and
            f.get('editPermit') != stamp([group['epoch'], aid, f['path'], f['sha256']]) and
            governed(s, aid, f) == 'protected')


def approval_rows(s, group, rows):
    """Preview, review and commit share this decision. A conflict is not an approval request."""
    needs, edits = [], []
    for row in rows:
        if not (row['selected'] and row['base'] and row['sha256']):
            continue
        target = group['targets'][row['asset']]
        f = next(x for x in target['files'] if x['path'] == row['path'])
        if row['current'] != f.get('observed', row['base']):
            continue
        if f['role'] == 'native':
            if (row['changed'] or f.get('prepareEdit')) and native_locked(s, group, row['asset'], f):
                (needs if row['changed'] else edits).append(row)
        elif row['changed'] and governed(s, row['asset'], f) == 'protected':
            needs.append(row)
    # Existing human confirmations are still bound to their original full plan.
    if needs and (group.get('approved') == stamp(rows) or group.get('approvedProtected') == stamp(needs)):
        return edits
    return needs + edits
