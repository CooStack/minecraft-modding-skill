"""离线行为卡。构建：--version 26.4 --build；查询：--version 26.4 ItemStack#split。"""
import argparse
import json
from itertools import islice, groupby
from textwrap import dedent
from zipfile import BadZipFile
if __package__:
    from . import mc_output, mc_framework, yarn_docs, mc_atlas
else:
    import mc_output, mc_framework, yarn_docs, mc_atlas
from collections import Counter, defaultdict
from contextlib import closing
from pathlib import Path
import re
import sqlite3
import sys
from zipfile import ZipFile
import zlib


TYPES = {'class_declaration', 'interface_declaration', 'enum_declaration',
         'record_declaration', 'annotation_type_declaration'}
METHODS = {'method_declaration', 'constructor_declaration',
           'compact_constructor_declaration', 'annotation_type_element_declaration'}


def text(node):
    return ' '.join(node.text.decode().split()) if node else ''


def line(node):
    return node.start_point.row + 1


def clip(value):
    return value if len(value) <= 150 else value[:145] + '…'


def declarations(root):
    stack = [(root, '')]
    while stack:
        node, owner = stack.pop()
        if node.type in TYPES | METHODS:
            name = text(node.child_by_field_name('name'))
            if name:
                if node.type in TYPES:
                    owner = (owner + '.' + name).strip('.')
                    yield owner, '', node
                else:
                    yield owner, name, node
        elif node.type == 'class_body' and node.parent.type in ('object_creation_expression', 'enum_constant'):
            owner += f'.匿名{line(node)}_{node.start_point.column}'
            yield owner, '', node
        stack.extend((c, owner) for c in reversed(node.named_children))


def header(node):
    if node.type == 'class_body':
        return '匿名实现 ' + text(node.parent.child_by_field_name('type') or node.parent.child_by_field_name('name'))
    body = node.child_by_field_name('body')
    raw = node.text if not body else node.text[:body.start_byte-node.start_byte]
    return ' '.join(raw.decode().split())


def behavior(node):
    body = node.child_by_field_name('body')
    facts = defaultdict(list)
    tools = Counter()
    if not body:
        return '只声明契约，无方法体；需查实现。', '', tools
    stack = [body]
    while stack:
        n = stack.pop()
        t = n.type
        if t in TYPES or t == 'class_body':
            continue
        key, value = '', ''
        condition = n.child_by_field_name('condition')
        if condition:
            key, value = '条件', text(condition)
        elif t == 'switch_label':
            key, value = '分支', text(n)
        elif t == 'lambda_expression':
            key, value = '回调（内部另计）', text(n.child_by_field_name('parameters'))
            facts[key].append((line(n), value))
            continue
        elif t in ('return_statement', 'throw_statement', 'yield_statement'):
            key = {'return_statement':'返回', 'throw_statement':'抛出', 'yield_statement':'分支产值'}[t]
            value = text(n).removeprefix(t.split('_')[0]).strip(' ;') or '退出'
        elif t in ('assignment_expression', 'update_expression'):
            key, value = '写入（含局部）', text(n)
        elif t == 'variable_declarator' and n.child_by_field_name('value'):
            key, value = '局部初始化', text(n)
        elif t in ('method_invocation', 'explicit_constructor_invocation', 'object_creation_expression', 'method_reference'):
            key, value = ('方法引用' if t == 'method_reference' else '调用'), text(n)
            receiver = text(n.child_by_field_name('object') or n.child_by_field_name('type'))
            if receiver and receiver not in ('this', 'super'):
                tools[clip(receiver)] += 1
            method = text(n.child_by_field_name('name'))
            if re.match(r'(set|add|put|remove|write|send|play|spawn|shrink|grow|clear|update|register|close|discard|move|push|pop|save|apply|broadcast)(?:[A-Z]|$)', method):
                facts['潜在副作用（推断）'].append((line(n), clip(value)))
        if key:
            facts[key].append((line(n), clip(value)))
        stack.extend(reversed(n.named_children))
    parts = []
    for key, verb in [('条件','检查'), ('局部初始化','计算'), ('调用','借助'), ('写入（含局部）','写入'), ('返回','返回'), ('抛出','可能抛出')]:
        if facts.get(key):
            parts.append(verb + facts[key][0][1])
    summary = '；'.join(parts) or ('包含回调，执行时机待查' if facts else '未提取到显式操作')
    details = []
    for key, entries in facts.items():
        items = [f'L{i} {v}' for i,v in entries[:16]]
        if len(entries) > 16:
            items.append(f'另有 {len(entries)-16} 处')
        details.append(key + '：' + '；'.join(items))
    return summary, '\n'.join(details), tools


