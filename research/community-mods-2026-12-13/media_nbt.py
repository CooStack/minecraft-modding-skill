"""从关系分片定位 ZIP 成员；只写独立媒体缓存和中文索引。"""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from contextlib import closing
import hashlib
import json
import re
import sqlite3
import struct
import tempfile
import zipfile
import zlib

from resource_links import Path, cache, docs, dump, readonly, shard, snapshots

out = cache/'media'
limit = 64 << 20
version = 4


def audio(raw):
    pos = 0
    while pos < len(raw):
        magic, ver, flags, end, serial, seq, _, n = struct.unpack_from('<4sBBqIIIB', raw, pos)
        if magic != b'OggS' or ver:
            raise ValueError(('Ogg', pos, magic))
        start = pos+27+n
        stop = start+sum(raw[pos+27:start])
        if stop > len(raw):
            raise ValueError('截断页')
        if not pos:
            stream = serial
            header = raw[start:stop]
            if header.startswith(b'\x01vorbis'):
                codec, channels, rate, skip = 'Vorbis',header[11],struct.unpack_from('<I',header,12)[0],0
            elif header.startswith(b'OpusHead'):
                codec, channels, rate, skip = 'Opus',header[9],48000,struct.unpack_from('<H',header,10)[0]
            else:
                raise ValueError(header[:16])
        if stream != serial:
            raise ValueError('多流')
        pos = stop
    if not pos or not flags & 4 or end < skip or not channels or not rate:
        raise ValueError('无有效结束页或音频参数')
    return codec,channels,rate,(end-skip)/rate


def unpack(raw):
    fmt = 'gzip' if raw.startswith(b'\x1f\x8b') else 'zlib' if raw.startswith(b'x') else 'raw'
    issue = None
    if fmt != 'raw':
        decoder = zlib.decompressobj(47)
        raw = decoder.decompress(raw,limit+1)
        if len(raw)>limit or not decoder.eof:
            raise ValueError('压缩流截断或超限')
        if decoder.unused_data:
            issue = f'完整首流后有 {len(decoder.unused_data)} 字节，未解析尾部'
    pos = 0
    types = ('end','byte','short','int','long','float','double','byte[]','string','list','compound','int[]','long[]')
    counts = Counter()

    def number(code):
        nonlocal pos
        value, = struct.unpack_from('>'+code,raw,pos)
        pos += struct.calcsize('>'+code)
        return value

    def text():
        nonlocal pos
        n = number('H')
        pos += n
        value = raw[pos-n:pos].replace(b'\xc0\x80',b'\0').decode('utf8','surrogatepass')
        return value if value.isascii() else value.encode('utf-16-le','surrogatepass').decode('utf-16-le')

    def tag(t,depth):
        nonlocal pos
        if depth>96 or not 1<=t<=12:
            raise ValueError('深度或类型越界')
        counts[types[t]] += 1
        if t<=6:
            return number(' bhiqfd'[t])
        if t==8:
            return text()
        if t==10:
            result = {}
            while k := number('B'):
                name = text()
                result[name] = tag(k,depth+1)
            return result
        k = number('B') if t==9 else {7:1,11:3,12:4}[t]
        n = number('i')
        if not 0<=n<=min(len(raw)-pos,2000000):
            raise ValueError(('长度越界',n))
        if 1<=k<=6:
            code = '>'+str(n)+' bhiqfd'[k]
            values = struct.unpack_from(code,raw,pos)
            pos += struct.calcsize(code)
            if t==9:
                counts[types[k]] += n
            return values
        return [tag(k,depth+1) for _ in range(n)]

    kind = number('B')
    name = text()
    value = tag(kind,0)
    if pos!=len(raw):
        raise ValueError(('尾部偏移',pos,len(raw)))
    return fmt,types[kind],name,counts,value,issue


