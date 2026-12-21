"""按任务、模块或 JVM 符号离线定位 Fabric / NeoForge 开发入口。"""

import argparse
from contextlib import closing
from functools import lru_cache
import json
from pathlib import Path
import re
import sqlite3
import sys

if __package__:
    from . import yarn_docs, mc_output
else:
    import yarn_docs
    import mc_output


ROOT = Path(__file__).resolve().parents[1] / 'references/frameworks'


def connect():
    db = sqlite3.connect((ROOT / 'api.sqlite').as_uri() + '?mode=ro', uri=True)
    db.row_factory = sqlite3.Row
    return db


def routes(game, loader, term=''):
    if game == '1.21.1' and loader == 'fabric' and term in ('实体注册', '实体注册流程', 'entity-registration'):
        return [dict(topic='entity-registration', keywords=term,
                     targets=['FabricDefaultAttributeRegistry#register','EntityRendererRegistry#register'],
                     note='Yarn build.3: mc_explain.py --version 1.21.1 --loader fabric --mapping yarn --mode flow 实体注册')]
    column = (2 if loader == 'fabric' else 4) + (game == '26.4')
    hits = []
    for line in (ROOT / 'routes.tsv').read_text(encoding='utf8').splitlines()[1:]:
        cells = line.split('\t')
        words = cells[1].lower().split() + [cells[0]]
        score = max((100 if term == word else len(word) for word in words
                     if not term or term in word or word in term), default=0)
        if score:
            hits.append((score, {'topic': cells[0], 'keywords': cells[1],
                                 'targets': cells[column].split(), 'note': cells[6]}))
    return [r for _, r in sorted(hits, key=lambda x: -x[0])] if term else [r for _, r in hits]


@lru_cache(maxsize=1)
def yarn_names():
    with closing(yarn_docs.connect(yarn_docs.DATABASE)) as db:
        if tuple(db.execute('SELECT * FROM provenance').fetchone()) != (yarn_docs.ARTIFACT, yarn_docs.TINY_SHA256):
            raise ValueError(f'Yarn 文档库的构件或 Tiny 摘要不匹配；用 {yarn_docs.ARTIFACT} 重建文档库')
        return dict(db.execute('SELECT intermediary,yarn FROM classes'))


def yarn_desc(desc):
    names = yarn_names()
    return re.sub(r'L([^;]+);', lambda m: 'L' + names.get(m[1], m[1]) + ';', desc)


def lookup(db, game, loader, symbol, *, internal=False, module='', descriptor=None,
           search=False, offset=0, limit=20):
    owner, sep, member = symbol.partition('#')
    if sep and not member:
        raise ValueError('在 # 后填写成员名；列出直接声明用 类名#*')
    conditions = ['c.game=?', 'c.loader=?', 'instr(lower(c.module),?)']
    params = [game, loader, module.lower()]
    if not internal:
        conditions += ['c.flags&1', "c.owner NOT LIKE '%.impl.%'", "c.owner NOT LIKE '%.mixin.%'",
                       "c.owner NOT LIKE '%.internal.%'", "c.owner NOT LIKE 'net.fabricmc.loader.lib.%'"]
    fields = 'c.owner,c.module,c.artifact,c.nested,c.source,c.parent,c.interfaces,c.flags,c.signature,c.deprecated'
    join = ''
    if sep:
        join = 'JOIN members m ON m.owner_id=c.id'
        fields += ',m.kind,m.name,m.desc,m.flags AS access,m.signature AS generic,m.deprecated AS obsolete'
        if not internal:
            conditions += ['m.flags&5', 'NOT (m.flags&4096)']
        if member != '*':
            conditions.append('m.name=?')
            params.append(member)
        if descriptor:
            conditions.append('m.desc=?')
            params.append(descriptor)
    if owner:
        if search:
            conditions.append('instr(lower(c.owner),?)')
            params.append(owner.lower())
        else:
            conditions.append('(c.simple=? OR c.owner=?)')
            params += [owner, owner]
    order = 'c.deprecated,c.owner' + (',m.deprecated,m.name,m.desc' if sep else '')
    sql = f"SELECT {fields} FROM classes c {join} WHERE {' AND '.join(conditions)} ORDER BY {order} LIMIT ? OFFSET ?"
    for row in db.execute(sql, [*params, limit, offset]):
        result = dict(row)
        if sep and game == '1.21.1' and loader == 'fabric':
            result['yarn_desc'] = yarn_desc(row['desc'])
        yield result


