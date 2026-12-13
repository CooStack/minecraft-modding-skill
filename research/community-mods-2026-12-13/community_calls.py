"""按原分片的方法坐标索引调用与行为线索，不存放上游方法正文。"""
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from contextlib import closing
from functools import lru_cache
import json
from pathlib import Path
import sqlite3
from zipfile import ZipFile

from tree_sitter_language_pack import get_parser
from portable import cache, target, encode, catalog, verified_archive


@lru_cache(None)
def parser(extension):
    return get_parser({'.kt':'kotlin','.java':'java','.scala':'scala'}[extension])


def identifiers(node):
    names = []
    stack = [node]
    while stack and len(names)<8:
        current = stack.pop()
        if current.type in ('identifier','type_identifier','simple_identifier','true','false','null','null_literal','boolean_literal'):
            word = current.text.decode()
            if word not in names:
                names.append(word)
        elif current.type not in ('block','class_body','lambda_expression','lambda_literal','anonymous_function'):
            stack.extend(reversed(current.named_children))
    return names


def calls(node,flow):
    """只看最近一层方法体，匿名实现另计，标出回调中的调用。"""
    body = node.child_by_field_name('body') or next((c for c in node.named_children if c.type=='function_body'),None)
    if body is None:
        return
    stack = [(body,False)]
    while stack:
        current,callback = stack.pop()
        kind = current.type
        if kind in ('class_body','template_body','function_declaration','function_definition','method_declaration'):
            continue
        if kind in ('lambda_expression','lambda_literal','anonymous_function'):
            callback = True
        action = None
        condition = current.child_by_field_name('condition')
        if condition:
            action,subject = 'condition',condition
        elif kind in ('assignment_expression','assignment','update_expression','postfix_expression','prefix_expression'):
            if kind not in ('postfix_expression','prefix_expression') or any(c.type in ('++','--') for c in current.children):
                action,subject = 'write',current.child_by_field_name('left') or current
        elif kind in ('return_statement','return_expression','throw_statement','throw_expression','break_statement','continue_statement'):
            action,subject = kind.split('_')[0],current
        elif kind=='jump_expression' and current.child_count and current.children[0].type in ('return','throw','break','continue'):
            action,subject = current.children[0].type,current
        elif kind in ('switch_label','when_entry','case_clause'):
            action,subject = 'case',current.named_children[0] if current.named_child_count else current
        elif kind=='method_reference':
            action,subject = 'reference',current
        elif kind=='variable_declarator' and current.child_by_field_name('value'):
            action,subject = 'local',current.child_by_field_name('name')
        elif kind in ('property_declaration','val_definition','var_definition') and current.named_child_count:
            action,subject = 'local',current.named_children[0]
        if action and subject:
            flow.append((current.start_point.row+1,action,identifiers(subject),int(callback)))
        name = None
        if kind=='method_invocation':
            name = current.child_by_field_name('name')
        elif kind=='call_expression' and current.named_child_count:
            fn = current.child_by_field_name('function') or current.named_children[0]
            if fn.type=='field_expression':
                name = fn.child_by_field_name('field')
            elif fn.type=='navigation_expression':
                suffix = fn.named_children[-1]
                if suffix.named_child_count:
                    name = suffix.named_children[-1]
            elif fn.type in ('identifier','simple_identifier'):
                name = fn
        if name and name.type in ('identifier','simple_identifier'):
            yield name.start_point.row+1,name.text.decode(),int(callback)
        stack.extend((n,callback) for n in reversed(current.named_children))


def extract(raw,extension):
    root = parser(extension).parse(raw).root_node
    stack = [root]
    while stack:
        node = stack.pop()
        if node.type in ('method_declaration','constructor_declaration','compact_constructor_declaration',
                         'function_declaration','function_definition','secondary_constructor','annotation_type_element_declaration'):
            name = node.child_by_field_name('name') or next((c for c in node.named_children if c.type=='simple_identifier'),None)
            if name or node.type=='secondary_constructor':
                label = name.text.decode() if name else 'constructor'
                flow = []
                sites = None if node.type=='annotation_type_element_declaration' else sorted(calls(node,flow),key=lambda x:x[0])
                yield label,(name or node).start_point.row+1,node.end_point.row+1,sites,flow
        stack.extend(reversed(node.named_children))


def collect(row):
    sha = row['sha']
    groups = defaultdict(list)
    stats = Counter()
    with closing(sqlite3.connect((cache/(sha+'.sqlite')).as_uri()+'?mode=ro',uri=True)) as db, ZipFile(verified_archive(cache,row)) as z:
        assert db.execute('select * from meta').fetchone()==(sha,row['sha256'])
        prefix = z.namelist()[0].split('/')[0]+'/'
        records = defaultdict(list)
        for fid,path,owner,name,start,end in db.execute('''select file,path,owner,name,line,last from symbols s
            join files f on file=f.id where s.kind='method' order by file,s.rowid'''):
            if path.startswith(row['scope']):
                records[fid,path].append((owner,name,start,end))
        for (fid,path),methods in records.items():
            raw = z.read(prefix+path).decode('utf8',errors='replace').encode('utf8')
            parsed = defaultdict(list)
            for name,start,end,sites,flow in extract(raw,Path(path).suffix):
                parsed[name,start,end].append((sites,flow))
            for owner,name,start,end in methods:
                stats['declarations']+=1
                candidates = parsed.get((name,start,end),())
                if len(candidates)!=1:
                    stats['missing' if not candidates else 'ambiguous']+=1
                    continue
                sites,flow = candidates[0]
                if sites is None:
                    stats['annotation']+=1
                    continue
                stats.update(s[1] for s in flow)
                if flow or sites:
                    groups[fid//256].append((fid,owner,name,start,end,sites,flow))
                if not sites:
                    stats['empty']+=1
                    continue
                stats['methods']+=1
                stats['calls']+=len(sites)
                stats['callbacks']+=sum(s[2] for s in sites)
    return sha,stats,[(sha,block,encode(group)) for block,group in groups.items()]


def main():
    rows = {r['sha']:r for r in catalog()+json.loads((target/'snapshots.json').read_bytes()) if 'warning' not in r}
    total = Counter()
    with closing(sqlite3.connect(':memory:')) as db, ProcessPoolExecutor(max_workers=5) as pool:
        db.executescript('''create table meta(sha primary key,digest,stats);
            create table sites(sha,block,body,primary key(sha,block)) without rowid;''')
        for i,(sha,stats,blocks) in enumerate(pool.map(collect,rows.values()),1):
            db.execute('insert into meta values(?,?,?)',(sha,rows[sha]['sha256'],json.dumps(stats,sort_keys=True)))
            db.executemany('insert into sites values(?,?,?)',blocks)
            total.update(stats)
            if i%20==0:
                print(i,total,flush=True)
        db.commit()
        with closing(sqlite3.connect(target/'calls.sqlite')) as disk:
            db.backup(disk)
            assert disk.execute('pragma integrity_check').fetchone()==('ok',)
    print(len(rows),total)


if __name__=='__main__':
    main()
