"""Read asset bytes without a lease, a saved copy, or a catalog transaction."""
from __future__ import annotations

import base64
import codecs
import hashlib
import os
from pathlib import Path
import stat

from .catalog import disk_time, editing, public_lock, resolve, version_time
from .storage import unpack
from .store import digest, key, relative, require
from .work import candidate_file, dirty, staged


class _Page:
    """Keep only the requested byte span while verifying the whole file or archive."""
    def __init__(self, offset, limit):
        self.offset, self.end = offset, offset + limit
        self.data, self.size = bytearray(), 0

    def write(self, block):
        start = max(0, self.offset - self.size)
        stop = min(len(block), self.end - self.size)
        if start < stop:
            self.data.extend(block[start:stop])
        self.size += len(block)

    def result(self, encoding):
        require(self.offset <= self.size, 'offset 超过文件长度')
        data = bytes(self.data)
        text = None
        if encoding != 'base64' and b'\0' not in data:
            try:
                # Do not split a multibyte character across normal text pages.
                decoded, length = codecs.utf_8_decode(data, 'strict', self.end >= self.size)
                if length or not data:
                    text, data = decoded, data[:length]
            except UnicodeDecodeError:
                pass
        if text is None:
            require(encoding != 'utf8', '不是完整 UTF-8 字符，请用上页 nextOffset、增大 limit 或选择 base64')
            text = base64.b64encode(data).decode('ascii')
            encoding = 'base64'
        else:
            encoding = 'utf8'
        end = self.offset + len(data)
        return dict(content=text, encoding=encoding, size=self.size, offset=self.offset, bytes=len(data),
                    nextOffset=end if end < self.size else None)


def _disk(path, page):
    def identity(info):
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, '读取仅限独立普通文件，不能经过链接')
        # Windows can report creation time for path ctime and change time for fd ctime.
        return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns

    before = identity(path.lstat())
    h = hashlib.sha256()
    with path.open('rb') as stream:
        opened = os.fstat(stream.fileno())
        require(before == identity(opened), '打开期间文件已变，请重读')
        for block in iter(lambda: stream.read(256 * 1024), b''):
            h.update(block)
            page.write(block)
        after = path.lstat()
        final = os.fstat(stream.fileno())
        require(before == identity(final) == identity(after) and opened.st_ctime_ns == final.st_ctime_ns
                and page.size == after.st_size,
                '读取期间文件已变，请重读')
    return h.hexdigest(), after.st_mtime


def _select(s, a, args):
    version, work = args.get('version'), args.get('work')
    require(type(args.get('disk', False)) is bool, 'disk 必须为布尔值')
    require(sum((version is not None, work is not None, args.get('disk', False))) <= 1,
            'version、work、disk 只能选一种，默认读当前登记版')
    if work is not None:
        pair = next(((o, g) for o, g in editing(s, a['id']) if o['id'] == work), None)
        require(pair, '工作单中没有该资产的在途工作稿；已发布请读对应版本')
        order, group = pair
        require(group.get('ready'), '工作稿尚未提取完成；可直接读取登记版')
        target = group['targets'][a['id']]
        return 'work', target['version'], target['files'], public_lock(order, group)
    if version is not None:
        require(type(version) is int and version >= 0, 'version 须为非负整数')
        row = next((h for h in a['history'] if h['version'] == version), None)
        require(row and not row.get('pruned'), '找不到此版本或正文已回收，请查 history')
        return 'history', version, row['files'], None
    return 'disk' if args.get('disk') else 'current', a['version'], a['files'], None


def _choice_time(s, f, lock, when):
    if not f['selected']:
        return when
    if lock['state'] == 'taken' and f.get('protected'):
        return f.get('protectedAt') if f['protected'] != f['sha256'] else when
    if f['role'] == 'native' and lock['state'] not in ('editing', 'rework'):
        if f.get('observed', f['sha256']) != f['sha256']:
            return f.get('observedAt')
        return when if f['sha256'] else None
    path = candidate_file(s, f)
    if f.get('fresh') and path != staged(s, f):
        return when
    return when if f['sha256'] and digest(path) == f['sha256'] else disk_time(path)