def nbt(db,i,raw):
    fmt,kind,name,counts,obj,issue = unpack(raw)
    template = isinstance(obj,dict) and {'size','blocks'}<=obj.keys()
    size = blocks = entities = None
    if template:
        obj = obj.copy()
        size = dump(obj.pop('size'))
        palettes = obj.pop('palettes',None) or [obj.pop('palette',[])]
        for p,states in enumerate(palettes):
            if not states and obj['blocks']:
                issue = '无调色板，仅保留状态编号'
            db.executemany('insert into palette values(?,?,?,?,?)',((i,p,s,v.get('Name',v.get('name',v.get('id'))),dump(v)) for s,v in enumerate(states)))
        rows = obj.pop('blocks')
        missing = [v for v in rows if 'pos' not in v or 'state' not in v]
        if missing:
            obj['_incomplete_blocks'] = missing
            rows = [v for v in rows if 'pos' in v and 'state' in v]
            issue = '无完整调色板或坐标，残缺记录见 extra._incomplete_blocks'
        blocks = len(rows)
        db.executemany('insert into block values(?,?,?,?,?)',((i,*v['pos'],v['state']) for v in rows))
        for v in rows:
            if 'nbt' in v:
                b = v['nbt']
                db.execute('insert into tile values(?,?,?,?,?,?,?,?,?,?)',(i,*v['pos'],b.get('id'),b.get('pool'),b.get('name'),b.get('target'),b.get('LootTable'),dump(b)))
        mobs = obj.pop('entities',[])
        entities = len(mobs)
        db.executemany('insert into entity values(?,?,?)',((i,v.get('nbt',{}).get('id'),dump(v)) for v in mobs))
    db.execute('insert into nbt values(?,?,?,?,?,?,?,?,?)',(i,fmt,kind,name,dump(counts),size,blocks,entities,dump(obj)))
    return issue


def parse(db,i,path,raw):
    if path.lower().endswith('.nbt'):
        return nbt(db,i,raw)
    elif path.lower().endswith('.ogg'):
        m = re.search(r'(?:^|/)assets/([^/]+)/sounds/(.+)\.ogg$',path)
        issue = None
        try:
            values = audio(raw)
        except (ValueError,struct.error) as e:
            start = 27+raw[26] if len(raw)>26 else 0
            if not start or not raw.startswith(b'OggS') or raw[start:start+7]!=b'\x01vorbis':
                raise
            values = 'Vorbis',raw[start+11],struct.unpack_from('<I',raw,start+12)[0],None
            issue = '仅识别首包，未计时：'+str(e)
        db.execute('insert into audio values(?,?,?,?,?,?)',(i,m[1]+':'+m[2] if m else None,*values))
        return issue
    else:
        m = re.search(r'(?:^|/)assets/([^/]+)/sounds.json$',path)
        for key,v in json.loads(raw).items():
            event = (m[1]+':' if m else '')+key
            db.execute('insert into event values(?,?,?)',(i,event,dump(v)))
            for j,s in enumerate(v.get('sounds',[])):
                item = {'name':s} if isinstance(s,str) else s
                ref = item['name']
                db.execute('insert into sound values(?,?,?,?,?,?)',(i,event,j,item.get('type','file'),ref if ':' in ref else 'minecraft:'+ref,dump(item)))


