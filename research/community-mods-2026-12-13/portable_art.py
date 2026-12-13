"""把模型结构、动画轨道统计及引用关系打包，不含几何坐标或原图。"""
from collections import Counter, defaultdict
from contextlib import closing
import json
from pathlib import PureWindowsPath
import sqlite3

from portable import target, catalog, encode
from resource_links import shard, readonly


def clips(obj):
    animations = obj.get('animations')
    if not isinstance(animations,dict):
        return
    for name,clip in animations.items():
        if not isinstance(clip,dict):
            continue
        tracks = []
        for bone,channels in (clip.get('bones') or {}).items():
            if not isinstance(channels,dict):
                continue
            for channel in ('position','rotation','scale'):
                if channel not in channels:
                    continue
                keys = channels[channel]
                times = []
                if isinstance(keys,dict):
                    for stamp in keys:
                        try:
                            times.append(float(stamp))
                        except ValueError:
                            continue
                tracks.append([bone,channel,len(times),min(times,default=None),max(times,default=None)])
        events = {key:len(clip[key]) for key in ('timeline','sound_effects','particle_effects') if isinstance(clip.get(key),dict)}
        yield [name,clip.get('animation_length'),clip.get('loop'),tracks,events]


def describe(kind,content,detail):
    info = json.loads(detail)
    info.pop('bytes',None)
    info.pop('fields',None)
    if kind not in ('geometry','animation','bbmodel','epic_track'):
        return info
    obj = json.loads(content)
    if not isinstance(obj,dict):
        return info
    if kind=='geometry':
        info['geometry']=[]
        for geo in obj.get('minecraft:geometry') or []:
            desc = geo.get('description',{})
            bones = [[b.get('name'),b.get('parent'),len(b.get('cubes') or [])] for b in geo.get('bones',[])]
            info['geometry'].append([desc.get('identifier'),desc.get('texture_width'),desc.get('texture_height'),bones])
    if kind=='animation':
        info['clips']=list(clips(obj))
        meta = obj.get('animation')
        if isinstance(meta,dict):
            info.update(frameTime=meta.get('frametime',1),interpolate=meta.get('interpolate',False),frames=len(meta['frames']) if 'frames' in meta else 'auto')
    if kind=='epic_track':
        info['joints']=[[joint.get('name'),len(joint.get('time',[])),len(joint.get('transform',[]))]
                        for joint in obj['animation'] if isinstance(joint,dict)]
    if kind=='bbmodel':
        info['sequences']=[[a.get('name'),a.get('length'),a.get('loop')] for a in obj.get('animations',[]) if isinstance(a,dict)]
    return info


def build():
    rows = {r['sha']:r for r in catalog()+json.loads((target/'snapshots.json').read_bytes()) if 'warning' not in r}
    counts = Counter()
    with closing(sqlite3.connect(':memory:')) as out:
        out.executescript('''create table meta(sha primary key,digest,scope);
            create table art(sha,block,content,primary key(sha,block)) without rowid;''')
        for sha,row in rows.items():
            with readonly(shard(row)) as db:
                assert db.execute('select * from meta').fetchone()==(sha,row['scope'],row['sha256'],3)
                out.execute('insert into meta values(?,?,?)',(sha,row['sha256'],row['scope']))
                links = defaultdict(list)
                for src,ptr,role,ref,path in db.execute("select src,ptr,role,ref,target from edge where role in ('texture','model','parent')"):
                    if ptr.endswith(('/relative_path','/path')) or PureWindowsPath(ref).anchor or ref.startswith(('file:','~')) or '..' in ref.split('/'):
                        continue
                    links[src].append((role,ref,path,ptr))
                block = []
                cursor = db.execute('''select id,path,kind,content,detail,issue from resource where kind in
                     ('geometry','animation','texture','model','items','state','epic_track','bbmodel','obj','poser','particles') order by id''')
                for fid,path,kind,content,detail,issue in cursor:
                    info = describe(kind,content,detail)
                    refs = links.get(fid,[])
                    counts[kind]+=1
                    counts['links']+=len(refs)
                    counts['clips']+=len(info.get('clips',[]))
                    counts['tracks']+=sum(len(c[3]) for c in info.get('clips',[]))
                    block.append([path,kind,info,refs,issue.split(':',1)[0]])
                    if len(block)==128:
                        out.execute('insert into art values(?,?,?)',(sha,fid,encode(block)))
                        block.clear()
                if block:
                    out.execute('insert into art values(?,?,?)',(sha,fid,encode(block)))
        out.commit()
        with closing(sqlite3.connect(target/'art.sqlite')) as dest:
            out.backup(dest)
            assert dest.execute('pragma integrity_check').fetchone()==('ok',)
    print(len(rows),counts)


if __name__=='__main__':
    build()
