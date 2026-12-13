"""按玩法或精确符号查询社区快照，不运行上游构建。"""
import argparse
from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import zipfile


def catalog():
    root = Path(__file__).resolve().parents[1]
    return json.loads((root/'references/community/manifest.json').read_text(encoding='utf8'))


def heads(cache):
    projects = {r['id']:r for r in catalog() if r['id']==r['project']}
    projects['geckolib'] = dict(repo='https://github.com/bernie-g/geckolib',scope='',aliases=['壁虎库','壁虎动画库'],
        tags=['骨骼动画','动画控制器','关键帧','动画库','GeoModel','GeoEntity','AnimationController'],
        feature='实体、方块实体与物品骨骼动画',study='跟踪动画控制器、模型、渲染层与关键帧回调')
    rows = json.loads((cache/'heads.json').read_text(encoding='utf8'))
    if not isinstance(rows,list) or not rows:
        raise ValueError('默认分支清单为空或格式错误')
    seen = set()
    for r in rows:
        base = projects[r['id']]
        if (r['id'] in seen or r['repo']!=base['repo'] or r['scope']!=base['scope'] or not r['branch']
                or not re.fullmatch('[0-9a-f]{40}',r['sha']) or not re.fullmatch('[0-9a-f]{64}',r['sha256'])):
            raise ValueError('默认分支清单与项目不匹配：'+r['id'])
        seen.add(r['id'])
        yield dict(**{k:base[k] for k in ('aliases','tags','feature','study')}, **r,
                   project=r['id'],mc='head',ref=r['branch'],anchors=[],status='默认分支快照，非精确版本')


def rank(row, phrase):
    words = [row['id'], *row['name'].split(' / '), *row['aliases'], *row['tags']]
    text = phrase.casefold()
    return max((len(w) + 30 * (w.casefold() == text) for w in words if w.casefold() in text),
               default=int(text in (row['feature']+row['study']).casefold()))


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
            raise ValueError('归档校验失败：'+r['sha'])
    return archive


def source(db, r, a):
    file = db.execute('select kind,issue from files where path=? and path like ?',
                      (a.term,r['scope']+'%')).fetchone()
    if not file:
        return
    with zipfile.ZipFile(verified_archive(a.cache,r)) as z:
        path = z.namelist()[0].split('/')[0]+'/'+a.term
        if z.getinfo(path).file_size>16*1024*1024:
            raise ValueError('源文件过大')
        text = z.read(path).decode('utf-8-sig').splitlines()
    for i,s in enumerate(text[a.line-1:],a.line):
        yield dict(path=a.term,line=i,body=s[:480],clipped=len(s)>480,issue=file['issue'])


def run(a):
    rows = heads(a.cache) if a.version=='head' else catalog()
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
            yield {**info,'feature':r['feature'],'study':r['study'],'paths':r['anchors'][:3]}
        else:
            path=a.cache/(r['sha']+'.sqlite')
            with closing(sqlite3.connect(path.resolve().as_uri()+'?mode=ro',uri=True)) as db:
                db.row_factory=sqlite3.Row
                if [tuple(m) for m in db.execute('select * from meta limit 2')]!=[(r['sha'],r['sha256'])]:
                    raise ValueError('数据库与提交不匹配：'+str(path))
                items = source(db,r,a) if a.mode=='source' else query(db,r,a,left)
                for hit in items:
                    yield {**info,**hit}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['route','card','symbol','refs','file','evidence','source'])
    ap.add_argument('term',nargs='?',default='')
    ap.add_argument('-v','--version',choices=['1.21.1','26.4','head'],required=True)
    ap.add_argument('-m','--mod',help='精确项目或移植版 ID')
    ap.add_argument('--sha',help='提交前缀')
    ap.add_argument('--kind',help='code/recipe/tag/texture/model/animation/state/data/build/mixin/license')
    ap.add_argument('--line',type=int,default=1)
    ap.add_argument('--offset',type=int,default=0)
    ap.add_argument('--limit',type=int,default=5)
    ap.add_argument('--json',action='store_true')
    local = Path(__file__).resolve().parents[1]/'research/community-cache'
    default = local if local.exists() else Path('D:/CodeSources/minecraft-modding-skill/research/community-cache')
    ap.add_argument('--cache',type=Path,default=os.getenv('MC_COMMUNITY_CACHE',str(default)))
    a=ap.parse_args()
    if a.mode not in ('card','file') and not a.term or a.mode in ('source','card') and not a.mod:
        ap.error('请指定关键词；card/source 必须指定 -m')
    if a.line<1 or a.offset<0 or not 1<=a.limit<=100:
        ap.error('分页参数越界')
    found=False
    try:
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
            print(' | '.join(f'{k}={v}' for k,v in hit.items() if v not in ('',None,False)))
    except (ValueError,TypeError,OSError,sqlite3.Error,zipfile.BadZipFile,KeyError) as exc:
        ap.error(f'无法核验来源：{exc}；检查 --cache 和提交')
    if not found:
        print('{"hits":0}' if a.json else '无匹配；请核对版本、项目、提交及分页，不能据此推断功能不存在。')


if __name__=='__main__':
    main()