def build(r):
    source = shard(r)
    dest = out/source.name
    with readonly(source) as old:
        meta = old.execute('select * from meta').fetchone()
        if meta[:3] != (r['sha'],r['scope'],r['sha256']):
            raise ValueError(source)
        files = old.execute("select path from resource where path like '%.ogg' or path like '%.nbt' or path like '%/sounds.json' or path='sounds.json' order by path").fetchall()
    key = (*meta,version,hashlib.sha256(dump(files).encode()).hexdigest())
    if dest.exists():
        with readonly(dest) as db:
            if db.execute('select * from meta').fetchone()==key:
                return 0
    archive = cache/(r['sha']+'.zip')
    with archive.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=r['sha256']:
            raise ValueError(archive)
    with tempfile.NamedTemporaryFile(dir=out,suffix='.building',delete=False) as f:
        temp = Path(f.name)
    with closing(sqlite3.connect(temp)) as db, zipfile.ZipFile(archive) as z:
        db.executescript('''
            create table meta(sha,scope,digest,source_version,version,paths_hash);
            create table file(id integer primary key,path unique,bytes,issue);
            create table audio(id integer primary key,resource,codec,channels,hz,seconds);
            create table event(id,event,definition);
            create table sound(id,event,ordinal,type,ref,options);
            create table nbt(id integer primary key,compression,kind,name,types,size,blocks,entities,extra);
            create table palette(id,variant,state,name,detail);
            create table block(id,x,y,z,state);
            create table tile(id,x,y,z,name,pool,connector,target,loot,detail);
            create table entity(id,name,detail);
        ''')
        db.execute('insert into meta values(?,?,?,?,?,?)',key)
        members = {v.filename.partition('/')[2]:v for v in z.infolist()}
        for i,(path,) in enumerate(files,1):
            info = members[path]
            db.execute('savepoint member')
            issue = None
            try:
                if info.file_size>limit or info.file_size>max(1,info.compress_size)*1000:
                    raise ValueError('ZIP 大小或压缩比超限')
                with z.open(info) as f:
                    issue = parse(db,i,path,f.read(limit+1))
                if path.lower().endswith('.nbt') and db.execute('select 1 from palette where id=? and name is null limit 1',(i,)).fetchone():
                    issue = '调色板缺少方块名称，保留原始状态'
            except (ValueError,KeyError,TypeError,IndexError,AttributeError,struct.error,zlib.error,zipfile.BadZipFile,RecursionError) as e:
                db.execute('rollback to member')
                issue = type(e).__name__+': '+str(e)[:300]
            db.execute('release member')
            db.execute('insert into file values(?,?,?,?)',(i,path,info.file_size,issue))
        db.executescript('''
            create index resource on audio(resource);
            create index ref on sound(ref);
            create index state on palette(id,state,variant);
            create index location on block(id);
            create index tile_id on tile(id);
            create index entity_id on entity(id);
        ''')
    temp.replace(dest)
    print(r['id'],len(files),flush=True)
    return 1