def cards(root, topic):
    groups = defaultdict(list)
    for owner, name, node in declarations(root):
        if not name:
            groups[owner].append([node, []])
        else:
            if not groups[owner]:
                groups[owner].append([None, []])
            groups[owner][-1][1].append((name, node))
    for owner, entries in groups.items():
        for cls, methods in entries:
            tools = Counter()
            fields, links = [], defaultdict(list)
            if cls:
                body = cls if cls.type == 'class_body' else cls.child_by_field_name('body')
                for field in body.named_children if body else []:
                    if field.type in ('field_declaration','constant_declaration'):
                        fields.extend(text(c.child_by_field_name('name')) for c in field.named_children if c.type == 'variable_declarator')
            for name, method in methods:
                summary, details, used = behavior(method)
                tools.update(used)
                links[name].append(str(line(method)))
                yield owner, name, method, f'职责（推断，非执行顺序）：{summary}\n{details}\n协作工具/接收者：{join(used)}'
            if cls:
                names = '、'.join(f'{name}@{",".join(lines)}' for name,lines in links.items())
                yield owner, '', cls, (f'职责（推断）：在{topic}板块，围绕 {join(fields)}，通过 {join(links)} 等入口协作。\n'
                                      f'字段摘录：{join(fields, 24)}\n常用工具/接收者：{join(tools)}\n方法与重载行号：{names or "无显式方法"}')


def join(values, limit=8):
    if isinstance(values, Counter):
        values = [k for k,_ in values.most_common(limit)]
    return '、'.join(list(values)[:limit]) or '未提取'


def readonly(path):
    return sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)


def directory(version):
    return Path(__file__).resolve().parents[1] / 'references' / ('minecraft-' + version) / 'atlas'


def build(version, archive_path=None):
    from tree_sitter_language_pack import get_parser
    if __package__:
        from .mc_atlas import sha256, routes
    else:
        from mc_atlas import sha256, routes
    folder = directory(version)
    with closing(readonly(folder / 'atlas.sqlite')) as atlas:
        actual, source, digest = atlas.execute('SELECT * FROM meta').fetchone()
        source = mc_atlas.source_path(version, source, archive_path)
        if actual != version or sha256(source) != digest:
            raise ValueError('版本或源码摘要与 Atlas 不一致')
        files = atlas.execute('SELECT path,pkg,topic FROM files ORDER BY id').fetchall()
        expected = atlas.execute("SELECT count(*) FROM symbols WHERE kind='method'").fetchone()[0]
    parser = get_parser('java')
    topics = {info[0]:info[1] for _, info in routes()}
    target = folder / 'behavior.sqlite'
    with closing(sqlite3.connect(':memory:')) as db, ZipFile(source) as archive:
        db.executescript('''CREATE TABLE meta(version,digest,files);
            CREATE TABLE cards(simple,owner,member,line,path,card);''')
        db.execute('INSERT INTO meta VALUES(?,?,?)', (version,digest,len(files)))
        for path,pkg,topic in files:
            root = parser.parse(archive.read(path)).root_node
            for owner,member,node,card in cards(root, topics[topic]):
                full = (pkg + '.' + owner).strip('.')
                warning = '【文件发生语法恢复，可能不完整】' if root.has_error else ''
                data = f'{warning}签名：{header(node)}\n{card}'
                db.execute('INSERT INTO cards VALUES(?,?,?,?,?,?)', (owner.split('.')[-1], full, member, line(node), path, zlib.compress(data.encode())))
        db.executescript('CREATE INDEX lookup ON cards(simple,member);')
        counts = db.execute("SELECT sum(member=''),sum(member!='') FROM cards").fetchone()
        if counts[1] != expected or len(db.serialize()) >= 100_000_000:
            raise ValueError((counts, expected, len(db.serialize())))
        with closing(sqlite3.connect(target)) as disk:
            db.backup(disk)
        print(version, len(files), counts, target.stat().st_size)


def records(version, target):
    owner, sep, member = target.partition('#')
    if not owner or (sep and not member):
        raise ValueError('请指定 类型 或 类型#方法')
    with closing(readonly(directory(version) / 'behavior.sqlite')) as db:
        if db.execute('SELECT version FROM meta').fetchone()[0] != version:
            raise ValueError('行为库版本不匹配')
        rows = db.execute('SELECT owner,line,path,card FROM cards WHERE simple=? AND member=? ORDER BY owner,path,line', (owner.split('.')[-1], member))
        matches = [r for r in rows if r[0] == owner or r[0].endswith('.'+owner)]
    if not matches:
        raise ValueError('未找到声明：' + target)
    return matches