def query(db, args):
    game, loader = args.version, args.loader
    term = args.term.strip()
    if args.action == 'modules':
        rows = db.execute('''SELECT module,artifact,count(*) AS classes FROM classes WHERE game=? AND loader=?
                             AND instr(lower(module),?) GROUP BY module,artifact ORDER BY module''',
                          (game, loader, term.lower()))
        return [dict(r) for r in rows][args.offset:args.offset + args.limit + 1]
    if args.action in ('route', 'topics'):
        results = routes(game, loader, term.lower())[args.offset:args.offset + args.limit + 1]
        if args.action == 'route':
            for item in results:
                entries = []
                for target in item['targets']:
                    matches = list(lookup(db, game, loader, target, limit=100))
                    for owner in dict.fromkeys(r['owner'] for r in matches if not r['deprecated'] and not r.get('obsolete')):
                        entries.append({'symbol': owner + target[len(target.split('#')[0]):],
                                        'module': next(r['module'] for r in matches if r['owner'] == owner)})
                item['entries'] = entries
        return results
    if not term and not (args.action == 'search' and args.module):
        raise ValueError('show 需要类名或成员符号；search 需要检索词或 --module 模块名片段')
    return list(lookup(db, game, loader, term, internal=args.all, module=args.module,
                       descriptor=args.descriptor, search=args.action == 'search',
                       offset=args.offset, limit=args.limit + 1))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=('topics', 'route', 'modules', 'search', 'show'),
                   help='topics 列主题，route 查任务入口，modules 列模块，search 搜类名片段，show 查精确声明')
    p.add_argument('term', nargs='?', default='', help='任务词、模块、类名片段或精确 类#成员、类#*、#成员')
    p.add_argument('-v', '--version', required=True, choices=('1.21.1', '26.4'), help='目标游戏版本')
    p.add_argument('-l', '--loader', required=True, choices=('fabric', 'neoforge'), help='项目加载器')
    p.add_argument('--module', default='', help='按模块名片段筛选符号')
    p.add_argument('--descriptor', help='按发布 JAR 中的原始 JVM 描述符精确筛选成员重载')
    p.add_argument('--all', action='store_true', help='包括内部、非公开及合成声明，仅用于追踪')
    p.add_argument('--limit', type=int, help='每页条数，至少 1；默认 6，route 默认 2，--full 或 --json 默认 12')
    p.add_argument('--full', action='store_true', help='展开来源、描述符和泛型签名')
    p.add_argument('--offset', type=int, default=0, help='跳过的记录数，从 0 开始')
    p.add_argument('--json', action='store_true', help='输出 JSON，含来源构件和分页标记 truncated')
    args = p.parse_args(argv)
    if args.limit is None:
        args.limit = 12 if args.json or args.full else (2 if args.action == 'route' else 6)
    if args.limit < 1 or args.offset < 0 or (args.descriptor and '#' not in args.term):
        p.error(f'--limit 至少为 1，当前为 {args.limit}' if args.limit < 1 else
                f'--offset 至少为 0，当前为 {args.offset}' if args.offset < 0 else
                '--descriptor 需配合成员查询，如 类名#方法名')
    if args.action not in ('search', 'show') and (args.module or args.all or args.descriptor):
        p.error('--module、--all 和 --descriptor 仅适用于 search 或 show')
    try:
        with closing(connect()) as db:
            rows = query(db, args)
            origin = [r[0] for r in db.execute('SELECT DISTINCT artifact FROM classes WHERE game=? AND loader=? ORDER BY artifact',
                                               (args.version, args.loader))]
        more = len(rows) > args.limit
        page = rows[:args.limit]
        if args.json:
            print(json.dumps(dict(game=args.version, loader=args.loader, artifacts=origin, results=page,
                                  truncated=more), ensure_ascii=False, separators=(',', ':')))
        else:
            if not args.full:
                namespace = 'Yarn build.3' if args.version == '1.21.1' and args.loader == 'fabric' else ''
                print(args.version, args.loader, namespace)
                mc_output.framework(page)
            else:
                print(args.version, args.loader, *origin)
            for row in page if args.full else []:
                if 'topic' in row:
                    print(row['topic'], row['keywords'], '→', ' '.join(row['targets']))
                    if 'entries' in row:
                        print(' ', row['note'])
                        for entry in row['entries']:
                            print(' ', entry['symbol'], entry['module'])
                elif 'classes' in row:
                    print(row['module'], row['classes'], row['artifact'])
                else:
                    print(row['owner'] + ('#' + row['name'] if 'name' in row else ''), row.get('desc', ''),
                          row['module'], '已废弃' if row['deprecated'] or row.get('obsolete') else '')
                    if 'name' not in row:
                        print(' ', row['parent'], row['interfaces'], row['source'])
                    if row.get('yarn_desc') != row.get('desc'):
                        print('  Yarn:', row['yarn_desc'])
                    if row.get('generic'):
                        print('  Signature:', row['generic'])
            if more:
                print('更多结果：--offset', args.offset + args.limit)
            if not page:
                print('当前页未命中；核对版本、命名空间和 --offset。查成员时确认声明类或父类，追踪内部实现可加 --all。')
        return 0 if page else 1
    except (ValueError, sqlite3.Error, OSError) as exc:
        print(f'框架索引错误：{exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
