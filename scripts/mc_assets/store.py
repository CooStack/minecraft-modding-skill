"""Small crash-safe metadata transactions. No editor holds the catalog mutex."""
from __future__ import annotations

import hashlib
import json
import os
from contextlib import contextmanager
from pathlib import Path, PureWindowsPath
import re
import secrets
import stat
import time
import unicodedata


def require(condition, message):
    if not condition:
        raise ValueError(message)


def key(value):
    return unicodedata.normalize('NFC', value.strip()).casefold()


def code(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(',', ':')).encode()


def stamp(value):
    return hashlib.sha256(code(value)).hexdigest()


HASH_BLOCK = 64 * 1024


def file_digest(path):
    """读取已经确认的普通文件。缺失是错误还是空版本由调用者决定。"""
    with path.open('rb') as stream:
        h = hashlib.sha256()
        for block in iter(lambda: stream.read(HASH_BLOCK), b''):
            h.update(block)
        return h.hexdigest()


def digest(path):
    if not path.exists():
        return None
    require(path.is_file(), f'不是普通文件：{path}')
    return file_digest(path)


def unique(prefix):
    return prefix + secrets.token_hex(8)


def safe_name(value):
    require(isinstance(value, str) and value.strip() and len(value) <= 180, '名称为空或过长')
    return unicodedata.normalize('NFC', value.strip())


def relative(value):
    require(isinstance(value, str) and value and not PureWindowsPath(value).anchor, '请使用工程相对路径')
    text = value.replace('\\', '/')
    for part in text.split('/'):
        require(part and part == part.strip() and not part.endswith('.') and
                not re.search(r'[<>:"|?*\x00-\x1f]', part) and
                not re.fullmatch(r'(?i:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\..*)?', part),
                f'路径含不安全、空或保留段：{value}')
    return text


def checked(base, name):
    """Reject even in-tree links: resolving a changed link must never redirect publication."""
    path = base
    for part in relative(name).split('/'):
        path /= part
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode) and not getattr(info, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT,
                f'路径经过链接：{path}')
    require(path.resolve() == path and path != base, f'路径不属于指定目录：{path}')
    return path


def flush_dir(folder):
    if os.name != 'nt':
        fd = os.open(folder, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(unique('.save-'))
    try:
        with temporary.open('xb') as stream:
            stream.write(code(data))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
        flush_dir(path.parent)
    finally:
        temporary.unlink(missing_ok=True)


@contextmanager
def mutex(path):
    # Advisory byte lock, automatically released on process death. Never unlink the lock inode.
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a+b') as handle:
        handle.seek(0)
        if os.name == 'nt':
            import msvcrt
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX)
        try:
            yield
        finally:
            if os.name == 'nt':
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(handle, fcntl.LOCK_UN)


def _load(path):
    data = json.loads(path.read_bytes())
    require(isinstance(data, dict) and data.get('schema') == 1 and data.pop('checksum', '') == stamp(data),
            f'索引校验异常：{path.name}')
    return data


