"""按已核实的宿主命名空间关联跨模组导入和对应版本声明。"""
from collections import Counter, defaultdict
from contextlib import closing
import json
import re
import sqlite3
from zipfile import ZipFile
import zlib

from portable import cache, catalog, target, verified_archive


# 只把宿主源码里的自有包归给对应项目，避免把兼容用的 Fabric、AppleSkin 桩归给调用方。
prefixes = {
    'geckolib':('com.geckolib.', 'software.bernie.geckolib.'),
    'ae2':('appeng.',), 'mekanism':('mekanism.',), 'create':('com.simibubi.create.',),
    'theurgy':('com.klikli_dev.theurgy.',), 'occultism':('com.klikli_dev.occultism.',),
    'vampirism':('de.teamlapen.vampirism.',), 'playerrevive':('team.creative.playerrevive.',),
    'farmers-delight':('vectorwing.farmersdelight.',),
}


def inputs(db,r):
    sha = r['sha']
    assert db.execute('select digest,scope from snapshots where sha=?',(sha,)).fetchone()==(r['sha256'],r['scope'])
    files = {fid:(path,pkg) for body, in db.execute('select body from paths where sha=?',(sha,))
             for fid,path,kind,pkg,*_ in json.loads(zlib.decompress(body)) if kind=='code'}
    packages = tuple(prefix for values in prefixes.values() for prefix in values)
    for body, in db.execute("select body from blocks where mode='imports' and sha=?",(sha,)):
        for name,fid,line in json.loads(zlib.decompress(body)):
            if fid in files and name.startswith(packages):
                yield 'import',files[fid][0],line,name
    if r['id']=='neo-origins':
        path = next(p for p,_ in files.values() if p.endswith('/compat/animation/MorphAnimationBridges.java'))
        with ZipFile(verified_archive(cache,r)) as z:
            data = z.read(z.namelist()[0].split('/')[0]+'/'+path).decode('utf8')
            for line,text in enumerate(data.splitlines(),1):
                for name in re.findall(r'"((?:software\.bernie\.|com\.)geckolib\.animatable\.GeoEntity)"',text):
                    yield 'reflection',path,line,name
    if r['id'] in prefixes:
        for body, in db.execute("select body from blocks where mode='symbol' and sha=?",(sha,)):
            for _,fid,kind,owner,line,*_ in json.loads(zlib.decompress(body)):
                if kind=='class':
                    path,pkg = files[fid]
                    name = pkg+'.'+owner
                    if name.startswith(prefixes[r['id']]):
                        yield 'declaration',path,line,name


def main():
    rows = [r for r in catalog()+json.loads((target/'snapshots.json').read_bytes()) if 'warning' not in r]
    seen = {}
    declarations = defaultdict(list)
    with closing(sqlite3.connect((target/'portable.sqlite').as_uri()+'?mode=ro',uri=True)) as db:
        for r in rows:
            if r['sha'] not in seen:
                seen[r['sha']] = list(inputs(db,r))
            for kind,path,line,name in seen[r['sha']]:
                if kind=='declaration':
                    declarations[r['mc'],r['id'],name].append([r['sha'],path,line])
    links = defaultdict(list)
    counts = Counter()
    for r in rows:
        for kind,path,line,name in seen[r['sha']]:
            if kind=='declaration':
                continue
            host = next(key for key,packages in prefixes.items() if name.startswith(packages))
            if host==r['project']:
                continue
            options = declarations.get((r['mc'],host,name))
            match = 'type' if options else 'wildcard' if name.endswith('.*') else 'unresolved'
            if not options:
                options = declarations.get((r['mc'],host,name.rpartition('.')[0]),[])
                if options:
                    match = 'owner'
            links[r['mc']+'/'+r['sha']].append([host,kind,path,line,name,match,options])
            counts[r['mc'],r['id'],host,match]+=1
    (target/'links.json').write_bytes((json.dumps(links,ensure_ascii=False,indent=1)+'\n').encode())
    for key in sorted(counts):
        print(*key,counts[key])


if __name__=='__main__':
    main()