def query(version, target):
    _, sep, member = target.partition('#')
    result = [f'{version} | 语法事实摘录，不解析动态派发；不展开回调体，未列出不代表无副作用。']
    for full, start, path, data in records(version, target):
        result.append(f'{full}{sep}{member}  {path}:{start}\n' + zlib.decompress(data).decode())
    return '\n\n'.join(result)


def facts(lines, limit):
    # 同行内只保留能覆盖子表达式的最长事实，跨行重复调用必须保留。
    by_line = defaultdict(dict)
    omitted = False
    for row in lines:
        label, _, values = row.partition('：')
        if not values.startswith('L'):
            continue
        for item in re.split('；(?=L[0-9]+ |另有 )', values):
            pos, _, value = item.partition(' ')
            if not pos[1:].isdigit():
                omitted = True
                continue
            by_line[int(pos[1:])].setdefault(value, []).append(label)
    result = []
    for line, entries in sorted(by_line.items()):
        for value, labels in entries.items():
            if labels == ['调用'] and any(value in other and value != other for other in entries):
                continue
            if '潜在副作用（推断）' in labels and any(value in other and value != other for other in entries):
                continue
            label = next((s for s in labels if s not in ('调用', '潜在副作用（推断）')), '调用')
            result.append(f'{line} {label} {value}')
    return result[:limit] + (['… --mode source'] if omitted or len(result) > limit else [])


def vanilla(a):
    rows = records(a.version, a.target)
    member = a.target.partition('#')[2]
    page = rows[a.offset:a.offset+a.limit]
    if not page:
        raise ValueError('分页越界')
    data = []
    folder = directory(a.version)
    with closing(readonly(folder/'atlas.sqlite')) as db, closing(readonly(folder/'behavior.sqlite')) as cards_db:
        version, source, digest = db.execute('SELECT * FROM meta').fetchone()
        if (version, digest) != cards_db.execute('SELECT version,digest FROM meta').fetchone():
            raise ValueError('源码索引和行为库不一致')
        for owner, start, path, blob in page:
            end, side, error = db.execute('''SELECT last,side,syntax_error FROM symbols JOIN files ON file=id
                WHERE path=? AND line=? AND name=? AND kind=?''',
                (path,start,member or owner.split('.')[-1],'method' if member else 'class')).fetchone() or (None,None,1)
            data.append(dict(owner=owner,member=member,path=path,line=start,last=end,side=side,
                             syntax_error=error,card=zlib.decompress(blob).decode()))
    more = a.offset+len(page) < len(rows)
    if a.mode == 'json':
        print(json.dumps(dict(version=version,mapping=a.mapping,results=data,truncated=more),ensure_ascii=False,separators=(',',':')))
        return
    if a.mode == 'source' or (a.mode == 'compact' and member and any(r['last'] and r['last']-r['line'] < 6 for r in data)):
        archive = mc_atlas.source_path(version, source, a.source)
        if not archive.is_file():
            if a.mode == 'source' or a.source:
                raise ValueError('源码不可用，请用 --source 指定同摘要 ZIP')
            print('无源码 ZIP，使用索引摘录')
        else:
            if mc_atlas.sha256(archive) != digest:
                raise ValueError('源码摘要不匹配')
            with ZipFile(archive) as z:
                for r in data:
                    if not r['last']:
                        if a.mode == 'source':
                            raise ValueError('无法确定源码范围')
                        continue
                    if a.mode != 'source' and (r['syntax_error'] or r['last']-r['line'] >= 6):
                        continue
                    raw = z.read(r['path']).decode('utf-8-sig').splitlines()[r['line']-1:r['last']]
                    if a.mode == 'source' or sum(map(len,raw)) <= 400:
                        r['source'] = '\n'.join(raw)
    print(version, a.mapping, '静态摘录' if a.mode == 'flow' else '')
    for owner, items in groupby(data, lambda r: r['owner']):
        print(owner)
        for r in items:
            lines = r['card'].splitlines()
            pos = f"{r['line']} [{r['side']}]" + (' 语法恢复' if r['syntax_error'] else '')
            if 'source' in r:
                print(pos)
                print(r['source'] if a.mode == 'source' else dedent(r['source']))
            else:
                print(pos, lines[0].split('签名：')[-1])
                if member:
                    detail = facts(lines[1:], 12 if a.mode == 'flow' else 4)
                    print('\n'.join(detail) or lines[1])
                else:
                    names = lines[-1].partition('：')[2].split('、')
                    if a.focus:
                        names = [n for n in names if a.focus.lower() in n.lower()]
                    print('入口:', ' '.join(names[:12]) or '未命中', '… --focus' if len(names)>12 else '')
    if more:
        print('… --offset', a.offset+len(page))


