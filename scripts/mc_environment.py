"""Bounded static project detection and atomic per-session hook delivery."""
from contextlib import closing, contextmanager
import hashlib
from functools import cache
from itertools import chain, islice
import json
import os
from pathlib import Path
import re
import sqlite3
from stat import FILE_ATTRIBUTE_REPARSE_POINT, S_IFDIR, S_IFMT, S_IFREG
import time


# 两端共同维护的仅是工程事实；检测宿主不依赖另一个运行时。
RULES = json.loads((Path(__file__).resolve().parent / 'dsh/project-markers.json').read_bytes())
LIMITS = RULES['limits']
SETTINGS, METADATA, BUILD = RULES['settings'], RULES['metadata'], RULES['build']
MAVEN = next(name for name, fmt in BUILD.items() if fmt == 'maven')
VERSION = RULES['version']
COMMENTS = re.compile(RULES['comments'])
INCLUDE = re.compile(RULES['include'], re.M)
MODULE = re.compile(RULES['module'])
MAVEN_MODULES = re.compile(RULES['mavenModules'])
MAVEN_MODULE = re.compile(RULES['mavenModule'])
VERSIONED = re.compile(RULES['declarations']['dependency']['versioned'], re.I)


def _syntax(text):
    return re.sub(r'\{([a-z]+)\}', lambda m: _syntax(RULES['tokens'][m[1]]), text)


@cache
def _patterns(fmt):
    """仅在缓存未命中且存在该格式声明时才编译；不留工程文本。"""
    sections = {}
    for rule in RULES['declarations'].values():
        for formats, syntax, *fields in rule['syntax']:
            for scope in formats:
                language, _, section = scope.partition('.')
                if language != fmt:
                    continue
                # 先匹配带字面量实参的完整声明；孤立字符串整体跳过，内部不能再起一个调用。
                pattern = re.compile(_syntax(syntax + '|{literal}'), re.I | re.M | re.ASCII)
                recognize = tuple((label, re.compile(expr.replace('{version}', VERSION), re.I | re.ASCII))
                                  for label, expr in rule['recognize'].items())
                sections.setdefault(section, []).append((pattern, fields[0] if fields else None, recognize))
    return sections


