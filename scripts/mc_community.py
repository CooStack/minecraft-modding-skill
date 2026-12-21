"""按玩法或精确符号查询社区快照，不运行上游构建。"""
import argparse
from contextlib import closing
from functools import cache
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
from urllib.parse import quote
import zipfile
import zlib


community = Path(__file__).resolve().parents[1]/'references/community'


def catalog():
    return json.loads((community/'manifest.json').read_text(encoding='utf8'))


def heads(cache):
    projects = {r['id']:r for r in catalog() if r['id']==r['project']}
    projects['geckolib'] = dict(repo='https://github.com/bernie-g/geckolib',scope='',aliases=['壁虎库','壁虎动画库'],
        tags=['骨骼动画','动画控制器','关键帧','动画库','GeoModel','GeoEntity','AnimationController'],
        feature='实体、方块实体与物品骨骼动画',study='跟踪动画控制器、模型、渲染层与关键帧回调')
    rows = json.loads((cache/'heads.json').read_text(encoding='utf8'))
    if not isinstance(rows,list) or not rows:
        raise ValueError('heads.json 顶层应为非空 JSON 数组，每项对应一个项目的默认分支')
    seen = set()
    for r in rows:
        base = projects[r['id']]
        if (r['id'] in seen or r['repo']!=base['repo'] or r['scope']!=base['scope'] or not r['branch']
                or not re.fullmatch('[0-9a-f]{40}',r['sha']) or not re.fullmatch('[0-9a-f]{64}',r['sha256'])):
            raise ValueError(f"heads.json 中 {r['id']} 的 id 须唯一，repo、scope 须与项目一致，branch 须非空；sha 和 sha256 分别为 40、64 位小写十六进制数")
        seen.add(r['id'])
        yield dict(**{k:base[k] for k in ('aliases','tags','feature','study')}, **r,
                   project=r['id'],mc='head',ref=r['branch'],anchors=[],status='默认分支快照，非精确版本')


@cache
def behaviors():
    result = {}
    for line in (community/'behaviors.tsv').read_text(encoding='utf8').splitlines():
        mod,member,terms,reason = line.split('\t')
        result.setdefault(mod, []).append((member,terms.split(),reason))
    return result


@cache
def behavior_matches(mod, phrase):
    matches = []
    for member,terms,reason in behaviors().get(mod,()):
        options = [(phrase.index(word),-len(word),word) for word in terms if word in phrase]
        if options:
            position,_,word = min(options)
            matches.append((position,word,member,reason))
    return sorted(matches,key=lambda item:(item[0],-len(item[1])))


def rank(row, phrase):
    words = [row['id'], *row['name'].split(' / '), *row['aliases'], *row['tags']]
    text = phrase.casefold()
    score = max((len(w) + 30 * (w.casefold() == text) for w in words if w.casefold() in text),
                default=int(text in (row['feature']+row['study']).casefold()))
    return max([score]+[len(word) for _,word,_,_ in behavior_matches(row['id'],phrase)])


def route_hits(r,info,phrase):
    base = {**info,'feature':r['feature'],'study':r['study'],'paths':r['anchors'][:3]}
    matches = behavior_matches(r['id'],phrase)
    if not matches:
        yield base
        return
    with closing(sqlite3.connect((community/'portable.sqlite').as_uri()+'?mode=ro',uri=True)) as db:
        if not db.execute('select 1 from snapshots where sha=?',(r['sha'],)).fetchone():
            yield base
            return
        for _,term,member,reason in matches:
            hit = dict(base,matched=term,check=reason)
            for candidate in member.split('|'):
                is_file = '/' in candidate
                args = argparse.Namespace(term=candidate,mode='file' if is_file else 'symbol',kind=None if is_file else 'code')
                item = next(portable(db,r,args,1),None)
                if not item:
                    continue
                hit.update(url=permalink(r,item),paths=[item['path']],issue=item['issue'])
                if not is_file:
                    hit.update(member=candidate,line=item['line'],last=item['last'])
                break
            if 'url' not in hit:
                hit['check']='当前快照未核实该入口。'+('可另查 -v 1.21.1 的独立快照。' if r['mc']=='head' else '')
            yield hit