def read_asset(s, args):
    """Resolve a catalog entry first. A request path is a selector, never an arbitrary file to open."""
    ref = args.get('asset') or args.get('query')
    a = resolve(s, ref)
    view, version, files, lock = _select(s, a, args)
    when = version_time(a, version)
    result = dict(id=a['id'], name=a['name'], type=a['type'], status=a['status'], readOnly=True, view=view, version=version,
                  updatedAt=when, assetUpdatedAt=a['modified']['time'], versionUpdatedAt=when,
                  working=[public_lock(o, g) for o, g in editing(s, a['id'])])
    if lock:
        result.update(work=lock['work'], state=lock['state'])
    offset, limit = args.get('offset', 0), args.get('limit', 8192)
    require(type(offset) is int and offset >= 0 and type(limit) is int and 1 <= limit <= 65536,
            '读取按字节计，offset 须非负，limit 为 1–65536')
    encoding = args.get('encoding', 'auto')
    require(encoding in ('auto', 'utf8', 'base64'), 'encoding 请选择 auto、utf8 或 base64')
    if 'path' in args:
        logical = relative(args['path'])
        files = [f for f in files if f['path'] == logical]
        require(files, '该版本没有此文件，请按返回的逻辑 path 选择')
    elif ref != a['id']:
        exact = [f for f in files if key(ref.replace('\\', '/')) in
                 (key(f['path']), key(s.file(f['path']).as_posix()))]
        if exact:
            files = exact
        elif any(key(ref.replace('\\', '/')) in (key(f['path']), key(s.file(f['path']).as_posix())) for f in a['files']):
            raise ValueError('该版本没有此文件，请用资产 ID 查询当时的文件清单')
    if len(files) != 1:
        choices = []
        for item in files:
            timestamp = when
            if lock:
                timestamp = _choice_time(s, item, lock, when)
            elif view == 'disk':
                timestamp = disk_time(s.file(item['path']))
            choices.append(dict(path=item['path'], role=item['role'], updatedAt=timestamp))
        return dict(result, files=choices, selectPath=True,
                    updatedAt=max((c['updatedAt'] for c in choices if c['updatedAt'] is not None), default=when))
    f, = files
    path = s.file(f['path'])
    expected = f['sha256']
    source = 'file'
    if lock:
        if f.get('protected') and lock['state'] == 'taken':
            expected, source = f['protected'], 'snapshot'
        elif f['selected'] and f.get('copy'):
            require(f['copy'].startswith(lock['work'] + '/'), '工作稿路径不属于指定工作单')
            draft = staged(s, f)
            if f.get('fresh') and not draft.exists() and expected:
                source = 'base'
            else:
                path, expected, source = draft, None, 'copy'
        elif f['selected'] and f['role'] == 'native':
            expected, source = f.get('observed', expected), 'native'
            if lock['state'] in ('editing', 'rework') and a['version'] == version:
                expected = None  # allow inspecting a live save before its editor receipt arrives
            else:
                require(expected, '该工作单没有可核实的托管稿，查看当前磁盘请指定 disk:true')
        else:
            source = 'base'
    elif view == 'disk':
        expected = None
    if expected is None and source in ('file', 'base') and view != 'disk':
        raise ValueError('此文件还没有登记正文，查 status 后指定 work 读取工作稿')
    page = _Page(offset, limit)
    sha, changed_at = None, None
    if source != 'snapshot':
        try:
            sha, changed_at = _disk(path, page)
        except FileNotFoundError:
            pass
    if expected and (source == 'snapshot' or sha != expected):
        # An auto-saving editor may already have replaced the file at its normal location.
        # Never silently substitute those bytes for a known version or an earlier draft.
        if source == 'native':
            result['warning'] = '磁盘内容与本单记录不符，仅返回本单最后可核实的快照。查看磁盘请指定 disk:true'
            if 'observed' not in f:
                source = 'base'
        elif view == 'current':
            result['warning'] = '磁盘与登记版不同，读取已校验的登记快照。' if sha else '磁盘缺件，读取已校验的登记快照。'
        obj = s.object(expected)
        require(obj.is_file(), '对应版本正文未保留或文件已在外部变化；查 inspect，读磁盘现状可指定 disk:true')
        require(obj.stat().st_nlink == 1, '归档不能经过硬链接')
        page = _Page(offset, limit)
        unpack(s, expected, page)
        if source == 'snapshot' and expected != f['sha256']:
            when = f.get('protectedAt')
        elif source == 'native' and expected != f['sha256']:
            when = f.get('observedAt')
        result['snapshot'] = True
        sha = expected
    else:
        require(sha is not None, '文件缺失或尚未写入，请查 status')
        result['location'] = str(path)
        result['diskUpdatedAt'] = changed_at
        if view == 'disk' or (lock and sha != f['sha256']):
            when = changed_at
        if source == 'native' and sha != f.get('observed', f['sha256']):
            result['unverified'] = True
    if 'sha256' in args:
        require(args['sha256'] == sha, '正文摘要已变化，请从头重读，勿拼接不同版本')
    result.update(path=f['path'], role=f['role'], source=source, sha256=sha, updatedAt=when,
                  **page.result(encoding))
    if lock or view == 'disk':
        result['changed'] = sha != f['sha256']
    return result