def entity_flow(a, db):
    if a.loader != 'fabric' or a.mapping != 'yarn':
        raise ValueError('实体注册流程需 1.21.1 --mapping yarn --loader fabric')
    print('1.21.1 Yarn build.3 | Fabric | 注册步骤，非运行时追踪')
    for symbol, match in [('EntityType$Builder#create','EntityFactory;'), ('EntityType$Builder#dimensions','(FF)'),
                          ('EntityType$Builder#build','(Ljava/lang/String;)'), ('Registries#ENTITY_TYPE',''),
                          ('Registry#register','Lnet/minecraft/util/Identifier;')]:
        hits = [r for r in yarn_docs.query(db,symbol) if match in r['desc_y']]
        if len(hits) != 1:
            raise ValueError('缺失或歧义：' + symbol)
        r = hits[0]
        print(f"tiny:{r['line']} {symbol.split('#')[0]}.{mc_output.signature(r['yarn'],r['desc_y'],r['parameters'])}")
    with closing(mc_framework.connect()) as api:
        for condition, symbol in [('生物属性','FabricDefaultAttributeRegistry'),('客户端渲染','EntityRendererRegistry')]:
            hits = [r for r in mc_framework.lookup(api,a.version,a.loader,symbol+'#register') if not r['obsolete'] and not r['deprecated']]
            if not hits:
                raise ValueError('未找到框架入口：'+symbol)
            for r in hits:
                print(condition, symbol+'.'+mc_output.signature('register', r['yarn_desc']))


def mapped(a):
    if a.version != '1.21.1' or a.mode == 'source' or a.source:
        raise ValueError('Yarn/intermediary 仅有 1.21.1 映射声明，无对应源码')
    with closing(yarn_docs.connect(yarn_docs.DATABASE)) as db:
        if tuple(db.execute('SELECT * FROM provenance').fetchone()) != (yarn_docs.ARTIFACT,yarn_docs.TINY_SHA256):
            raise ValueError('Yarn 来源不符')
        if a.mode == 'flow':
            if a.target not in ('实体注册','实体注册流程','entity-registration'):
                raise ValueError('映射库不含调用链；请查具体声明或框架 route')
            return entity_flow(a, db)
        rows = list(islice(yarn_docs.query(db,a.target,a.descriptor),a.offset,a.offset+a.limit+1))
    if not rows:
        raise ValueError('无匹配映射：'+a.target)
    if a.mode == 'json':
        print(json.dumps(dict(artifact=yarn_docs.ARTIFACT,results=rows[:a.limit],truncated=len(rows)>a.limit),ensure_ascii=False,separators=(',',':')))
    else:
        print(a.version,a.mapping,'build.3 映射声明')
        mc_output.mapped(rows[:a.limit],a.mapping)
        if len(rows)>a.limit:
            print('… --offset',a.offset+a.limit)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', required=True, choices=['1.21.1','26.4'])
    parser.add_argument('--mapping', choices=['mojmap','yarn','intermediary'], default='mojmap')
    parser.add_argument('--loader', choices=['fabric','neoforge'])
    parser.add_argument('--mode',choices=['compact','flow','source','json','full'],default='compact')
    parser.add_argument('--json',dest='mode',action='store_const',const='json')
    parser.add_argument('--limit',type=int,default=6)
    parser.add_argument('--offset',type=int,default=0)
    parser.add_argument('--source',type=Path)
    parser.add_argument('--focus',help='类入口方法名片段')
    parser.add_argument('--descriptor',help='Yarn 或 intermediary 描述符')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--build', action='store_true')
    group.add_argument('target', nargs='?')
    args = parser.parse_args()
    try:
        if args.limit < 1 or args.offset < 0:
            parser.error('分页参数无效')
        if args.build and args.mapping != 'mojmap':
            parser.error('构建只支持原版行为库')
        if args.build:
            build(args.version, args.source)
        elif args.mapping != 'mojmap':
            if args.focus or args.mode == 'full':
                parser.error('请使用 yarn_docs.py --full 或精确成员名')
            mapped(args)
        elif args.descriptor or args.loader:
            parser.error('原版行为库不接受描述符和加载器')
        elif args.mode == 'full':
            print(query(args.version,args.target))
        else:
            vanilla(args)
    except (ValueError, sqlite3.Error, OSError, KeyError, BadZipFile) as error:
        parser.error(str(error))