def query(db, r, a, limit):
    q = a.term
    scope = r['scope']+'%'
    if a.mode == 'symbol':
        owner, _, name = q.partition('#')
        sql = '''select path,side,issue,pkg,s.kind,owner,name,line,last,params from symbols s
                 join files f on f.id=s.file where path like ? and '''
        if '#' in q:
            sql += 's.owner=? collate nocase and s.name=? collate nocase'
            values = [scope, owner, name]
        else:
            sql += 's.name=? collate nocase'
            values = [scope, q]
    elif a.mode == 'refs':
        sql = '''select path,side,issue,name,substr(r.lines,1,180) positions,length(r.lines)>180 more
                 from refs r join files f on f.id=r.file where path like ? and name=? collate nocase'''
        values = [scope,q]
    elif a.mode == 'evidence':
        sql = '''select path,side,issue,line,body from evidence e join files f on f.id=e.file
                 where path like ? and instr(lower(body),lower(?))>0'''
        values = [scope,q]
    else:
        sql = '''select path,kind,side,issue,detail from files where path like ? and instr(lower(path),lower(?))>0'''
        values = [scope,q]
    if a.kind:
        sql += ' and f.kind=?' if a.mode in ('symbol','refs','evidence') else ' and kind=?'
        values.append(a.kind)
    if a.mode == 'file':
        sql += ' order by length(path),path'
    for item in db.execute(sql+' limit ?', [*values,limit]):
        data = dict(item)
        if data.get('detail'):
            data['detail'] = json.loads(data['detail'])
        yield data


def verified_archive(cache, r):
    archive = cache/(r['sha']+'.zip')
    with archive.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=r['sha256']:
            raise ValueError(f"归档校验失败：{archive} 的 SHA-256 与提交 {r['sha']} 的清单记录不符")
    return archive


def source(db, r, a):
    file = db.execute('select kind,issue from files where path=? and path like ?',
                      (a.term,r['scope']+'%')).fetchone()
    if not file:
        return
    with zipfile.ZipFile(verified_archive(a.cache,r)) as z:
        path = z.namelist()[0].split('/')[0]+'/'+a.term
        if z.getinfo(path).file_size>16*1024*1024:
            raise ValueError(f'{a.term} 解压后超过 source 的单文件上限 16 MiB')
        text = z.read(path).decode('utf-8-sig').splitlines()
    yield from excerpt(text,a,file['issue'])


def excerpt(text,a,issue):
    for i,s in enumerate(text[a.line-1:],a.line):
        yield dict(path=a.term,line=i,body=s[:480],clipped=len(s)>480,issue=issue)


def verified_text(raw, digest):
    if len(raw)>16*1024*1024:
        raise ValueError('上游文本超过 --fetch 的单文件上限 16 MiB')
    if hashlib.sha256(raw).digest()!=digest:
        lf = raw.replace(b'\r\n',b'\n')
        for variant in (lf,lf.replace(b'\n',b'\r\n')):
            if hashlib.sha256(variant).digest()==digest:
                raw = variant
                break
        else:
            raise ValueError('上游源码与收录的 SHA-256 摘要不一致；核对 --sha 对应的版本和文件路径')
    return raw.decode('utf-8-sig').splitlines()


