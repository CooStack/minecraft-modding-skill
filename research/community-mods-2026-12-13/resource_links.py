"""只读社区快照，建立按提交和范围隔离的资源内容索引。"""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from contextlib import closing
import hashlib
import io
import json
from pathlib import Path
import re
import sqlite3
import tempfile
import zipfile

root = Path(__file__).resolve().parents[2]
cache = root/'research/community-cache'
out = cache/'relations'
docs = root/'references/community'


def dump(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'))


def snapshots(old):
    rows = [r for r in json.loads((docs/'manifest.json').read_text('utf8'))
            if r['id'] == r['project'] and r['status'] != '冲突']
    if not old:
        rows += json.loads((cache/'heads.json').read_text('utf8'))
    merged = {}
    for r in rows:
        key = r['sha'], r['scope']
        snap = merged.setdefault(key, dict(r, labels=[]))
        if snap['sha256'] != r['sha256'] or snap['id'] != r['id']:
            raise ValueError(key)
        snap['labels'].append(r['mc']+'·'+r['status'] if 'mc' in r else 'HEAD·'+r['branch'])
    return list(merged.values())


def shard(r):
    return out/(r['sha']+'-'+hashlib.sha256(r['scope'].encode()).hexdigest()[:12]+'.sqlite')


def readonly(path):
    return closing(sqlite3.connect(path.as_uri()+'?mode=ro', uri=True))


def identify(path, kind, obj):
    if path.endswith('.png.mcmeta'):
        return 'animation' if isinstance(obj.get('animation'), dict) else 'texture_meta' if obj else 'unknown_meta'
    if re.search(r'(?:^|/)data/[^/]+/advancements?/.+\.json$',path):
        return 'advancement'
    if path.endswith('.bbmodel'):
        return 'bbmodel'
    if path.endswith('.obj'):
        return 'obj'
    if 'minecraft:geometry' in obj:
        return 'geometry'
    if isinstance(obj.get('animation'), list) and '/animmodels/' in path:
        return 'epic_track'
    if '/animmodels/animations/' in path and '/data/' in path:
        return 'epic_meta'
    if '/posers/' in path:
        return 'poser'
    clips = obj.get('animations')
    if isinstance(clips, dict) and any(isinstance(v, dict) and
            v.keys() & {'bones','animation_length','timeline','sound_effects','particle_effects'} for v in clips.values()):
        return 'animation'
    match = re.search(r'(?:^|/)assets/[^/]+/([^/]+)', path)
    if match and match[1] in ('items','particles','shaders','atlases','lang','sounds','sounds.json'):
        return 'sounds' if match[1]=='sounds.json' else match[1]
    return kind


def walk(value, pointer=''):
    if isinstance(value, (dict,list)):
        for k, v in (value.items() if isinstance(value, dict) else enumerate(value)):
            p = pointer+'/'+str(k).replace('~','~0').replace('/','~1')
            yield p, k, v
            yield from walk(v, p)


def parse(path, raw, kind, detail):
    from PIL import Image
    if kind == 'texture':
        if detail and 'colors' in (info := json.loads(detail)):
            return info
        with Image.open(io.BytesIO(raw)) as image:
            rgba = image.convert('RGBA')
            colors = Counter(rgba.getdata())
            return dict(size=image.size, colors=len(colors), transparent=rgba.getchannel('A').histogram()[0],
                        main=['#%02x%02x%02x'%c[:3] for c,n in colors.most_common() if c[3]==255][:5])
    if path.endswith(('.json','.json5','.mcmeta','.bbmodel','.gltf')):
        return json.loads(raw)
    if path.endswith(('.obj','.mtl','.vsh','.fsh','.glsl','.mcfunction','.lang','.txt','.csv','.snbt','.properties','.md','.xml','.yaml','.yml','.toml','.vert','.frag')):
        return raw.decode('utf-8-sig')
    raise ValueError('未实现该扩展名的语义解析，按 ZIP 路径核原文')


def gecko(text):
    if not re.search(r'(?m)^\s*import software\.bernie\.geckolib', text):
        return []
    result = []
    for n, line in enumerate(text.split('\n'),1):
        if re.search(r'import software\.bernie\.geckolib|extends .*Geo|super\(|subtype\(|return |get(?:Model|Texture|Animation)Resource|registerControllers|AnimationController|then(?:Play|Loop)|setAnimation\(', line):
            result.append([n,line.strip()])
    return result


def features(kind, ptr, key, value):
    if key=='uv' or key=='uv_offset':
        yield 'uv',str(key)
    if re.search(r'/bones/[^/]+$',ptr):
        yield 'bone',value.get('name',key) if isinstance(value,dict) else key
    if re.search(r'/animations/[^/]+$',ptr):
        yield 'clip',value.get('name',key) if isinstance(value,dict) else key
    if re.search(r'/bones/[^/]+/(rotation|scale|position)$',ptr):
        yield 'track',key
    if re.search(r'/(rotation|scale|position|timeline|sound_effects|particle_effects)/-?\d+(\.\d+)?$',ptr) and isinstance(key,str):
        yield 'keyframe',key
    if re.search(r'/keyframes/\d+$',ptr) and isinstance(value,dict):
        yield 'keyframe',value.get('time',key)
    if kind=='epic_track' and re.fullmatch(r'/animation/\d+',ptr) and isinstance(value,dict):
        yield 'track',value.get('name',key)
    if kind=='epic_track' and re.fullmatch(r'/animation/\d+/time/\d+',ptr):
        yield 'keyframe',value


def build(r):
    sha, scope = r['sha'],r['scope']
    dest = shard(r)
    if dest.exists():
        with readonly(dest) as db:
            if db.execute('select * from meta').fetchone() == (sha,scope,r['sha256'],3):
                return
    archive = cache/(sha+'.zip')
    with archive.open('rb') as f, readonly(cache/(sha+'.sqlite')) as old:
        if hashlib.file_digest(f,'sha256').hexdigest()!=r['sha256'] or old.execute('select sha,digest from meta').fetchone()!=(sha,r['sha256']):
            raise ValueError(sha)
        files = {p:(k,d) for p,k,d in old.execute('select path,kind,detail from files') if p.startswith(scope)}
    with tempfile.NamedTemporaryFile(dir=out,suffix='.building',delete=False) as f:
        temp = Path(f.name)
    db = sqlite3.connect(temp)
    db.executescript('''
        pragma journal_mode=off;
        create table meta(sha,scope,digest,version);
        create table resource(id integer primary key,path unique,kind,bytes,detail,content,issue);
        create table edge(src,ptr,role,ref,target);
        create table feature(src,ptr,role,name);
    ''')
    db.execute('insert into meta values(?,?,?,3)',(sha,scope,r['sha256']))
    assets = defaultdict(list)
    for p in files:
        if '/assets/' in '/'+p:
            assets[('/'+p).split('/assets/',1)[1]].append(p)
    with zipfile.ZipFile(archive) as z:
        for i, entry in enumerate(z.infolist()):
            path = entry.filename.split('/',1)[-1]
            if entry.is_dir() or not path.startswith(scope):
                continue
            kind, detail = files.pop(path)
            if kind in ('license','build','mixin') and not path.endswith('.mcmeta'):
                continue
            issue, content, edges, parts = '', None, [], []
            summary = Counter(bytes=entry.file_size)
            try:
                if kind == 'code':
                    content = gecko(z.read(entry).decode('utf8',errors='replace'))
                    if not content:
                        continue
                    kind = 'gecko_import'
                    for line, body in content:
                        if re.search('registerControllers|AnimationController|thenPlay|thenLoop|setAnimation',body):
                            summary['controller_lines'] += 1
                        for literal in re.findall(r'"([\w./:-]+)"', body):
                            if 'super(' in body or literal.endswith(('.png','.geo.json','.animation.json')):
                                for asset, targets in assets.items():
                                    if asset.endswith(tuple('/'+literal.split(':')[-1]+s for s in ('','.geo.json','.png','.animation.json'))):
                                        edges.extend((i,str(line),'locator_candidate',literal,t) for t in targets)
                else:
                    content = parse(path,z.read(entry),kind,detail)
            except (ValueError,OSError,UnicodeError,RecursionError,OverflowError) as e:
                issue = type(e).__name__+': '+re.sub(r' at 0x[\da-fA-F]+','',str(e))
            obj = content if isinstance(content,dict) else {}
            kind = identify(path,kind,obj)
            if kind == 'texture':
                summary = {**summary, **obj}
            elif kind == 'obj' and isinstance(content,str):
                summary.update(line.split()[0] for line in content.splitlines() if line.split() and not line.startswith('#'))
            elif kind != 'gecko_import':
                summary['fields'] = len(content) if isinstance(content,(list,dict,str)) else 0
                for ptr,key,value in walk(content):
                    if kind in ('geometry','model','animation','epic_track','bbmodel'):
                        for role,name in features(kind,ptr,key,value):
                            parts.append((i,ptr,role,str(name)))
                            summary['index_'+role] += 1
                    if key in ('bones','cubes','elements','keyframes','animators','multipart','variants','frames','animations') and isinstance(value,(list,dict)):
                        summary[key] += len(value)
                    if key == 'uv':
                        summary['uv'] += 1
                    if not isinstance(value,str) or len(value)>512:
                        continue
                    role = None
                    if ptr=='/parent' and kind=='model':
                        role = 'parent'
                    elif key == 'model':
                        role = 'model'
                    elif ptr.startswith('/textures/') or key=='texture':
                        role = 'texture'
                    elif re.fullmatch(r'#?[a-z0-9_.-]+:[a-z0-9_./-]+',value):
                        role = 'id'
                    if role:
                        ns,name = value.split(':',1) if ':' in value else ('minecraft',value)
                        if kind=='particles' and role=='texture':
                            name = 'particle/'+name
                        ref = ns+('/textures/'+name+'.png' if role=='texture' else '/models/'+name+'.json')
                        targets = assets.get(ref) if role!='id' and not value.startswith('#') else None
                        edges.extend((i,ptr,role,value,t) for t in targets or [''])
            db.execute('insert into resource values(?,?,?,?,?,?,?)',(i,path,kind,entry.file_size,dump(summary),dump(content),issue))
            db.executemany('insert into edge values(?,?,?,?,?)',edges)
            db.executemany('insert into feature values(?,?,?,?)',parts)
    if files:
        raise ValueError(next(iter(files)))
    db.executescript('create index by_src on edge(src); create index by_target on edge(target); create index by_kind on resource(kind); create index by_feature on feature(role,name,src);')
    db.close()
    temp.replace(dest)
    print(r['id'],sha[:10],flush=True)


def report(rows):
    totals = Counter()
    lines = ['# 社区项目资源图谱','', '按项目和提交定位；同提交同范围只计一次。HEAD 指采集时的默认分支快照，目标版本按发布记录定位提交。索引保留测试、生成目录和工作稿；确认资源是否随包发布时查发行包，使用前另核文件许可。','',
             '从研究仓库根目录运行（运行时技能副本不含归档与附加索引）：','', '```text',
             'python -X utf8 research/community-mods-2026-12-13/resource_links.py build',
             'python -X utf8 research/community-mods-2026-12-13/resource_links.py find create --kind state --limit 5',
             'python -X utf8 research/community-mods-2026-12-13/resource_links.py find occultism --feature clip --name attack --limit 5',
             'python -X utf8 research/community-mods-2026-12-13/resource_links.py find occultism --path src/main/resources/assets/occultism/geo/entity/afrit.geo.json --pointer /minecraft:geometry/0/bones', '```','',
             '可加 `--sha` 提交前缀、`--issues`、`--offset`。精确路径返回完整内容、引用与模型父链；`--pointer` 是内容内的 JSON Pointer。二进制仅保留路径、字节数、解析状态或图像统计。颜色计 RGBA，主色仅全不透明。OBJ 读 vt 与 f；Java 模型读 elements/faces，未声明 UV 不补造；几何读全部 minecraft:geometry；动画读 animations、animation 或 bbmodel 的 animators/keyframes，循环值、事件和插值不改写。','',
             '引用以 JSON 指针或代码行定位。父模型、模型及纹理按 assets 命名空间查找，缺省 minecraft；空目标表示本片未定位或仅标识符，# 变量需结合父链。命中多条路径时需另查资源包优先级。GeckoLib 只计显式导入源码；locator_candidate 按定位器字面量和路径给出候选，实际加载须核对资源返回值、控制器和注册调用。','']
    lines.extend(['`--feature` 选 `bone`（几何骨或动画目标）、`clip`、`track`、`keyframe`、`uv`，`--name` 精确匹配原名或时间。返回指针后用 `--path` 和 `--pointer` 取值。指针统计显式字段，实际帧数需按运行时展开规则计算。Epic Fight 的 time 与 transform 按数组下标对照。`epic_meta` 记录蒙版、拖尾等配置，单独列在轨道统计之外。`--issues` 包含未解析的 OGG、NBT 等及非游戏辅助文件；排查损坏资源时按文件类型复核解码错误。','',
                  '静态绑定核例（Occultism `ed24ee03c4`，源码根 `src/main/java/com/klikli_dev/occultism/`）：`handlers/ClientSetupEventHandler.java:137` 将 AFRIT_WILD 注册给 AfritWildRenderer；`client/render/entity/AfritWildRenderer.java:34` 构造 AfritWildModel；`client/model/entity/AfritWildModel.java:34` 传入 afrit，39 行返回 entity，44 行调用 getTextureResource。`common/entity/spirit/AfritWildEntity.java:137,145,148` 注册控制器并选择 attack、walk、idle。与 `animations/entity/afrit.animation.json` 三段吻合；`geo/entity/afrit.geo.json` 和 `textures/entity/afrit.png` 是默认路径候选，仍须按该版本库的路径规则与资源包覆盖复核。',''])
    for r in sorted(rows,key=lambda x:(x['id'],x['sha'])):
        with readonly(shard(r)) as db:
            counts = Counter(dict(db.execute('select kind,count(*) from resource group by kind')))
            issues = db.execute("select count(*) from resource where issue!=''").fetchone()[0]
            refs,matched = db.execute("select count(*),sum(target!='') from edge").fetchone()
            totals.update(paths=sum(counts.values()),issues=issues,refs=refs,matched=matched or 0)
            lines.extend([f"## {r['name']} · `{r['id']}` · {', '.join(r['labels'])}",'',f"`{r['sha']}`，范围 `{r['scope'] or '/'}`。{sum(counts.values())} 路径，{refs} 引用行，其中 {matched or 0} 本片候选；{issues} 解析异常或未支持。",'', '；'.join(f'`{k}` {n}' for k,n in counts.most_common()) or '无资源。',''])
            for role in ('parent','model','texture','locator_candidate'):
                sample = db.execute("select path,ptr,ref,target from edge join resource on id=src where role=? and target!='' limit 1",(role,)).fetchone()
                if sample:
                    path,ptr,ref,target = sample
                    lines.append(f'- {role} 候选：`{path}` 的 `{ptr}` → `{ref}` → `{target}`')
            for k in ('state','model','geometry','animation','epic_track','bbmodel','gecko_import','particles','recipe','tag','data'):
                row = db.execute('select path,detail from resource where kind=? order by bytes desc limit 1',(k,)).fetchone()
                if row:
                    lines.append(f'- {k} 入口：`{row[0]}`，`{row[1]}`')
            lines.append('')
    lines.insert(2,f"{len(rows)} 个分片，{totals['paths']} 条记录，{totals['refs']} 条引用，{totals['matched']} 条有候选，{totals['issues']} 条异常或未支持。\n")
    (docs/'resource-map.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    print(totals)


def find(rows, args):
    skip, left = args.offset,args.limit
    for r in rows:
        if r['id']!=args.project or not r['sha'].startswith(args.sha):
            continue
        with readonly(shard(r)) as db:
            db.row_factory = sqlite3.Row
            if args.feature:
                sql = '''select path,kind,ptr,role,name from feature join resource on id=src
                         where role=? and (?='' or name=?) and (?='' or kind=?) and (?='' or path=?)
                         and (?=0 or issue!='') order by path,ptr'''
                for part in db.execute(sql,(args.feature,args.name,args.name,args.kind,args.kind,args.path,args.path,args.issues)):
                    if skip:
                        skip -= 1
                        continue
                    print(dump(dict(part,sha=r['sha'],labels=r['labels'])))
                    left -= 1
                    if not left:
                        return
                continue
            sql = "select id,path,kind,detail,issue from resource where (?='' or kind=?) and (?='' or path=?) and (?=0 or issue!='') order by path"
            for row in db.execute(sql,(args.kind,args.kind,args.path,args.path,args.issues)):
                if skip:
                    skip -= 1
                    continue
                result = dict(row,sha=r['sha'],labels=r['labels'],detail=json.loads(row['detail']))
                if args.path:
                    value = json.loads(db.execute('select content from resource where id=?',(row['id'],)).fetchone()[0])
                    for token in args.pointer.split('/')[1:]:
                        token = token.replace('~1','/').replace('~0','~')
                        value = value[int(token) if isinstance(value,list) else token]
                    result['content'] = value
                    result['edges'] = []
                    todo = [args.path]
                    seen = set()
                    while todo:
                        path = todo.pop()
                        if path in seen:
                            continue
                        seen.add(path)
                        for edge in db.execute('select path,ptr,role,ref,target from resource join edge on id=src where path=?',(path,)):
                            result['edges'].append(dict(edge))
                            if edge['role']=='parent' and edge['target']:
                                todo.append(edge['target'])
                print(dump(result))
                left -= 1
                if not left:
                    return


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True,dest='command')
    build_parser = sub.add_parser('build')
    build_parser.add_argument('--jobs',type=int,default=4)
    query = sub.add_parser('find')
    query.add_argument('project')
    for name in ('sha','kind','path','pointer','name'):
        query.add_argument('--'+name,default='')
    query.add_argument('--feature',choices=('bone','clip','track','keyframe','uv'))
    query.add_argument('--issues',action='store_true')
    query.add_argument('--limit',type=int,default=10)
    query.add_argument('--offset',type=int,default=0)
    for cmd in (build_parser,query):
        cmd.add_argument('--old',action='store_true',help='仅原清单，不读取默认分支')
    args = parser.parse_args()
    rows = snapshots(args.old)
    if args.command=='build':
        out.mkdir(exist_ok=True)
        with ProcessPoolExecutor(args.jobs) as pool:
            list(pool.map(build,rows))
        report(rows)
    else:
        if args.limit<1 or args.offset<0 or (args.name and not args.feature) or (args.pointer and (not args.path or not args.pointer.startswith('/') or args.feature)):
            parser.error('检查分页参数；--name 需要 --feature，--pointer 需要 --path、以 / 开头且不与 --feature 同用')
        find(rows,args)