def report(rows):
    totals = Counter()
    formats = Counter()
    body,issues,examples = [],[],{}
    queries = {
        '事件与录音': "select s.event,f.path,a.channels,a.hz,round(a.seconds,3) from sound s join audio a on s.ref=a.resource join file f on f.id=a.id where s.type='file' limit 1",
        '拼图': "select path,x,y,z,pool,connector,target from tile join file using(id) where pool not in ('minecraft:empty','minecraft:') and target not in ('minecraft:empty','minecraft:') limit 1",
        '容器': 'select path,x,y,z,loot from tile join file using(id) where loot is not null limit 1',
        '实体': 'select path,name from entity join file using(id) where name is not null limit 1',
        '其他 NBT': 'select path,kind,substr(extra,1,100) from nbt join file using(id) where size is null limit 1',
    }
    for r in sorted(rows,key=lambda r:(r['id'],r['sha'])):
        dest = out/shard(r).name
        with readonly(dest) as db:
            if db.execute('pragma quick_check').fetchone()!=('ok',):
                raise ValueError(dest)
            c = Counter()
            for path,issue in db.execute('select path,issue from file'):
                c[path.lower().rsplit('.',1)[1]] += 1
                if issue:
                    issues.append([r['id'],dest.name,path,issue])
                    c['issue'] += 1
            for table in ('audio','event','sound','nbt','block','palette','tile','entity'):
                c[table+'_rows'] = db.execute('select count(*) from '+table).fetchone()[0]
            c['templates'],blocks,entities = db.execute('select count(size),total(blocks),total(entities) from nbt').fetchone()
            if blocks!=c['block_rows'] or entities!=c['entity_rows']:
                raise ValueError(dest)
            c['pools'],c['loot'] = db.execute('select count(pool),count(loot) from tile').fetchone()
            c['timed'] = db.execute('select count(seconds) from audio').fetchone()[0]
            formats.update(dict(db.execute('select codec,count(*) from audio group by codec')))
            formats.update(dict(db.execute('select compression,count(*) from nbt group by compression')))
            for title,sql in queries.items():
                if title not in examples and (sample:=db.execute(sql).fetchone()):
                    examples[title] = f"- {title}（{r['id']} `{r['sha'][:10]}`）：`{dump(sample)}`"
            totals.update(c)
            label = r['id']+' '+'、'.join(r['labels'])
            body.append('| '+label+' | `'+dest.stem+'` | '+' | '.join(str(c[k]) for k in columns)+' |')
    t = totals
    summary = f'''# 社区声音与结构模板

按提交和范围统计 {len(rows)} 个分片，同一文件跨提交重复计数。OGG {t['ogg']} 个，识别格式 {t['audio_rows']}，取得时长 {t['timed']}；声音定义文件 {t['json']} 个，事件 {t['event_rows']} 条，候选音源 {t['sound_rows']} 条。NBT {t['nbt']} 个，读出 {t['nbt_rows']}，其中模板 {t['templates']} 个。格式计数：`{dump(formats)}`。

模板含 {t['palette_rows']} 个调色板状态、{t['block_rows']} 条方块记录（含空气）、{t['tile_rows']} 条方块附加 NBT、{t['entity_rows']} 条实体记录。带 pool 的方块 {t['pools']} 个，带顶层 LootTable 的方块 {t['loot']} 个。模板按字段识别，包含教学场景。确认模板是否参与世界生成时，需追查结构注册和放置入口。

## 查证实例

录音列为事件、路径、通道、Hz、秒；拼图为路径、XYZ、池、连接名、目标；容器为路径、XYZ、表；实体为路径和 ID。声音按同分片静态资源名匹配，实际选曲和加载顺序另查事件配置、播放逻辑与资源包优先级。时长按末页 granule 估算，不解码播放。遵守各项目资产许可。

{chr(10).join(examples.values())}

## 本地回查

仓库根目录执行 `python -B -X utf8 research/community-mods-2026-12-13/media_nbt.py`。只读本地 ZIP 与 relations 分片。初建校验 ZIP SHA-256，按提交、范围、摘要、版本及路径集合增量复用。SQLite 位于 `research/community-cache/media/`，表内分片键后加 `.sqlite`，未随技能分发。`meta` 记录来源；`file.id` 只在本分片有效。`event.definition` 与 `sound.options` 保存定义和音源参数，`type=event` 指向其他事件。`nbt.types` 为标签计数，`extra` 为模板剩余字段或其他根值；数值转 JSON 后不保留逐项原始位宽。`palette.detail` 含状态属性，`tile.detail` 和 `entity.detail` 可查原始字段的 JSON 投影。

```sql
SELECT s.event,s.options,f.path,a.* FROM sound s JOIN audio a ON s.ref=a.resource JOIN file f ON f.id=a.id WHERE s.type='file' LIMIT 20;
SELECT f.path,n.size,b.x,b.y,b.z,p.name,p.detail FROM file f JOIN nbt n USING(id) JOIN block b USING(id) JOIN palette p USING(id,state) WHERE p.variant=0 AND f.path LIKE '%nbt' LIMIT 20;
SELECT path,x,y,z,pool,connector,target,loot,detail FROM tile JOIN file USING(id) WHERE pool IS NOT NULL OR loot IS NOT NULL LIMIT 20;
```

## 分项目快照

| 项目与基线 | 分片键 | OGG | 定义文件 | 事件 | NBT | 模板 | 方块 | 附加 NBT | 实体 | 池 | 表 | 异常 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
'''
    errors = [f'- `{dump(row)}`' for row in issues] or ['无。']
    (docs/'media-nbt.md').write_text(summary+'\n'.join(body)+f'\n\n## 解析异常（{len(issues)}）\n\n'+'\n'.join(errors)+'\n','utf8')
    (out/'issues.json').write_text(dump(issues),'utf8')
    print(t,formats,examples,issues[:3])


columns = ('ogg','json','event_rows','nbt','templates','block_rows','tile_rows','entity_rows','pools','loot','issue')


if __name__=='__main__':
    out.mkdir(exist_ok=True)
    rows = snapshots(False)
    if {shard(r) for r in rows} != set(shard(rows[0]).parent.glob('*.sqlite')):
        raise ValueError('分片集合与快照不一致')
    with ProcessPoolExecutor(4) as pool:
        print('重建分片',sum(pool.map(build,rows)))
    report(rows)