def fetch_source(db,r,a):
    from urllib.request import Request, urlopen
    sha = r['sha']
    if db.execute('select digest,scope from snapshots where sha=?',(sha,)).fetchone() != (r['sha256'],r['scope']):
        raise ValueError(f'便携索引中提交 {sha} 的归档摘要或路径范围与清单不匹配')
    for body, in db.execute('select body from paths where sha=?',(sha,)):
        for fid,path,_,_,_,issue,_ in json.loads(zlib.decompress(body)):
            if path!=a.term:
                continue
            with closing(sqlite3.connect((community/'source-digests.sqlite').as_uri()+'?mode=ro',uri=True)) as hashes:
                found = hashes.execute('select digest from sources where sha=? and file=?',(sha,fid)).fetchone()
            if not found:
                raise ValueError(f'{path} 未收录文本摘要；--fetch 仅支持有 SHA-256 记录的文本文件')
            repo = r['repo'].rstrip('/')
            if repo.startswith('https://github.com/'):
                base = 'https://api.github.com/repos/'+repo.removeprefix('https://github.com/')
                request = Request(base+'/contents/'+quote(path)+'?ref='+sha,
                                  headers={'Accept':'application/vnd.github.raw+json','User-Agent':'minecraft-modding-guide'})
            elif repo.startswith('https://gitlab.com/'):
                project = quote(repo.removeprefix('https://gitlab.com/'),safe='')
                base = 'https://gitlab.com/api/v4/projects/'+project+'/repository/files/'
                request = Request(base+quote(path,safe='')+'/raw?ref='+sha,headers={'User-Agent':'minecraft-modding-guide'})
            else:
                raise ValueError('--fetch 仅支持 https://github.com/ 或 https://gitlab.com/ 下的上游仓库')
            with urlopen(request,timeout=20) as response:
                raw = response.read(16*1024*1024+1)
            yield from excerpt(verified_text(raw,found[0]),a,issue)
            return
    raise ValueError('快照没有该路径，请用 file 查完整相对路径')


def permalink(r, item):
    repo = r['repo'].rstrip('/')
    prefix = '/-/blob/' if repo.startswith('https://gitlab.com/') else '/blob/'
    link = repo+prefix+r['sha']+'/'+quote(item['path'])
    line = item.get('line') or item.get('positions','').split(',')[0]
    return link + ('#L'+str(line) if line else '')


def portable(db, r, a, limit, *, include_id=False):
    sha = r['sha']
    if db.execute('select digest,scope from snapshots where sha=?',(sha,)).fetchone() != (r['sha256'],r['scope']):
        raise ValueError(f'便携索引中提交 {sha} 的归档摘要或路径范围与清单不匹配')
    if a.mode=='file':
        matches = []
        for body, in db.execute('select body from paths where sha=? order by lo',(sha,)):
            for _,path,kind,_,side,issue,detail in json.loads(zlib.decompress(body)):
                if (not a.kind or kind==a.kind) and a.term.lower() in path.lower():
                    matches.append(dict(path=path,kind=kind,side=side,issue=issue,detail=json.loads(detail) if detail else detail))
        yield from sorted(matches,key=lambda x:(len(x['path']),x['path']))[:limit]
        return
    owner, sep, key = a.term.partition('#') if a.mode=='symbol' else ('','',a.term)
    if not sep:
        key = a.term
    sql = 'select body from blocks where sha=? and mode=?'
    params = [sha,'symbol' if a.mode=='members' else a.mode]
    if a.mode not in ('imports','members'):
        sql += ' and lo<=? and hi>=?'
        params.extend([key,key])
    files = {}
    for body, in db.execute(sql+' order by rowid',params):
        for name,fid,*values in json.loads(zlib.decompress(body)):
            if a.mode=='imports':
                if key.lower() not in name.lower():
                    continue
                extra = dict(imported=name,line=values[0])
            elif a.mode!='members' and key.lower()!=name.lower():
                continue
            elif a.mode=='refs':
                extra = dict(name=name,positions=values[0][:180],more=int(len(values[0])>180))
            else:
                kind,declaring,line,last,signature = values
                if sep and declaring.lower()!=owner.lower():
                    continue
                if a.mode=='members' and (declaring.lower()!=key.lower() or kind=='class'):
                    continue
                extra = dict(kind=kind,name=name,owner=declaring,line=line,last=last,params=signature)
            if fid not in files:
                blob, = db.execute('select body from paths where sha=? and lo<=? and hi>=?',(sha,fid,fid)).fetchone()
                files.update((f[0],f[1:]) for f in json.loads(zlib.decompress(blob)))
            path,file_kind,pkg,side,issue,_ = files[fid]
            if a.kind and file_kind!=a.kind:
                continue
            if a.mode in ('symbol','members'):
                extra['pkg']=pkg
            if include_id:
                extra['file_id']=fid
            yield dict(path=path,side=side,issue=issue,**extra)
            limit-=1
            if not limit:
                return


