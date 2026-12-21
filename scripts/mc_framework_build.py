"""从固定的发布 JAR 生成框架声明索引，不加载或执行任何类。"""

import argparse
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sqlite3
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1] / 'references/frameworks'


def artifacts():
    for game, api, neo, fml in [('1.21.1', '0.116.19', '21.1.200', '4.0.41'),
                                ('26.4', '0.169.3', '26.4.0.24-beta', '13.0.0')]:
        yield game, 'fabric', 'net.fabricmc.fabric-api', 'fabric-api', f'{api}+{game}', ''
        yield game, 'fabric', 'net.fabricmc', 'fabric-loader', '0.20.1', ''
        yield game, 'neoforge', 'net.neoforged', 'neoforge', neo, '-universal'
        yield game, 'neoforge', 'net.neoforged.fancymodloader', 'loader', fml, ''
        yield game, 'neoforge', 'net.neoforged', 'bus', '8.0.5', ''


def declaration(raw):
    stream = BytesIO(raw)

    def number(size=2):
        data = stream.read(size)
        if len(data) != size:
            raise ValueError(f'class 文件截断：从偏移 {stream.tell()-len(data)} 处需读取 {size} 字节，实际读到 {len(data)} 字节')
        return int.from_bytes(data, 'big')

    if number(4) != 0xcafebabe:
        raise ValueError('class 文件头应以 0xCAFEBABE 开始')
    stream.seek(8)
    pool = [None] * number()
    widths = {3: 4, 4: 4, 5: 8, 6: 8, 8: 2, 9: 4, 10: 4, 11: 4, 12: 4,
              15: 3, 16: 2, 17: 4, 18: 4, 19: 2, 20: 2}
    i = 1
    while i < len(pool):
        tag = number(1)
        if tag == 1:
            pool[i] = stream.read(number()).decode('utf8', 'replace')
        elif tag == 7:
            pool[i] = number()
        else:
            stream.seek(widths[tag], 1)
        # long 与 double 在常量池中占两个槽位。
        i += 2 if tag in (5, 6) else 1

    def class_name():
        idx = number()
        return pool[pool[idx]].replace('/', '.') if idx else ''

    def attributes():
        result = {}
        for _ in range(number()):
            name, length = pool[number()], number(4)
            if name in ('Signature', 'SourceFile'):
                result[name] = pool[number()]
            elif name == 'Deprecated':
                result[name] = True
            else:
                stream.seek(length, 1)
        return result

    access, owner, parent = number(), class_name(), class_name()
    interfaces = [class_name() for _ in range(number())]
    members = []
    for kind in ('field', 'method'):
        for _ in range(number()):
            flags, name, desc = number(), pool[number()], pool[number()]
            attrs = attributes()
            members.append((kind, name, desc, flags, attrs.get('Signature'), 'Deprecated' in attrs))
    attrs = attributes()
    if stream.tell() != len(raw):
        raise ValueError(f'{owner} 解析结束时偏移为 {stream.tell()} 字节，class 文件长度为 {len(raw)} 字节')
    return (owner, owner.rsplit('.', 1)[-1], access, parent, ','.join(interfaces),
            attrs.get('SourceFile'), attrs.get('Signature'), 'Deprecated' in attrs), members


def index_jar(db, game, loader, artifact, jar, path=''):
    module = artifact
    if 'fabric.mod.json' in jar.namelist():
        meta = json.loads(jar.read('fabric.mod.json'))
        module = meta['id'] + ':' + meta['version']
        if artifact.startswith('fabric-api-'):
            for entry in meta.get('jars', []):
                nested = entry['file']
                with ZipFile(BytesIO(jar.read(nested))) as sub:
                    index_jar(db, game, loader, artifact, sub, path + '!' + nested)
    count = 0
    for name in sorted(jar.namelist()):
        if not name.endswith('.class') or name.startswith('META-INF/') or name == 'module-info.class':
            continue
        # Fabric Loader 仅索引 net.fabricmc，跳过第三方库和启动器。
        if artifact.startswith('fabric-loader-') and not name.startswith('net/fabricmc/'):
            continue
        info, members = declaration(jar.read(name))
        if info[0] != name[:-6].replace('/', '.'):
            raise ValueError(f'{artifact}{path} 中的路径 {name} 与声明类名 {info[0]} 不匹配')
        key = db.execute('INSERT INTO classes VALUES(NULL,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                         (game, loader, artifact, module, path, *info)).lastrowid
        db.executemany('INSERT INTO members VALUES(?,?,?,?,?,?,?)', ((key, *m) for m in members))
        count += 1
    return count


def build(cache, out, initialize):
    lock = out / 'artifacts.json'
    if initialize and lock.exists():
        raise ValueError(f'{lock} 已存在；按原锁重建请去掉 --initialize，创建新锁请用 --out 指定新目录')
    expected = {} if initialize else json.loads(lock.read_text(encoding='utf8'))
    manifest = {}
    with closing(sqlite3.connect(':memory:')) as db:
        db.executescript('''
            CREATE TABLE classes(id INTEGER PRIMARY KEY, game TEXT, loader TEXT, artifact TEXT,
                module TEXT, nested TEXT, owner TEXT, simple TEXT, flags INTEGER, parent TEXT,
                interfaces TEXT, source TEXT, signature TEXT, deprecated INTEGER);
            CREATE TABLE members(owner_id INTEGER REFERENCES classes, kind TEXT, name TEXT,
                desc TEXT, flags INTEGER, signature TEXT, deprecated INTEGER);
            CREATE TABLE origins(artifact TEXT PRIMARY KEY, sha256 TEXT, url TEXT);
        ''')
        for game, loader, group, artifact, version, suffix in artifacts():
            name = f'{artifact}-{version}{suffix}.jar'
            host = 'https://maven.fabricmc.net' if loader == 'fabric' else 'https://maven.neoforged.net/releases'
            url = f"{host}/{group.replace('.', '/')}/{artifact}/{version}/{name}"
            raw = (cache / name).read_bytes()
            digest = sha256(raw).hexdigest()
            record = {'url': url, 'sha256': digest}
            if not initialize and expected.get(name) != record:
                raise ValueError(f'{name} 与 {lock} 不匹配；核对构件的 url 和 sha256 字段')
            if name not in manifest:
                db.execute('INSERT INTO origins VALUES(?,?,?)', (name, digest, url))
                manifest[name] = record
            with ZipFile(BytesIO(raw)) as jar:
                index_jar(db, game, loader, name, jar)
        db.executescript('''
            CREATE INDEX simple ON classes(game,loader,simple);
            CREATE INDEX fqcn ON classes(game,loader,owner);
            CREATE INDEX member ON members(owner_id,name);
            CREATE INDEX symbol ON members(name);
        ''')
        for row in db.execute('''SELECT game, loader, count(DISTINCT module), count(DISTINCT id),
                count(name) FROM classes LEFT JOIN members ON id=owner_id GROUP BY game,loader'''):
            print(*row)
        out.mkdir(parents=True, exist_ok=True)
        if initialize:
            lock.write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n', encoding='utf8')
        with closing(sqlite3.connect(out / 'api.sqlite')) as dest:
            db.backup(dest)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache', type=Path, help='存放发布 JAR 的目录')
    parser.add_argument('--out', type=Path, default=ROOT, help='索引与来源锁所在目录，默认 references/frameworks')
    parser.add_argument('--initialize', action='store_true', help='仅在首次人工核对发布物后生成新锁')
    args = parser.parse_args()
    build(args.cache, args.out, args.initialize)
