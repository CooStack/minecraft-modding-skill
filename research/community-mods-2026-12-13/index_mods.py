"""按提交分片构建只读社区库。构建时依赖原版图谱解析器和 Pillow。"""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import hashlib
import io
import json
from pathlib import Path
import re
import sqlite3
import sys
import zipfile

from PIL import Image
from tree_sitter_language_pack import get_parser

from fetch import cache, here, resolve

sys.path.insert(0, str(here.parents[1]/'scripts'))
from mc_atlas import scan


def other(parser, raw):
    root = parser.parse(raw).root_node
    symbols, refs = [], {}
    stack = [(root, '')]
    while stack:
        node, owner = stack.pop()
        if node.type in ('identifier','simple_identifier','type_identifier'):
            refs.setdefault(node.text.decode(),set()).add(node.start_point.row+1)
        kind = None
        if node.type in ('class_declaration','object_declaration','class_definition','object_definition','trait_definition','companion_object'):
            kind = 'class'
        elif node.type in ('function_declaration','function_definition','secondary_constructor'):
            kind = 'method'
        elif node.type in ('property_declaration','val_definition','var_definition') and node.parent.type not in ('statements','block'):
            kind = 'field'
        if kind:
            name = node.child_by_field_name('name') or node.child_by_field_name('pattern')
            if not name:
                name = next((c for c in node.named_children if c.type in ('simple_identifier','type_identifier','variable_declaration')),None)
            if name or node.type in ('companion_object','secondary_constructor'):
                word = name.text.decode().split(':')[0].strip() if name else ('Companion' if kind=='class' else 'constructor')
                if kind == 'class':
                    owner = (owner+'.'+word).strip('.')
                params = next((c for c in node.named_children if c.type in ('function_value_parameters','parameters')),None)
                symbols.append((kind,owner,word,(name or node).start_point.row+1,node.end_point.row+1,
                                ' '.join(params.text.decode().split()) if params else ''))
        stack.extend((child,owner) for child in reversed(node.named_children))
    return symbols,refs,[],root.has_error


def classify(path):
    p = '/'+path.lower()
    name = p.split('/')[-1]
    if name.endswith(('.java','.kt','.scala')):
        return 'code'
    if name.endswith('.png'):
        return 'texture'
    if name.endswith(('.png.mcmeta','.animation.json','.animation.json5')) or '/animations/' in p or '/animmodels/animations/' in p:
        return 'animation'
    if name.endswith(('.bbmodel','.geo.json','.obj','.gltf','.glb')) or '/models/' in p or '/geo/' in p:
        return 'model'
    if '/blockstates/' in p:
        return 'state'
    if re.search('/recipes?/',p):
        return 'recipe'
    if '/tags/' in p:
        return 'tag'
    if 'mixin' in name and name.endswith('.json'):
        return 'mixin'
    if name.startswith(('license','licence','copying','notice')):
        return 'license'
    if name.endswith(('.properties','.gradle','.gradle.kts','.toml','mod.json','pack.mcmeta','pom.xml')):
        return 'build'
    if '/data/' in p or name.endswith('.nbt'):
        return 'data'
    return 'other'


def describe(kind, raw):
    if kind == 'texture':
        with Image.open(io.BytesIO(raw)) as im:
            info = {'size':im.size}
            if im.width*im.height <= 1024*1024:
                colors = Counter(im.convert('RGBA').getdata())
                opaque = Counter({c[:3]:n for c,n in colors.items() if c[3]==255})
                info.update(colors=len(colors), transparent=sum(n for c,n in colors.items() if not c[3]),
                            main=['#%02x%02x%02x'%c for c,_ in opaque.most_common(5)])
        return info
    data = json.loads(raw)
    if not isinstance(data,dict):
        return {'shape':type(data).__name__}
    info = {k:data[k] for k in ('parent','type','texture_size','resolution','animation_length','loop','loader','frametime','interpolate') if k in data}
    if kind == 'animation' and 'animation' in data and isinstance(data['animation'],dict):
        a = data['animation']
        info.update(frameTime=a.get('frametime',1),frames=len(a['frames']) if 'frames' in a else 'auto',interpolate=a.get('interpolate',False))
    if 'elements' in data:
        elements=data['elements']
        info.update(elements=len(elements), uvFaces=sum('uv' in f for e in elements for f in e.get('faces',{}).values()))
    if isinstance(data.get('textures'),dict):
        info['textures']=dict(list(data['textures'].items())[:8])
    if data.get('minecraft:geometry'):
        geo = data['minecraft:geometry'][0]
        bones = geo.get('bones',[])
        info.update(bones=len(bones),parts=[b.get('name') for b in bones[:8]],cubes=sum(len(b.get('cubes',[])) for b in bones),
                    atlas=[geo.get('description',{}).get('texture_'+s) for s in ('width','height')])
    animations=data.get('animations')
    if isinstance(animations,(list,dict)):
        clips = list(animations.items()) if isinstance(animations,dict) else [(a.get('name'),a) for a in animations if isinstance(a,dict)]
        info.update(clips=len(clips),sample=[(k,v.get('animation_length',v.get('length')),v.get('loop'),len(v.get('bones',{}))) for k,v in clips[:6] if isinstance(v,dict)])
    if 'variants' in data:
        info['variants']=len(data['variants'])
    return info