def method_summary(sites, facts):
    result = {}
    for line,kind,names,callback in sorted([*facts,*((n,'call',[name],cb) for n,name,cb in sites)],key=lambda event:event[0]):
        context = result.setdefault('lambda' if callback else 'body',{})
        group = context.setdefault(kind,dict(count=0,sample=[]))
        group['count']+=1
        if len(group['sample'])<5:
            group['sample'].append([line,*names])
    return result


def call_sites(db, r, a, limit):
    forward = a.mode!='callers'
    lookup = argparse.Namespace(mode='symbol' if forward else 'refs',term=a.term,kind='code')
    with closing(sqlite3.connect((community/'calls.sqlite').as_uri()+'?mode=ro',uri=True)) as calls:
        if calls.execute('select digest from meta where sha=?',(r['sha'],)).fetchone() != (r['sha256'],):
            raise ValueError(f"calls.sqlite 中提交 {r['sha']} 的归档摘要与快照不匹配")
        previous = None
        for hit in portable(db,r,lookup,2**31,include_id=True):
            if forward and hit['kind']!='method':
                continue
            fid = hit['file_id']
            block = fid//256
            if block!=previous:
                row = calls.execute('select body from sites where sha=? and block=?',(r['sha'],block)).fetchone()
                methods = {}
                if row:
                    for file,owner,name,start,end,sites,facts in json.loads(zlib.decompress(row[0])):
                        methods.setdefault(file,{})[owner,name,start,end] = (sites,facts)
                previous = block
            entries = methods.get(fid,{})
            if forward:
                key = hit['owner'],hit['name'],hit['line'],hit['last']
                entries = {key:entries.get(key,([],[]))}
            for (owner,name,start,end),(sites,facts) in entries.items():
                location = dict(path=hit['path'],side=hit['side'],issue=hit['issue'],caller=owner+'#'+name,
                                start=start,last=end,params=hit.get('params',''))
                if a.mode=='explain':
                    yield dict(**location,line=start,summary=method_summary(sites,facts))
                    limit-=1
                    if not limit:
                        return
                    continue
                if a.mode=='flow':
                    events = [*facts, *((line,'call',[callee],callback) for line,callee,callback in sites)]
                    for line,kind,names,callback in sorted(events,key=lambda event:event[0]):
                        yield dict(**location,line=line,event=kind,names=names,context='lambda' if callback else 'body')
                        limit-=1
                        if not limit:
                            return
                    continue
                for line,callee,callback in sites:
                    if not forward and callee.lower()!=a.term.lower():
                        continue
                    if a.callee and callee.lower()!=a.callee.lower():
                        continue
                    yield dict(**location,line=line,callee=callee,context='lambda' if callback else 'body')
                    limit-=1
                    if not limit:
                        return