def annotate_rows(s, rows, groups):
    """Decorate only public results, never the bytes signed for approval, linking or publishing."""
    locks = {aid: group for group in groups for aid in group['base']}
    originals = {aid: group for group in s.orders[groups[0]['work']]['groups'].values()
                 if group['state'] not in ('committed', 'released') for aid in group['targets'] if aid in locks}
    targets = {(aid, f['path']): f for aid, group in originals.items() for f in group['targets'][aid]['files']}
    for row in rows:
        aid = row['asset']
        lock = locks[aid]
        base = version_time(s.assets[aid], lock['base'][aid])
        path = Path(row['copy']) if row['copy'] else s.file(row['path'])
        row['versionUpdatedAt'] = base
        row['updatedAt'] = disk_time(path) if row['changed'] else base
        if row['current'] != row['base']:
            row['diskUpdatedAt'] = disk_time(s.file(row['path']))
        if row['role'] == 'native' or lock['state'] == 'taken':
            f = targets[aid, row['path']]
            known = f.get('observed', f['sha256'])
            if lock['state'] == 'taken' and f.get('protected'):
                known = f['protected']
                row['snapshot'] = True
            if row['role'] == 'native' and row['current'] != known:
                row['unverified'] = True
            if row.get('snapshot') or row['role'] == 'native' and lock['state'] not in ('editing','rework'):
                row['sha256'] = known
                row['changed'] = known != row['base']
                row['updatedAt'] = _choice_time(s, f, lock, base)
                if not known:
                    row['updatedAt'] = None
    if len(groups) == 1 and 'dirty' in groups[0]:
        groups[0]['dirty'] = dirty(s, next(iter(originals.values())), rows)
    return max((r['updatedAt'] for r in rows if r['updatedAt'] is not None), default=None)


def annotate_query(s, action, result):
    if action == 'plan':
        result['updatedAt'] = annotate_rows(s, result['files'], result['groups'])
        result['overwrites'] = [r['path'] for r in result['files'] if r['base'] and r['selected'] and r['changed']]
    elif action == 'status':
        for order in result['items']:
            for g in order['groups']:
                if 'files' in g:
                    g['updatedAt'] = annotate_rows(s, g['files'], [g])
            order['updatedAt'] = max((g['updatedAt'] for g in order['groups'] if g.get('updatedAt') is not None),
                                     default=order['recent'][-1]['time'])
    elif action == 'scan':
        for section in ('files', 'added', 'changed', 'moves', 'missing'):
            for row in result.get(section, []):
                row['updatedAt'] = disk_time(s.file(row.get('to', row['path'])))
    return result