def build(sha):
    archive=cache/(sha+'.zip')
    dest=cache/(sha+'.sqlite')
    if not archive.exists() or dest.exists():
        return
    with archive.open('rb') as f:
        digest=hashlib.file_digest(f,'sha256').hexdigest()
    parsers={ext:get_parser(lang) for ext,lang in [('java','java'),('kt','kotlin'),('scala','scala')]}
    temp=dest.with_suffix('.building')
    db=sqlite3.connect(temp)
    db.executescript('''
        pragma journal_mode=off;
        pragma synchronous=off;
        pragma temp_store=memory;
        create table meta(sha,digest);
        create table files(id integer primary key,path unique,kind,pkg,side,lines,issue,detail);
        create table symbols(file,kind,owner,name,line,last,params);
        create table refs(name,file,lines);
        create table evidence(file,line,body);
    ''')
    db.execute('insert into meta values(?,?)',(sha,digest))
    counts=Counter()
    with zipfile.ZipFile(archive) as z:
        for i,entry in enumerate(z.infolist()):
            if entry.is_dir():
                continue
            path=entry.filename.split('/',1)[-1]
            kind=classify(path)
            counts[kind]+=1
            detail,pkg,side,issue,lines='','','unknown','',0
            if kind in ('code','build','mixin'):
                raw=z.read(entry)
                lines=raw.count(b'\n')+1
                text=raw.decode('utf8',errors='replace')
                if kind=='code':
                    ext=path.split('.')[-1]
                    match=re.search(r'(?m)^\s*package\s+([\w.]+)',text)
                    pkg=match[1] if match else ''
                    side=next((s for s in ('test','client','datagen','server','common') if '/'+s+'/' in '/'+path.lower()),'unknown')
                    symbols,refs,_,error=(scan if ext=='java' else other)(parsers[ext],text.encode())
                    if error or '\ufffd' in text:
                        issue='syntax/encoding'
                    db.executemany('insert into symbols values(?,?,?,?,?,?,?)',((i,*s) for s in symbols))
                    db.executemany('insert into refs values(?,?,?)',((k,i,','.join(map(str,sorted(v)))) for k,v in refs.items()))
                db.executemany('insert into evidence values(?,?,?)',((i,n,s.strip()[:480]) for n,s in enumerate(text.splitlines(),1)
                    if s.strip() and (kind!='code' or re.search(r'^\s*(?:import |@|.*(?:[iI]s(?:Mod)?Loaded|ModList\.get|register\w*\(|["\'][a-z_]+:))',s))))
            elif kind=='texture' or kind in ('animation','model','recipe','state') and path.endswith(('.json','.mcmeta','.bbmodel')):
                try:
                    if entry.file_size>16*1024*1024:
                        issue='oversize'
                    else:
                        detail=json.dumps(describe(kind,z.read(entry)),ensure_ascii=False)
                except (OSError,ValueError,TypeError,KeyError,IndexError,AttributeError,Image.DecompressionBombError) as e:
                    issue=type(e).__name__
            db.execute('insert into files values(?,?,?,?,?,?,?,?)',(i,path,kind,pkg,side,lines,issue,detail))
    db.executescript('''
        create index sym on symbols(name collate nocase);
        create index owner on symbols(owner collate nocase);
        create index ref on refs(name collate nocase);
        create index kind on files(kind);
        create index ev on evidence(file);
    ''')
    db.close()
    temp.rename(dest)
    print(sha[:9],counts['code'],counts['texture'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--jobs',type=int,default=5)
    args=ap.parse_args()
    with ProcessPoolExecutor(args.jobs) as pool:
        list(pool.map(build,dict.fromkeys(r['sha'] for r in resolve())))
