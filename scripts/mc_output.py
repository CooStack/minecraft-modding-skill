"""将索引记录格式化为紧凑的符号、签名和源码视图。"""
from itertools import groupby
import re


def signature(name, desc, params=()):
    primitives = dict(zip('BCDFIJSZV', 'byte char double float int long short boolean void'.split()))
    types = []
    for array, obj, scalar in re.findall(r'(\[*)(?:L([^;]+);|([BCDFIJSZV]))', desc):
        types.append((obj.split('/')[-1] if obj else primitives[scalar]) + '[]' * len(array))
    result = types.pop()
    if not desc.startswith('('):
        return f'{name}: {result}'
    if len(params) == len(types):
        types = [f"{t} {p['name']}" for t, p in zip(types, params)]
    return f"{name}({', '.join(types)}) → {result}"


def mapped(rows, namespace='yarn'):
    for owner, group in groupby(rows, lambda r: r['owner' if namespace == 'yarn' else 'owner_i']):
        print(owner.replace('/', '.'))
        for row in group:
            value = ''
            if row['kind'] != 'class':
                desc = row['desc_y' if namespace == 'yarn' else 'desc_i']
                value = signature(row[namespace], desc, row['parameters'])
            doc = ' '.join((row['doc'] or '').split())
            if len(doc) > 140:
                doc = doc[:139] + '… (yarn_docs.py --full)'
            print(f"  tiny:{row['line']} {value} {doc}".rstrip())


def atlas(rows):
    for path, group in groupby(rows, lambda r: r['path']):
        items = list(group)
        first = items[0]
        if 'text' in first:
            print(path)
            for r in items:
                print(f"{r['line']} {r['text']}")
        elif 'kind' not in first:
            print(path + ':' + ','.join(str(r['line']) for r in items))
        else:
            warning = ' 语法恢复' if first['syntax_error'] else ''
            print(f"{path[:-5].replace('/', '.')} [{first['side']}]{warning}")
            for r in items:
                owner = r['owner'] or ''
                prefix = owner.partition('.')[2] if owner.split('.')[0] == path.split('/')[-1][:-5] else owner
                name = owner if r['kind'] == 'class' else (prefix + '#' if prefix else '') + r['name']
                params = re.sub(r'\s+p_\d+_(?=\s*[,)])', '', r['params'] or '')
                print(f"  {r['line']}-{r['last']} {name}{params}")


def framework(rows):
    previous = None
    for row in rows:
        if 'topic' in row:
            entries = [e['symbol'] for e in row.get('entries', [])] or row['targets']
            print(row['topic'] + ':', ' '.join(entries))
            if 'entries' in row:
                print(row['note'])
        elif 'classes' in row:
            print(row['module'], row['classes'])
        else:
            key = row['owner'], row['module']
            if key != previous:
                print(*key, '已废弃' if row['deprecated'] else '')
                previous = key
            if 'name' in row:
                print(' ', signature(row['name'], row.get('yarn_desc', row['desc'])),
                      '已废弃' if row['obsolete'] else '')
