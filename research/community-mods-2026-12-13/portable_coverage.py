"""逐提交复查随包内容并生成可点击的查询索引。"""
from collections import Counter, defaultdict
from contextlib import closing
import json
import sqlite3
import zlib

from portable import target
from mc_community import behaviors, bundled_rows, route_hits


def main():
    rows = bundled_rows()
    unique = {r['sha'] for r in rows if 'warning' not in r}
    metrics = defaultdict(Counter)
    for name,table in [('portable','snapshots'),('calls','meta'),('art','meta'),('source-digests','sources')]:
        with closing(sqlite3.connect((target/(name+'.sqlite')).as_uri()+'?mode=ro',uri=True)) as db:
            assert {row[0] for row in db.execute('select distinct sha from '+table)}==unique
            if name=='calls':
                for sha,stats in db.execute('select sha,stats from meta'):
                    metrics[sha].update(json.loads(stats))
            elif name=='art':
                for sha,body in db.execute('select sha,content from art'):
                    for _,kind,info,_,_ in json.loads(zlib.decompress(body)):
                        metrics[sha][kind]+=1
                        metrics[sha]['clips']+=len(info.get('clips',[]))
            elif name=='portable':
                for sha,body in db.execute('select sha,body from paths'):
                    for _,path,kind,*_ in json.loads(zlib.decompress(body)):
                        if kind in ('code','data','recipe','tag'):
                            metrics[sha][kind]+=1
    lines = ['# 社区库逐提交核验','',
        '从一行进入选定提交。方法、调用和美术记录按该提交的实际目录统计，同一提交可能同时对应目标版本与默认分支。`head` 只代表采集时的主线状态。', '',
        '代码列是 Java、Kotlin 和 Scala 文件数。方法列包含构造器与注解元素。调用列按具名调用的语法位置计。数据列合计配方、标签和一般数据文件。模型列合计普通模型和几何。动作列只计字典格式的片段。代码驱动的动画、材质帧和 Epic Fight 的关节数组另查。', '',
        '用 `python -X utf8 scripts/mc_community.py card -v 1.21.1 -m enderscape --sha 759383d` 核查对应分支。用 `explain` 查方法摘要，`art` 查资源，`links` 查跨模组引用。详见[查询指南](index.md)。','']
    for version in ('1.21.1','26.4','head'):
        lines.extend(['## '+version,'','|项目|提交|代码|方法|调用|数据|纹理|模型|动作|已定位的入口|',
                      '|---|---|---:|---:|---:|---:|---:|---:|---:|---|'])
        for r in sorted((r for r in rows if r['mc']==version),key=lambda r:r['id']):
            sha,mod = r['sha'],r['id']
            tree = '/-/tree/' if r['repo'].startswith('https://gitlab.com/') else '/tree/'
            ref = f"[{sha[:10]}]({r['repo']}{tree}{sha})"
            if 'warning' in r:
                lines.append(f'|{mod}|{ref}|—|—|—|—|—|—|—|版本声明冲突，已隔离|')
                continue
            c = metrics[sha]
            numbers = [c['code'],c['declarations'],c['calls'],sum(c[k] for k in ('data','recipe','tag')),
                       c['texture'],c['geometry']+c['model'],c['clips']]
            entries = []
            for _,words,_ in behaviors().get(mod,[]):
                for hit in route_hits(r,{},words[0]):
                    if 'url' in hit:
                        entries.append(f"[{hit['matched']}]({hit['url']})")
            notes = '、'.join(dict.fromkeys(entries)) or '当前快照没有核实到对应的玩法入口'
            if mod=='mutant-monsters' and version=='head':
                notes = '主线仅有发布资料，实现见 1.21.1'
            if mod=='enderscape' and r['ref']=='heads/legacy/neoforge-1.21.1':
                notes = '此分支未定位磁力电台，情境音乐查 `MinecraftMixin#getSituationalMusic`'
            if r['id']!=r['project']:
                notes = '独立移植版，请单独查声明与配方'
            lines.append('|'+mod+'|'+ref+'|'+'|'.join(map(str,numbers))+'|'+notes+'|')
        lines.append('')
    (target/'portable-coverage.md').write_bytes('\n'.join(lines).encode())
    print(len(unique),'snapshots',len(rows),'version records')


if __name__=='__main__':
    main()
