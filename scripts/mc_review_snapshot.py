"""Only status may reuse a digest, and only with a verified file version.

Ordinary timestamps (even ctime) can coincide across rapid writes. Without a
readable Windows USN record we always hash the content, as do all gate scans.
"""
import os
import re
import stat

if __package__:
    from .mc_assets.scope import private_dirs
    from .mc_assets.store import HASH_BLOCK as _BLOCK, file_digest as digest
else:
    from mc_assets.scope import private_dirs
    from mc_assets.store import HASH_BLOCK as _BLOCK, file_digest as digest


SKIP = {'.git', '.gradle', '.idea', '.venv', '__pycache__', 'node_modules', '.pytest_cache'}
RUN_OUTPUTS = {'logs', 'saves', 'screenshots', 'crash-reports', '.fabric', '.mixin.out', 'server-resource-packs'}
RUN_FILES = {'options.txt', 'servers.dat', 'servers.dat_old', 'usercache.json', 'usernamecache.json', 'command_history.txt'}
SOURCE_DIRS = {'src', 'resources', 'assets', 'data', 'minecraft-tests', 'test', 'tests'}
_ROOT_OUTPUTS = {'build', 'out', 'run', 'runs', 'target', 'dist'}


if os.name == 'nt':
    import ctypes
    import struct

    _kernel = ctypes.WinDLL('kernel32')
    _kernel.CreateFileW.restype = ctypes.c_void_p

    def _usn(path, ino):
        # Windows st_ctime 常为创建时间，NTFS ChangeTime 也会在同一时钟刻度内重复。
        # 只读、仅共享读，不跟随末端链接；有写入者或无日志时由调用者重读内容。
        handle = ctypes.c_void_p(_kernel.CreateFileW(str(path), 0x80000000, 1, None, 3, 0x00200000, None))
        if handle.value == ctypes.c_void_p(-1).value:
            return None
        try:
            data, size = ctypes.create_string_buffer(1024), ctypes.c_ulong()
            # FSCTL_READ_FILE_USN_DATA 无输入缓冲时按 USN_RECORD_V2 返回。
            ok = _kernel.DeviceIoControl(handle, 0x900EB, None, 0, data, len(data), ctypes.byref(size), None)
            if ok and size.value >= 60:
                length, major, file_id, usn = struct.unpack_from('<IH2xQ8xq', data)
                if 60 <= length <= size.value and major == 2 and file_id == ino and usn > 0:
                    return usn
        finally:
            _kernel.CloseHandle(handle)


def _signature(path, entry=None):
    s = entry.stat(follow_symlinks=False) if entry is not None and os.name != 'nt' else path.lstat()
    if not stat.S_ISREG(s.st_mode):
        raise ValueError('扫描期间文件类型已变：' + str(path))
    return [s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_nlink]


def _version(path, signature):
    dev, ino, size = signature[:3]
    # 一个读块即可核实的小文件无需重复打开查询版本或另存一份台账摘要。
    if os.name == 'nt' and size > _BLOCK and dev and ino:
        return _usn(path, ino)


def _walk(root, run_dirs, private):
    game_dirs = {root / d for d in run_dirs}
    pending = [root]
    while pending:
        folder = pending.pop()
        if folder != root:
            # Recheck just before descent: a directory enumerated earlier can now be a link.
            info = folder.lstat()
            if not stat.S_ISDIR(info.st_mode) or (os.name == 'nt' and
                                                  info.st_reparse_tag == stat.IO_REPARSE_TAG_MOUNT_POINT):
                continue
        under_source = bool(SOURCE_DIRS.intersection(folder.relative_to(root).parts))
        game = folder != root and not under_source and (
            folder.name == 'run' or folder.parent.name == 'runs' or folder in game_dirs)
        children, module = [], False
        with os.scandir(folder) as entries:
            for entry in entries:
                name = entry.name
                if entry.is_dir(follow_symlinks=False):
                    if name in SKIP or game and name in RUN_OUTPUTS or folder == root and name in _ROOT_OUTPUTS:
                        continue
                    child = folder / name
                    if child not in private:
                        children.append(child)
                else:
                    if not under_source and name in ('build.gradle', 'build.gradle.kts'):
                        module = True
                    if not (game and name in RUN_FILES) and entry.is_file(follow_symlinks=False):
                        yield folder / name, entry
        pending.extend(c for c in children if not (module and c.name == 'build'))


def snapshot(root, tracked, run_dirs=(), *, private=None, cache=None, reuse=False):
    """Return raw project hashes; publish a new per-ledger cache only after a complete scan."""
    if not root.is_dir():
        raise ValueError('找不到工程')
    files, next_cache, linked = {}, {}, {}

    def capture(key, path, entry=None):
        signature = _signature(path, entry)
        version = _version(path, signature) if cache is not None else None
        row = cache.get(key) if version and reuse else None
        identity = tuple(signature) + (version,) if signature[-1] > 1 and all(signature[:2]) else None
        if identity in linked:
            value = linked[identity]
        elif (isinstance(row, list) and row[:-1] == signature + [version] and isinstance(row[-1], str)
              and re.fullmatch('[0-9a-f]{64}', row[-1])):
            value = row[-1]
        else:
            value = digest(path)
            if signature != _signature(path) or version and version != _version(path, signature):
                raise ValueError('扫描期间文件已变，请重试：' + key)
        files[key] = value
        if identity:
            linked[identity] = value
        if version:
            next_cache[key] = signature + [version, value]

    for path, entry in _walk(root, run_dirs, private_dirs(root) if private is None else private):
        capture(path.relative_to(root).as_posix(), path, entry)
    explicit = {}
    for key in tracked:
        if key.startswith('@library/'):
            continue  # 外挂库只在核实项目映射后按件读取。
        path = (root / key).resolve()
        if root not in path.parents:
            raise ValueError('跟踪文件越出工程：' + key)
        original = path.relative_to(root).as_posix()
        if original in files:
            files[key] = files[original]
        elif original in explicit:
            files[key] = explicit[original]
        elif path.is_file():
            capture(key, path)
            explicit[original] = files[key]
        else:
            files[key] = None
    if cache is not None and cache != next_cache:
        cache.clear()
        cache.update(next_cache)
    return files