def art(r,a):
    term = a.term.casefold()
    matches = []
    with closing(sqlite3.connect((community/'art.sqlite').as_uri()+'?mode=ro',uri=True)) as db:
        if db.execute('select digest,scope from meta where sha=?',(r['sha'],)).fetchone()!=(r['sha256'],r['scope']):
            raise ValueError(f"art.sqlite 中提交 {r['sha']} 的归档摘要或路径范围与快照不匹配")
        for body, in db.execute('select content from art where sha=? order by block',(r['sha'],)):
            for path,kind,info,links,issue in json.loads(zlib.decompress(body)):
                if a.kind and kind!=a.kind or term not in path.casefold():
                    continue
                stem = re.sub(r'(?:\.geo|\.animation|\.png)?\.(?:json|png|mcmeta|bbmodel|obj)$','',path.rsplit('/',1)[-1]).casefold()
                priority = {'geometry':0,'texture':1,'animation':2,'model':3,'state':4}.get(kind,5)
                matches.append(((stem!=term,priority,len(path),path),path,kind,info,links,issue))
    for _,path,kind,info,links,issue in sorted(matches):
        base = dict(path=path,kind=kind,issue=issue)
        sequences = info.pop('clips',[])
        geometries = info.pop('geometry',[])
        if a.list_art:
            if a.list_art=='bones':
                for identifier,width,height,bones in geometries:
                    for bone,parent,cubes in bones:
                        yield dict(**base,geometry=identifier,atlas=[width,height],bone=bone,parent=parent,cubes=cubes)
            elif a.list_art=='clips':
                for name,length,loop,tracks,events in sequences:
                    yield dict(**base,clip=name,duration=length,loop=loop,tracks=len(tracks),events=events)
                for name,length,loop in info.get('sequences',[]):
                    yield dict(**base,clip=name,duration=length,loop=loop)
            else:
                for name,times,transforms in info.get('joints',[]):
                    yield dict(**base,joint=name,timestamps=times,transforms=transforms)
            continue
        if a.clip or a.bone:
            for name,length,loop,tracks,events in sequences:
                if a.clip and a.clip!=name:
                    continue
                for bone,channel,count,first,last in tracks:
                    if not a.bone or a.bone==bone:
                        yield dict(**base,clip=name,duration=length,loop=loop,bone=bone,channel=channel,
                                   timestamps=count,first=first,last=last,events=events)
                if not tracks and not a.bone:
                    yield dict(**base,clip=name,duration=length,loop=loop,events=events)
            if not a.clip:
                for identifier,width,height,bones in geometries:
                    for bone,parent,cubes in bones:
                        if bone==a.bone:
                            yield dict(**base,geometry=identifier,atlas=[width,height],bone=bone,parent=parent,cubes=cubes)
            continue
        if a.edges:
            for role,ref,linked,pointer in links:
                yield dict(**base,role=role,resource=ref,target=linked,pointer=pointer)
            continue
        if sequences:
            info['clip_count']=len(sequences)
            info['clips']=[s[0] for s in sequences[:8]]
        if geometries:
            info['geometry']=[dict(identifier=g[0],atlas=g[1:3],bones=len(g[3]),sample=[b[0] for b in g[3][:8]]) for g in geometries[:4]]
        for key in ('joints','sequences'):
            if key in info:
                info[key+'_count']=len(info[key])
                info[key]=info[key][:8]
        yield dict(**base,detail=info,references=len(links))


def connections(rows, r, host):
    for target,kind,path,line,name,match,options in rows.get(r['mc']+'/'+r['sha'],[]):
        if host and target!=host:
            continue
        hit = dict(path=path,line=line,host=target,access=kind,qualified=name,match=match)
        candidates = []
        for sha,destination,location in options:
            upstream = next(x for x in bundled_rows() if x['mc']==r['mc'] and x['id']==target and x['sha']==sha and 'warning' not in x)
            link = permalink(upstream,dict(path=destination,line=location))
            candidates.append(dict(host_sha=sha[:12],host_path=destination,host_line=location,host_url=link))
        if len(candidates)==1:
            hit.update(candidates[0])
        elif candidates:
            hit['candidates']=candidates
        yield hit


@cache
def bundled_rows():
    return catalog()+json.loads((community/'snapshots.json').read_text(encoding='utf8'))