def _key(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


@contextmanager
def _cache():
    location = os.getenv('MC_HOOK_CACHE')
    if location and location.lower() == 'off':
        yield None
        return
    folder = Path(location).expanduser() if location else Path.home() / '.cache/minecraft-modding-guide'
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    with closing(sqlite3.connect(folder / 'mc-hook.sqlite', timeout=2)) as db, db:
        db.execute('create table if not exists projects(root primary key, fingerprint, data)')
        db.execute('create table if not exists delivered(session, scope, entry, sent, expires, primary key(session,scope,entry))')
        db.execute('create index if not exists expiration on delivered(expires)')
        yield db


def clear_cache():
    with _cache() as db:
        if db is not None:
            db.execute('delete from projects')
            db.execute('delete from delivered')


def model_workspace(cwd):
    if not cwd:
        return False
    try:
        with os.scandir(cwd) as items:
            return any(item.name.lower().endswith(RULES['modelSuffix']) and item.is_file(follow_symlinks=False)
                       for item in islice(items, LIMITS['entries']))
    except OSError:
        return False


def _read(path):
    try:
        if path:
            flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_NONBLOCK', 0) | getattr(os, 'O_BINARY', 0)
            with os.fdopen(os.open(path, flags), 'rb') as stream:
                return stream.read(LIMITS['bytes']).decode('utf-8-sig', errors='replace')
    except OSError:
        pass
    return ''


def _uncomment(text):
    return COMMENTS.sub(lambda match: match[1] or ' ', text)


def _modules(settings, pom):
    modules = set()
    for source, groups, names, separator in ((settings, INCLUDE, MODULE, ':'), (pom, MAVEN_MODULES, MAVEN_MODULE, '/')):
        for group in groups.finditer(source):
            for name in names.findall(group[group.lastindex]):
                parts = name.strip().split(separator)
                if len(parts) <= LIMITS['depth'] and all(
                        p and not p.endswith(('.', ' ')) and p.lower() != RULES['boundary'] for p in parts):
                    modules.add('/'.join(parts))
    return sorted(modules)


class _Workspace:
    def __init__(self):
        self.entries = {}
        self.poms = {}

    def kind(self, path):
        if path not in self.entries:
            try:
                info = path.lstat()
                link = getattr(info, 'st_file_attributes', 0) & FILE_ATTRIBUTE_REPARSE_POINT
                self.entries[path] = -1 if link else S_IFMT(info.st_mode)
            except FileNotFoundError:
                self.entries[path] = 0
            except OSError:
                self.entries[path] = -1  # 无法核实仓库边界时停止上溯。
        return self.entries[path]

    def settings(self, base):
        return any(self.kind(base / name) == S_IFREG for name in SETTINGS)

    def parents(self, start):
        for base in islice(chain((start,), start.parents), LIMITS['depth']):
            yield base
            if self.kind(base / RULES['boundary']):
                break

    def directory(self, base, name, module=False):
        for part in name.split('/'):
            base /= part
            if (self.kind(base) != S_IFDIR or self.kind(base / RULES['boundary']) or
                    (module and self.settings(base))):
                return None
        return base

    def file(self, base, name):
        parent, _, leaf = name.rpartition('/')
        if parent:
            base = self.directory(base, parent)
        if base and self.kind(base / leaf) == S_IFREG:
            return base / leaf

    def pom(self, base):
        if base not in self.poms:
            self.poms[base] = _read(self.file(base, MAVEN))
        return self.poms[base]

    def owner(self, closest):
        for base in self.parents(closest):
            gradle = self.settings(base)
            if not gradle and not self.file(base, MAVEN):
                continue
            text = '\n'.join(_uncomment(_read(self.file(base, name))) for name in SETTINGS)
            modules = _modules(text, _uncomment(self.pom(base)))
            if base == closest and not gradle and not modules:
                continue
            # 只允许最近的聚合构建收归已声明的子工程；独立嵌套构建就地判定。
            child = closest.relative_to(base).as_posix()
            if base == closest or child in modules or (gradle and any(name.startswith(child + '/') for name in modules)):
                return base, text, modules
            break
        return closest, '', []

    def snapshot(self, start):
        if self.kind(start) != S_IFDIR:
            return start, ('', [], {})
        for base in self.parents(start):
            if (self.settings(base) or any(self.file(base, name) for name in BUILD) or
                    any(self.directory(base, folder) for folder in RULES['resources'])):
                break
        else:
            return start, ('', [], {})
        root, settings, modules = self.owner(base)
        selected = modules
        if base != root:
            child = base.relative_to(root).as_posix()
            selected = [child, *(name for name in modules if name != child)]
        files = {}
        for module in ['', *selected[:LIMITS['modules']]]:
            base = self.directory(root, module, module=True) if module else root
            if not base:
                continue
            for name in BUILD:
                if path := self.file(base, name):
                    files[path.relative_to(root).as_posix()] = self.pom(base) if name == MAVEN else _read(path)
            for folder in RULES['resources']:
                if resources := self.directory(base, folder):
                    for name in METADATA:
                        if path := self.file(resources, name):
                            files[path.relative_to(root).as_posix()] = _read(path)
        return root, (settings, modules, files)


def _declarations(config, patterns):
    for syntax, fields, recognize in patterns:
        for match in syntax.finditer(config):
            if not match[1]:
                continue
            if fields:
                # 仅在同一张内联表或同一次调用内按键组合，字段顺序无关。
                attrs = dict(re.findall(RULES['field'], match[1], re.I | re.ASCII))
                value = ':'.join(attrs.get(key, '') for key in fields)
                version = attrs.get('version')
            else:
                parts = match.groups()
                value = ':'.join(parts[:2])
                version = parts[2] if len(parts) > 2 else None
            for label, pattern in recognize:
                if pattern.fullmatch(value):
                    yield label, value, version
                    break


def _evidence(configs):
    for fmt, config in configs:
        if not config:
            continue
        patterns = _patterns(fmt)
        if fmt == 'catalog':
            parts = re.split(RULES['catalogSection'], config, flags=re.M)
            for section, body in zip(parts[1::2], parts[2::2]):
                yield from _declarations(body, patterns.get(section.strip(), ()))
        else:
            yield from _declarations(config, patterns[''])


def _parse(settings, modules, files):
    if not settings and not files:
        return dict(minecraft=False, versions=[], loaders=[], java=[], mappings=[], libraries=[], modules=modules)
    loaders, versions, yarn_versions = set(), set(), set()
    configs, metadata = [('gradle', settings)], []
    for path, content in files.items():
        for name, loader in METADATA.items():
            if path.endswith('/' + name):
                loaders.add(loader)
                metadata.append((loader, content))
                break
        else:
            fmt = next(fmt for name, fmt in BUILD.items() if path == name or path.endswith('/' + name))
            configs.append((fmt, _uncomment(content)))
    minecraft = bool(loaders)
    mappings = set()
    for label, value, declared_version in _evidence(configs):
        minecraft = True
        if label == 'version':
            versions.add(value.partition(':')[2])
        elif label == 'mappingVersion':
            yarn_versions.add(value.partition(':')[2].split('+')[0])
        elif label == 'mojmap':
            mappings.add(label)
        elif label != 'minecraft':
            loaders.add(label)
        if VERSIONED.fullmatch(value) and (version := re.match(f'({VERSION})(?=-|$)', declared_version or '')):
            versions.add(version[1])
    versions = versions or yarn_versions or _metadata_versions(metadata)
    text = '\n'.join([*(config for _, config in configs), *(_uncomment(content) for _, content in metadata)]).lower()
    java = re.findall(r'''(?:javalanguageversion\.of|jvmtoolchain|java[._-]?version|javaversion\.version_|maven.compiler.release>)[\s=("']*(\d{1,2})\b''', text)
    mappings.update(name for name in ('yarn', 'parchment', 'intermediary', 'mojmap') if name in text)
    if re.search(r'''(?:channel|mapping_channel)\s*[:=]\s*['"]?official''', text):
        mappings.add('mojmap')
    libraries = [name for name in ('architectury', 'cloth-config', 'fabric-api', 'geckolib', 'jei', 'kotlin',
                                    'mixin', 'modmenu', 'patchouli', 'rei', 'sodium')
                 if re.search(r'\b' + name + r'\b', text)]
    return dict(minecraft=minecraft,
                versions=sorted(versions), loaders=sorted(loaders), java=sorted(set(java)),
                mappings=sorted(mappings), libraries=libraries, modules=modules)


def _metadata_versions(metadata):
    versions = set()
    for loader, content in metadata:
        if loader in ('fabric', 'quilt'):
            try:
                mod = json.loads(content)
                if loader == 'fabric':
                    depends = mod.get('depends', {})
                    candidates = [depends.get('minecraft')] if isinstance(depends, dict) else []
                else:
                    depends = mod.get('quilt_loader', {}).get('depends', [])
                    candidates = [item.get('versions') for item in depends if isinstance(item, dict) and item.get('id') == 'minecraft']
                versions.update(value for value in candidates if isinstance(value, str) and re.fullmatch(VERSION, value))
            except (AttributeError, TypeError, ValueError, RecursionError):
                pass
        elif loader in ('forge', 'neoforge'):
            for block in re.split(r'(?m)^[ \t]*\[\[dependencies\.', content.lower())[1:]:
                block = re.split(r'(?m)^[ \t]*\[\[', block, maxsplit=1)[0]
                if re.search(r'''(?m)^[ \t]*modid\s*=\s*["']minecraft["']''', block):
                    versions.update(re.findall(r'''(?m)^[ \t]*versionrange\s*=\s*["']\[(%s)\]["']''' % VERSION, block))
    return versions


def detect(cwd: str) -> dict:
    root, snapshot = _Workspace().snapshot(Path(cwd).resolve())
    fingerprint = _key([3, RULES, snapshot])
    result = None
    try:
        with _cache() as db:
            if db is not None:
                key = _key(str(root))
                row = db.execute('select data from projects where root=? and fingerprint=?', (key, fingerprint)).fetchone()
                if row:
                    result = json.loads(row[0])
                else:
                    result = _parse(*snapshot)
                    db.execute('insert or replace into projects values(?,?,?)', (key, fingerprint, json.dumps(result)))
    except (OSError, sqlite3.Error, ValueError):
        pass
    return dict(result or _parse(*snapshot), root=str(root), fingerprint=fingerprint)


def cost(text: str) -> int:
    return (len(text.encode('utf8')) + 2) // 3


def claim(request: dict, environment: dict, entries: list[tuple[str, str]], budget: int, ttl: int) -> list[int]:
    def select(seen):
        remaining = budget
        selected = []
        for index, (identity, line) in enumerate(entries):
            size = cost(line)
            if identity not in seen and size <= remaining:
                selected.append(index)
                seen.add(identity)
                remaining -= size
        return selected

    if not request.get('session_id') or ttl <= 0:
        return select(set())
    session = _key([request.get('host'), request['session_id']])
    scope = _key([request.get('cwd'), environment])
    try:
        with _cache() as db:
            if db is None:
                return select(set())
            db.execute('begin immediate')
            now = time.time()
            db.execute('delete from delivered where expires<=?', (now,))
            if request.get('reset'):
                db.execute('delete from delivered where session=?', (session,))
            seen = db.execute('select entry from delivered where session=? and scope=? and sent>?',
                              (session, scope, now - ttl))
            chosen = select({row[0] for row in seen})
            db.executemany('insert or replace into delivered values(?,?,?,?,?)',
                           ((session, scope, entries[i][0], now, now + ttl) for i in chosen))
            return chosen
    except (OSError, sqlite3.Error):
        return select(set())
