"""离线查阅 Yarn 1.21.1+build.3 的原始注释、参数与 JVM 符号。仅需 Python 标准库。"""

import argparse
from contextlib import closing
from hashlib import sha256
import json
from pathlib import Path
import re
import sqlite3
import sys
from zipfile import BadZipFile, ZipFile


DATABASE = Path(__file__).resolve().parents[1] / 'references/minecraft-1.21.1-yarn/docs.sqlite'
ARTIFACT = 'net.fabricmc:yarn:1.21.1+build.3:v2'
TINY_SHA256 = 'afcab02d68c1f4ec1af0c06a56e43bb7f9e7e95fe648c0bf276649f9277f871b'


def load_tiny(source):
    if source.suffix.lower() == '.jar':
        with ZipFile(source) as jar:
            raw = jar.read('mappings/mappings.tiny')
    else:
        raw = source.read_bytes()
    if sha256(raw).hexdigest() != TINY_SHA256:
        raise ValueError(f'映射摘要不符；请使用 {ARTIFACT} 的 v2 JAR 或 Loom mappings-base.tiny')
    return raw.decode('utf-8').splitlines()


def unescape(comment):
    # 只解码 Tiny 注释定义的转义序列，保留其余 UTF-8 文本。
    escapes = {'n': '\n', 't': '\t', 'r': '\r', '0': '\0', '\\': '\\'}
    return re.sub(r'\\(.)', lambda match: escapes[match[1]], comment)


def populate(db, lines):
    if lines[0] != 'tiny\t2\t0\tintermediary\tnamed':
        raise ValueError('需要 intermediary → named 的 Tiny v2 映射')
    db.executescript('''
        CREATE TABLE provenance(artifact TEXT, tiny_sha256 TEXT);
        CREATE TABLE classes(line INTEGER PRIMARY KEY, yarn TEXT UNIQUE, intermediary TEXT UNIQUE,
                             simple TEXT, simple_i TEXT, doc TEXT);
        CREATE TABLE members(line INTEGER PRIMARY KEY, owner INTEGER REFERENCES classes(line),
                             kind TEXT, yarn TEXT, intermediary TEXT, desc_y TEXT, desc_i TEXT, doc TEXT);
        CREATE TABLE params(line INTEGER PRIMARY KEY, method INTEGER REFERENCES members(line),
                            slot INTEGER, name TEXT, doc TEXT, UNIQUE(method,slot));
    ''')
    db.execute('INSERT INTO provenance VALUES(?,?)', (ARTIFACT, TINY_SHA256))
    # 类可能在引用其类型的方法之后才声明，先收齐名称再重写描述符中的对象类型。
    names = dict(row.split('\t')[1:] for row in lines if row.startswith('c\t'))
    for number, row in enumerate(lines[1:], 2):
        fields = row.split('\t')
        if fields[0] == 'c':
            _, inter, yarn = fields
            owner = number
            db.execute('INSERT INTO classes VALUES(?,?,?,?,?,NULL)',
                       (owner, yarn, inter, yarn.split('/')[-1], inter.split('/')[-1]))
        elif fields[1] in ('m', 'f'):
            _, tag, desc, inter, yarn = fields
            member = number
            named_desc = re.sub(r'L([^;]+);', lambda m: 'L' + names.get(m[1], m[1]) + ';', desc)
            db.execute('INSERT INTO members VALUES(?,?,?,?,?,?,?,NULL)',
                       (member, owner, 'method' if tag == 'm' else 'field', yarn, inter, named_desc, desc))
        elif fields[2] == 'p':
            _, _, _, slot, _, name = fields
            parameter = number
            db.execute('INSERT INTO params VALUES(?,?,?,?,NULL)', (parameter, member, slot, name))
        else:
            depth = fields.index('c')
            if depth == 1:
                table, parent = 'classes', owner
            elif depth == 2:
                table, parent = 'members', member
            else:
                table, parent = 'params', parameter
            db.execute(f'UPDATE {table} SET doc=? WHERE line=?', (unescape(fields[-1]), parent))
    db.executescript('''
        CREATE INDEX class_y ON classes(simple);
        CREATE INDEX class_i ON classes(simple_i);
        CREATE INDEX member_y ON members(yarn);
        CREATE INDEX member_i ON members(intermediary);
        CREATE INDEX member_owner ON members(owner);
    ''')


def stats(db):
    data = dict(db.execute('SELECT * FROM provenance').fetchone())
    for kind, table in [('class', 'classes'), ('field', 'members'), ('method', 'members'), ('parameter', 'params')]:
        where = f" WHERE kind='{kind}'" if table == 'members' else ''
        total, documented = db.execute(f'SELECT count(*),count(doc) FROM {table}{where}').fetchone()
        data[kind] = {'total': total, 'documented': documented}
    return data


def build(source, target):
    lines = load_tiny(source)
    with closing(sqlite3.connect(':memory:')) as db:
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        populate(db, lines)
        data = stats(db)
        if sum(v['total'] + v['documented'] for v in data.values() if isinstance(v, dict)) != len(lines) - 1:
            raise ValueError(f'{source} 含 {len(lines)-1} 条 Tiny 数据，入库的声明、参数和注释总数与之不符')
        target.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(target)) as dest:
            if dest.execute('SELECT count(*) FROM sqlite_master').fetchone()[0]:
                if dest.execute('SELECT artifact FROM provenance').fetchone() != (ARTIFACT,):
                    raise ValueError(f'{target} 的 provenance.artifact 与 {ARTIFACT} 不符；用 --db 指定新库路径')
            db.backup(dest)
        return data


def connect(path):
    db = sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)
    db.row_factory = sqlite3.Row
    return db


