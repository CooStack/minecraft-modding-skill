"""Bounded static project detection and atomic per-session hook delivery."""
from contextlib import closing, contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import time


SETTINGS = ('settings.gradle', 'settings.gradle.kts')
BUILD = ('build.gradle', 'build.gradle.kts', 'gradle.properties', 'gradle/libs.versions.toml', 'pom.xml')
METADATA = {'fabric.mod.json': 'fabric', 'quilt.mod.json': 'quilt',
            'META-INF/neoforge.mods.toml': 'neoforge', 'META-INF/mods.toml': 'forge'}
VERSION = r'(?:1\.\d{1,2}|2[6-9]\.\d{1,2})(?:\.\d{1,2})?(?:-(?:pre|rc|snapshot)-?\d+)?(?![\d.])'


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


def _root(start):
    candidate = None
    for directory in (start, *start.parents):
        if any((directory / name).is_file() for name in SETTINGS):
            return directory
        if not candidate and (any((directory / name).is_file() for name in BUILD)
                              or (directory / 'src/main/resources').is_dir()):
            candidate = directory
        if (directory / '.git').exists():
            break
    return candidate or start


def _read(path):
    try:
        if path.is_file() and not path.is_symlink():
            with path.open('rb') as stream:
                return stream.read(65536).decode('utf-8-sig', errors='replace')
    except OSError:
        pass
    return ''


def _snapshot(root):
    settings = '\n'.join(_read(root / name) for name in SETTINGS)
    settings = re.sub(r'(?m)//.*|/\*[\s\S]*?\*/', '', settings)
    modules = set()
    for group in re.findall(r'\binclude\s*(?:\(([^)]*)\)|([^\n;]+))', settings):
        for name in re.findall(r'''['"]:?([\w.-]+(?::[\w.-]+)*)['"]''', ''.join(group)):
            if not {'.', '..'}.intersection(name.split(':')):
                modules.add(name.replace(':', '/'))
    files = {}
    for module in ['', *sorted(modules)[:32]]:
        base = root / module
        if module and not base.resolve().is_relative_to(root):
            continue
        for name in BUILD:
            value = _read(base / name)
            if value:
                files[module + '/' + name] = value
        for folder in ('src/main/resources', 'src/main/templates'):
            for name in METADATA:
                path = base / folder / name
                if path.is_file():
                    files[path.relative_to(root).as_posix()] = _read(path)
    return settings, sorted(modules), files


def _parse(settings, modules, files):
    text = '\n'.join((settings, *files.values())).lower()
    text = re.sub(r'(?m)^\s*#.*|(?<!:)//.*|/\*[\s\S]*?\*/|<!--[\s\S]*?-->', '', text)
    loaders = {loader for name, loader in METADATA.items() if any(p.endswith('/' + name) for p in files)}
    for loader, pattern in {
        'fabric': r'[\'\"](?:net\.fabricmc\.)?fabric-loom(?:-remap)?[\'\"]|net\.fabricmc:fabric-loader:',
        'neoforge': r'net\.neoforged\.(?:moddev|gradle)\b|net\.neoforged:neoforge:|\bneo(?:_?forge)?_version\s*=',
        'forge': r'net\.minecraftforge\.gradle\b|net\.minecraftforge:forge:|\bforge_version\s*=',
        'quilt': r'org\.quiltmc\.loom\b|org\.quiltmc:quilt-loader:',
    }.items():
        if re.search(pattern, text):
            loaders.add(loader)
    versions = set(re.findall(r'''(?:com\.mojang:minecraft:|net\.minecraftforge:forge:)(%s)(?=[-"'\s]|$)''' % VERSION, text))
    versions.update(re.findall(r'''(?m)^[ \t]*(?:minecraft|mc)(?:[._-]?version)?[ \t]*=[ \t]*["']?(%s)["']?[ \t]*(?:[#;].*)?$''' % VERSION, text))
    versions.update(re.findall(r'<m(?:inecraft|c)[._-]?version>\s*(%s)\s*</m(?:inecraft|c)[._-]?version>' % VERSION, text))
    versions.update(re.findall(r'<artifactid>\s*minecraft\s*</artifactid>\s*<version>\s*(%s)\s*</version>' % VERSION, text))
    metadata_versions = set()
    for path, content in files.items():
        if path.endswith('/fabric.mod.json') or path.endswith('/quilt.mod.json'):
            try:
                mod = json.loads(content)
                if path.endswith('/fabric.mod.json'):
                    depends = mod.get('depends', {})
                    candidates = [depends.get('minecraft')] if isinstance(depends, dict) else []
                else:
                    depends = mod.get('quilt_loader', {}).get('depends', [])
                    candidates = [item.get('versions') for item in depends if isinstance(item, dict) and item.get('id') == 'minecraft']
                metadata_versions.update(value for value in candidates if isinstance(value, str) and re.fullmatch(VERSION, value))
            except (AttributeError, TypeError, ValueError):
                pass
        elif path.endswith(('/META-INF/mods.toml', '/META-INF/neoforge.mods.toml')):
            for block in re.split(r'(?m)^\s*\[\[dependencies\.', content.lower())[1:]:
                block = re.split(r'(?m)^\s*\[\[', block, maxsplit=1)[0]
                if re.search(r'''(?m)^\s*modid\s*=\s*["']minecraft["']''', block):
                    metadata_versions.update(re.findall(r'''(?m)^\s*versionrange\s*=\s*["']\[(%s)\]["']''' % VERSION, block))
    if not versions:
        versions.update(re.findall(r'(?m)^\s*yarn_mappings\s*=\s*(%s)\+build\.\d+\s*$' % VERSION, text))
    if not versions:
        versions.update(metadata_versions)
    java = re.findall(r'''(?:javalanguageversion\.of|jvmtoolchain|java[._-]?version|javaversion\.version_|maven.compiler.release>)[\s=("']*(\d{1,2})\b''', text)
    mappings = {name for name in ('yarn', 'parchment', 'intermediary', 'mojmap') if name in text}
    if 'officialmojangmappings' in text or re.search(r'''(?:channel|mapping_channel)\s*[:=]\s*['"]?official''', text):
        mappings.add('mojmap')
    libraries = [name for name in ('architectury', 'cloth-config', 'fabric-api', 'geckolib', 'jei', 'kotlin',
                                    'mixin', 'modmenu', 'patchouli', 'rei', 'sodium')
                 if re.search(r'\b' + name + r'\b', text)]
    return dict(minecraft=bool(loaders or versions or 'com.mojang:minecraft:' in text),
                versions=sorted(versions), loaders=sorted(loaders), java=sorted(set(java)),
                mappings=sorted(mappings), libraries=libraries, modules=modules)


def detect(cwd: str) -> dict:
    root = _root(Path(cwd).resolve())
    snapshot = _snapshot(root)
    fingerprint = _key([2, snapshot])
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