class Store:
    """One library, multiple projects. Only explicitly configured roots leave the project."""
    def __init__(self, root):
        self.root = Path(root).resolve(strict=True)
        require(self.root.is_dir(), '工程目录不存在')
        config = checked(self.root, '.mod-assets.json')
        cfg = json.loads(config.read_bytes()) if config.is_file() else {}
        require(isinstance(cfg, dict), '资产库配置应为对象')
        self.project = safe_name(cfg.get('project', 'default'))
        base = cfg.get('library', 'mod-assets')
        if Path(base).is_absolute() or '..' in Path(base).parts:
            self.library = (self.root / base).resolve()
            # An untrusted checkout cannot grant access to an arbitrary host directory.
            approved = os.environ.get('MC_ASSET_LIBRARY')
            require(approved and Path(approved).resolve() == self.library and 'project' in cfg,
                    '外部库需用户设置 MC_ASSET_LIBRARY 并指定项目名')
        else:
            self.library = checked(self.root, base)
        require(not self.root.is_relative_to(self.library) and not self.library.is_relative_to(self.root / '.git'),
                '资产库不能覆盖工程或版本管理目录')
        if self.library.is_relative_to(self.root):
            require(not {'resources', 'assets', 'data'}.intersection(map(key, self.library.relative_to(self.root).parts)),
                    '请将资产库放在运行资源目录外')
        self.meta = checked(self.library, '.guide')
        self.temp = checked(self.library, 'Temp')
        self.index = checked(self.meta, 'index.json')
        self.mirror = checked(self.meta, 'recovery.json')
        self.pending = checked(self.meta, 'publish.json')
        self.lock = checked(self.meta, 'catalog.lock')
        self.categories = cfg.get('categories', {})
        require(isinstance(self.categories, dict), 'categories 应为类型到目录的映射')

    def logical(self, path):
        path = Path(path).absolute()
        if path.is_relative_to(self.root):
            return path.relative_to(self.root).as_posix()
        require(path.is_relative_to(self.library), f'越出资产库：{path}')
        return '@library/' + path.relative_to(self.library).as_posix()

    def file(self, name):
        name = relative(name)
        path = checked(self.library, name[9:]) if name.startswith('@library/') else checked(self.root, name)
        require(self.logical(path) == name and path not in (self.library, self.root) and
                not path.is_relative_to(self.temp) and not path.is_relative_to(self.meta) and
                not {'.git', '.pixel-bench', '.mod-assets.json'}.intersection(map(key, Path(name).parts)),
                f'保留路径、非规范路径或工具私有文件：{name}')
        return path

    def temp_file(self, name):
        return checked(self.temp, name)

    @staticmethod
    def library_key(db, name):
        """The same library can reside inside one project and be external to another."""
        mount = db.get('mount', '@library') + '/'
        if key(name).startswith(key(mount)):
            return name[len(mount):]
        return None

    def object(self, sha):
        require(re.fullmatch('[0-9a-f]{64}', sha), '内容标识无效')
        return checked(self.meta, 'objects/' + sha[:2] + '/' + sha)

    def load(self, *, repair=False):
        self.warning = None
        if self.index.exists() or self.mirror.exists():
            try:
                data = _load(self.index)
            except (ValueError, OSError, TypeError) as exc:
                try:
                    data = _load(self.mirror)
                except (ValueError, OSError, TypeError) as second:
                    raise ValueError('主索引与恢复索引均不可读；请先 scan 核对原件，保留现场恢复元数据') from second
                self.warning = f'主索引不可读，已使用恢复索引：{exc}；请 repair'
        else:
            require(not self.pending.exists() and not (self.meta / 'initialized').exists(),
                    '资产索引丢失，先 scan 并恢复索引，不能将原件当作新建')
            data = {'schema': 1, 'generation': 0, 'projects': {}}
        self.data = data
        self.db = data['projects'].setdefault(self.project, {
            'assets': {}, 'orders': {}, 'changes': [], 'policy': {'historyLimit': 5, 'maxBytes': 0, 'autoClean': True},
        })
        mount = self.library.relative_to(self.root).as_posix() if self.library.is_relative_to(self.root) else '@library'
        require(self.db.setdefault('mount', mount) == mount, '同一项目的库路径映射已变，请先核对项目名与迁移清单')
        self.assets = self.db['assets']
        self.orders = self.db['orders']
        self.policy = self.db['policy']
        if repair and self.warning and self.index.is_file():
            # Preserve the damaged bytes for diagnosis, not a second editable project.
            copy = checked(self.meta, unique('damaged-'))
            with copy.open('xb') as f:
                f.write(self.index.read_bytes())
        return self

    def save(self):
        self.data['generation'] += 1
        body = {**self.data, 'checksum': stamp(self.data)}
        write_json(self.index, body)
        write_json(self.mirror, body)
        checked(self.meta, 'initialized').touch(exist_ok=True)

    @contextmanager
    def edit(self, *, repair=False, recover=False):
        with mutex(self.lock):
            self.load(repair=repair)
            require(not self.warning or repair, self.warning)
            require(not self.pending.exists() or recover, '发现中断的发布，请先 recover')
            yield self
            self.save()

    def event(self, actor, action, **details):
        return {'time': time.time(), 'by': dict(actor), 'action': action, **details}