def run(a):
    if a.mode=='links':
        links = json.loads((community/'links.json').read_bytes())
        rows = bundled_rows()
    elif a.version=='head' and not a.portable and not getattr(a,'fetch',False) and (a.cache/'heads.json').is_file():
        rows = heads(a.cache)
    else:
        rows = bundled_rows()
    selected = [r for r in rows if r['mc']==a.version and r['id']==(a.mod or r['project'])
                and (not a.sha or r['sha'].startswith(a.sha))]
    if a.mode=='route':
        selected = sorted((r for r in selected if rank(r,a.term)), key=lambda r:-rank(r,a.term))
    if a.mode=='source' and len(selected)>1:
        raise ValueError('请用 --sha 选择唯一提交：'+', '.join(r['sha'][:10] for r in selected))
    left=a.offset+a.limit+1
    for r in selected:
        info=dict(mod=r['id'],mc=r['mc'],sha=r['sha'][:12],ref=r['ref'],status=r['status'])
        if a.version=='head':
            info.update(repo=r['repo'],notes=r.get('notes',''))
        if a.mode=='card':
            yield {**info, **r}
        elif 'warning' in r:
            if a.mod or a.mode=='route':
                yield {**info,'warning':r['warning']}
        elif a.mode=='route':
            yield from route_hits(r,info,a.term)
        elif a.mode=='links':
            for hit in connections(links,r,a.term):
                yield {**info,**hit,'url':permalink(r,hit)}
        elif a.mode=='art':
            for hit in art(r,a):
                yield {**info,**hit,'url':permalink(r,hit)}
        elif a.mode=='source' and a.fetch:
            with closing(sqlite3.connect((community/'portable.sqlite').as_uri()+'?mode=ro',uri=True)) as db:
                for hit in fetch_source(db,r,a):
                    yield {**info,**hit,'url':permalink(r,hit)}
        else:
            path=None if a.portable else a.cache/(r['sha']+'.sqlite')
            if a.mode in ('imports','members','calls','callers','flow','explain') or path is None or not path.is_file():
                if a.mode in ('source','evidence'):
                    raise ValueError(f"{a.mode} 需要提交 {r['sha']} 的本地缓存；用 --cache 指定目录并去掉 --portable。也可用 source --fetch 联网读单个文本，或用 symbol、refs、imports、file 离线查询")
                with closing(sqlite3.connect((community/'portable.sqlite').as_uri()+'?mode=ro',uri=True)) as db:
                    reader = call_sites if a.mode in ('calls','callers','flow','explain') else portable
                    for hit in reader(db,r,a,left):
                        yield {**info,**hit,'url':permalink(r,hit)}
                continue
            with closing(sqlite3.connect(path.resolve().as_uri()+'?mode=ro',uri=True)) as db:
                db.row_factory=sqlite3.Row
                if [tuple(m) for m in db.execute('select * from meta limit 2')]!=[(r['sha'],r['sha256'])]:
                    raise ValueError(f"数据库与提交不匹配：核对 {path} 的 meta 记录与提交 {r['sha']} 及归档 SHA-256")
                items = source(db,r,a) if a.mode=='source' else query(db,r,a,left)
                for hit in items:
                    yield {**info,**hit,'url':permalink(r,hit)}


