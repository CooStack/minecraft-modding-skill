"""校验各提交的完整性，生成可随技能安装的查询目录。"""
import hashlib
import json
import sqlite3
import zipfile
from collections import Counter
from fetch import cache, here

out = here.parents[1]/'references'/'community'
out.mkdir(exist_ok=True)
routes = {k:(aliases.split('|'),terms) for k,aliases,*terms in map(str.split,(here/'routes.txt').read_text(encoding='utf8').splitlines())}
rows = json.loads((cache/'sources.json').read_text(encoding='utf8'))
catalog = [json.loads(s) for s in (here/'catalog.jsonl').read_text(encoding='utf8').splitlines()]
assert set(routes)=={r['id'] for r in catalog}
assert {(r['project'],r['mc']) for r in rows}=={(p['id'],v) for p in catalog for v in p['coverage'] if v in ('1.21.1','26.4')}
totals=Counter()
seen=set()
report=['# 社区模组源码覆盖','', '按清单的目标版本分组，标签和分支均固定到提交。核对发行包时须另查发布构建记录。“待核”表示索引中未定位到精确游戏版本的构建声明。冲突项不返回实现。计数按分片列示，共用提交不重复存储。', '',
        '| 目标 | 项目 | 引用 | 证据 | 源码 | 声明 | 纹理 | 模型 | 动画 | 源码告警 | 入口示例 |',
        '|---|---|---|---|---:|---:|---:|---:|---:|---:|---|']
for r in rows:
    sha=r['sha']
    db=sqlite3.connect((cache/(sha+'.sqlite')).as_uri()+'?mode=ro',uri=True)
    if sha not in seen:
        assert db.execute('pragma quick_check').fetchall()==[('ok',)]
        with (cache/(sha+'.zip')).open('rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
        with zipfile.ZipFile(cache/(sha+'.zip')) as z:
            assert z.testzip() is None
            assert sum(not e.is_dir() for e in z.infolist())==db.execute('select count(*) from files').fetchone()[0]
    assert db.execute('select * from meta').fetchone()==(sha,r['sha256'])
    r['scope']='YUNGs-Better-Dungeons/' if r['id']=='yungs-better-dungeons' else ''
    prefix=r['scope']+'%'
    counts=dict(db.execute('select kind,count(*) from files where path like ? group by kind',(prefix,)))
    counts.update(db.execute('select s.kind,count(*) from symbols s join files f on s.file=f.id where path like ? group by s.kind',(prefix,)))
    counts['decl']=sum(counts.get(k,0) for k in ('class','method','field'))
    for key,kind in [('parse','code'),('assets','texture')]:
        counts[key]=db.execute("select count(*) from files where path like ? and kind=? and issue!=''",(prefix,kind)).fetchone()[0]
    r['counts']=counts
    if sha not in seen:
        totals.update(counts)
        seen.add(sha)
    r['aliases'],terms=routes[r['project']]
    paths=[p for p, in db.execute("select path from files where path like ? and kind=? order by length(path),path",(prefix,'code' if counts.get('code') else 'data'))]
    r['anchors']=[]
    for term in terms:
        hits=[p for p in paths if term.lower() in p.split('/')[-1].lower() or not counts.get('code') and term in p]
        if hits:
            r['anchors'].append(hits[0])
    if not r['anchors']:
        print('需检查入口',r['id'],paths[:2])
    import re
    pat=r'(?<![\d.])'+re.escape(r['mc'])+r'(?![\d.]|-(?:rc|pre|snapshot))'
    evidence=db.execute("""select path,line,body from evidence e join files f on f.id=e.file
        where f.kind='build' and instr(body,?)>0 order by length(path),line""",(r['mc'],))
    r['baseline']=next(([p,n,t[:180]] for p,n,t in evidence if re.search(pat,t) and re.search(r'(?i)minecraft|\bmc[_ .-]?version|^match\(|^versions?\s*[=(]|^mc\s*=',t) and not t.startswith(('#','//'))),None)
    r['status']='声明线索' if r['baseline'] else '待核'
    if r['id']=='moogs-voyager-structures':
        r['status']='共用数据包'
    if r['mc']=='26.4' and r['id'] in ('integrated-dynamics','toil-and-trouble'):
        r['status']='冲突'
        r['warning']='分支声明 26.3，未证实 26.4 构建' if r['id']=='integrated-dynamics' else '构建矩阵仅找到至 26.3；26.4 发行记录为 RC 标记'
    link=r['repo']+('/-/tree/' if 'gitlab.com' in r['repo'] else '/tree/')+sha
    report.append('| '+' | '.join([r['mc'],r['id'],f"[{r['ref']}]({link})",r['status'],*[str(counts.get(k,0)) for k in ('code','decl','texture','model','animation','parse')],', '.join(p.split('/')[-1] for p in r['anchors'][:3])])+' |')
    db.close()
print(len(seen),totals,Counter((r['mc'],r['status']) for r in rows))
print('待核:',[(r['id'],r['mc']) for r in rows if r['status']=='待核'])
(out/'coverage.md').write_text('\n'.join(report)+'\n',encoding='utf8')
(out/'manifest.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