def query(db, symbol, descriptor=None, search=False):
    owner, sep, name = symbol.partition('#')
    if not owner or (sep and not name):
        raise ValueError('输入类名、成员名或 类名#成员名；使用 # 时两侧都要填写')
    owner = owner.replace('.', '/')
    by_class = '(c.yarn=:owner OR c.intermediary=:owner OR c.simple=:owner OR c.simple_i=:owner)'
    args = {'owner': owner, 'member': name if sep else symbol, 'desc': descriptor, 'text': symbol}
    if not sep and not descriptor:
        where = 'instr(lower(c.doc),lower(:text))' if search else by_class
        for row in db.execute(f'SELECT * FROM classes c WHERE {where} ORDER BY c.yarn', args):
            yield {'kind': 'class', 'owner': row['yarn'], 'owner_i': row['intermediary'],
                   'line': row['line'], 'doc': row['doc']}
    if search:
        condition = '''(instr(lower(m.doc),lower(:text)) OR EXISTS (
            SELECT 1 FROM params p WHERE p.method=m.line AND
            (instr(lower(p.doc),lower(:text)) OR lower(p.name)=lower(:text))))'''
    else:
        condition = '(m.yarn=:member OR m.intermediary=:member)'
        if sep:
            condition += ' AND ' + by_class
        if descriptor:
            condition += ' AND (m.desc_y=:desc OR m.desc_i=:desc)'
    rows = db.execute(f'''
        SELECT c.yarn AS owner, c.intermediary AS owner_i, m.kind, m.line, m.yarn,
               m.intermediary, m.desc_y, m.desc_i, m.doc
        FROM members m JOIN classes c ON c.line=m.owner WHERE {condition}
        ORDER BY c.yarn,m.yarn,m.desc_y''', args)
    for row in rows:
        params = db.execute('SELECT slot,name,doc,line FROM params WHERE method=? ORDER BY slot', (row['line'],))
        yield {**row, 'parameters': [dict(p) for p in params]}


def display(row):
    print(f"\n[{row['kind']}] mappings-base.tiny:{row['line']}")
    for namespace, owner, desc in [('yarn', 'owner', 'desc_y'), ('intermediary', 'owner_i', 'desc_i')]:
        label = row[owner].replace('/', '.')
        if row['kind'] != 'class':
            label += f"#{row[namespace]}  {row[desc]}"
        print(f'{namespace}: {label}')
    print(row['doc'] or '此条目无 Yarn 注释。')
    for p in row.get('parameters', []):
        print(f"  JVM 槽位 {p['slot']}: {p['name']}  {p['doc'] or ''}".rstrip())


def main(argv=None):
    if __package__:
        from . import mc_output
    else:
        import mc_output
    parser = argparse.ArgumentParser(description=__doc__, epilog='查 Yarn 发布的映射条目，如 ItemStack#split 或 class_1799#method_7971。')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('symbol', nargs='?', help='类名、成员名或 类名#成员名；内部类使用 $')
    mode.add_argument('--search', help='按注释片段或完整参数名检索')
    mode.add_argument('--build', type=Path, help='从原版 Yarn v2 JAR 或 mappings-base.tiny 构建')
    mode.add_argument('--stats', action='store_true', help='显示来源、条目数和注释覆盖')
    parser.add_argument('--descriptor', help='精确匹配 Yarn 或 intermediary JVM 描述符')
    parser.add_argument('--db', type=Path, default=DATABASE, help='SQLite 文档库路径')
    parser.add_argument('--json', action='store_true', help='输出 JSON')
    parser.add_argument('--full', action='store_true', help='完整注释、双命名空间和参数槽位')
    parser.add_argument('--limit', type=int, help='最多返回的记录数，至少 1；默认 6，--full 或 --json 默认 30')
    args = parser.parse_args(argv)
    if args.limit is None:
        args.limit = 30 if args.full or args.json else 6
    if args.limit <= 0 or (args.descriptor is not None and not args.symbol):
        parser.error(f'--limit 至少为 1，当前为 {args.limit}' if args.limit <= 0 else
                     '--descriptor 需配合位置参数 symbol 查询成员')
    try:
        if args.build:
            print(json.dumps(build(args.build, args.db), indent=2))
            return 0
        with closing(connect(args.db)) as db:
            metadata = stats(db) if args.stats else dict(db.execute('SELECT * FROM provenance').fetchone())
            if (metadata['artifact'], metadata['tiny_sha256']) != (ARTIFACT, TINY_SHA256):
                raise ValueError(f'{args.db} 的 artifact 或 tiny_sha256 与 {ARTIFACT} 不符；核对 --db 或用 --build 重建')
            if args.stats:
                print(json.dumps(metadata, indent=2))
                return 0
            from itertools import islice
            results = list(islice(query(db, args.search or args.symbol or '', args.descriptor,
                                        args.search is not None), args.limit + 1))
        truncated = len(results) > args.limit
        if args.json:
            print(json.dumps({**metadata, 'truncated': truncated, 'results': results[:args.limit]},
                             ensure_ascii=False, separators=(',', ':')))
        else:
            print(ARTIFACT)
            if args.full:
                for row in results[:args.limit]:
                    display(row)
            else:
                mc_output.mapped(results[:args.limit])
            if truncated:
                print('还有结果：增大 --limit；查符号可用全限定类名或 --descriptor 缩小范围。')
            if not results:
                print('Yarn 未命中；查符号时核对声明类和描述符，查注释时可缩短 --search 关键词。')
        return 0 if results else 1
    except (ValueError, OSError, sqlite3.Error, BadZipFile, KeyError) as exc:
        print(f'Yarn 文档库错误：{exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