def research_cache():
    if os.getenv('MC_COMMUNITY_CACHE'):
        return Path(os.environ['MC_COMMUNITY_CACHE'])
    local = Path(__file__).resolve().parents[1]/'research/community-cache'
    pointer = Path.home()/'.config/minecraft-modding-guide/community-cache.txt'
    if not pointer.exists():
        pointer = Path.home()/'.config/minecraft-modding-skill/community-cache.txt'
    if not local.is_dir() and pointer.is_file():
        target = Path(pointer.read_text(encoding='utf8').strip()).expanduser()
        if target.is_absolute() and target.is_dir():
            return target
    return local


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['route','card','symbol','members','refs','calls','callers','flow','explain','imports','links','file','art','evidence','source'],
                    help='route 查玩法，card 查项目，symbol 查声明，calls / callers 查调用，art 查资源，source 读原文')
    ap.add_argument('--clip',help='按动画片段原名查轨道')
    ap.add_argument('--list-art',choices=['bones','clips','joints'],help='列出几何骨骼、动作片段或 Epic Fight 关节')
    ap.add_argument('--bone',help='按骨骼原名查模型层级和动画目标')
    ap.add_argument('--edges',action='store_true',help='逐条列出模型、父模型与贴图的静态引用')
    ap.add_argument('--callee',help='在 calls 的结果中精确筛选被调用的方法名')
    ap.add_argument('--portable',action='store_true',help='仅用随技能分发的索引，忽略本地缓存')
    ap.add_argument('--fetch',action='store_true',help='仅 source 可用。联网读取上游单个文本并核对 SHA-256')
    ap.add_argument('term',nargs='?',default='',help='关键词、类名或 类名#方法名；callers 只填方法名，source 填仓库内完整相对路径')
    ap.add_argument('-v','--version',choices=['1.21.1','26.4','head'],required=True,help='目标游戏版本；head 查默认分支的固定快照')
    ap.add_argument('-m','--mod',help='精确项目或移植版 ID；card、source、art 必填')
    ap.add_argument('--sha',help='提交前缀')
    ap.add_argument('--kind',help='file、symbol、refs、imports、evidence 按文件种类筛选，如 code、model、texture；art 按资源种类筛选。Geo 模型用 file --kind model 或 art --kind geometry')
    ap.add_argument('--line',type=int,default=1,help='source 的起始行号，从 1 开始，默认 1')
    ap.add_argument('--offset',type=int,default=0,help='跳过的结果条数，从 0 开始')
    ap.add_argument('--limit',type=int,default=5,help='每页返回 1–100 条，默认 5 条；source 每行一条')
    ap.add_argument('--json',action='store_true',help='逐行输出 JSON，另有结果时用 next 值续查 --offset')
    ap.add_argument('--cache',type=Path,help='优先于 MC_COMMUNITY_CACHE、技能内研究缓存和用户缓存指针')
    a=ap.parse_args()
    art_options = sum(map(bool,(a.clip or a.bone,a.edges,a.list_art)))
    if art_options and a.mode!='art' or art_options>1:
        ap.error('以下三组选项仅适用于 art，每次选一组：--edges、--list-art、--clip 和/或 --bone')
    if a.mode=='art' and (not a.mod or not (a.term or a.clip or a.bone)):
        ap.error('art 需要 -m 项目 ID，并至少提供一项：路径片段、--clip 动作名、--bone 骨骼名')
    if a.fetch and (a.mode!='source' or a.portable):
        ap.error('--fetch 仅适用于 source；联网读取时去掉 --portable')
    if a.callee and a.mode!='calls' or a.mode=='callers' and '#' in a.term:
        ap.error('--callee 仅适用于 calls；callers 反查时只填方法名，去掉类名和 #')
    if a.mode in ('calls','callers','flow','explain','members') and a.kind not in (None,'code'):
        ap.error(f'{a.mode} 仅查代码；使用 --kind code 或省略 --kind')
    if a.kind and a.mode in ('route','card','links','source'):
        print(f'{a.mode} 已忽略 --kind {a.kind}；按文件种类筛选请用 file', file=sys.stderr)
    if a.mode=='file' and a.kind=='geometry':
        print('Geo 文件用 file --kind model；查骨骼等资源信息用 art --kind geometry -m <项目 ID>',file=sys.stderr)
    if a.mode not in ('card','file','art','links') and not a.term or a.mode in ('source','card') and not a.mod:
        ap.error('card 需要 -m 项目 ID' if a.mode == 'card' else
                 'source 需要 -m 项目 ID 和仓库内完整相对路径' if a.mode == 'source' else
                 f'{a.mode} 需要检索词 term')
    if a.line<1 or a.offset<0 or not 1<=a.limit<=100:
        ap.error(f'--line 行号从 1 开始，当前为 {a.line}' if a.line < 1 else
                 f'--offset 至少为 0，当前为 {a.offset}' if a.offset < 0 else
                 f'--limit 每页可返回 1–100 条，当前为 {a.limit}')
    found=False
    try:
        if a.cache is None and not a.portable:
            a.cache = research_cache()
        for i,hit in enumerate(run(a)):
            if i<a.offset:
                continue
            if i>=a.offset+a.limit:
                print(json.dumps({'next':i}) if a.json else f'还有结果：--offset {i}')
                break
            found=True
            if a.json:
                print(json.dumps(hit,ensure_ascii=False))
                continue
            if a.mode=='card':
                hit={k:hit[k] for k in ('mod','mc','sha','ref','status','repo','notes','baseline','warning','releases','license','addon','counts') if hit.get(k)}
            print(' | '.join(f'{k}={v}' for k,v in hit.items() if v not in ('',None) and (v is not False or k=='loop')))
    except (ValueError,TypeError,OSError,sqlite3.Error,zipfile.BadZipFile,KeyError) as exc:
        ap.error(f'{a.mode} 查询失败（-v {a.version}）：{exc}')
    if not found:
        print('{"hits":0}' if a.json else '当前页无匹配；核对 -v、-m 和 --sha，或从 --offset 0 重新查询。')


if __name__=='__main__':
    main()
