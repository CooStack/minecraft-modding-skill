"""将主线源码包与精确版本、手册和源码原件关联，按原始字节比对同路径文件。"""
from collections import Counter, defaultdict
from html import escape
import json
from pathlib import Path
import re
import zipfile
from hashlib import sha256

from resource_links import cache, docs, readonly

out = cache/'systems'


def source_files(row):
    with zipfile.ZipFile(cache/(row['sha']+'.zip')) as z:
        return {item.filename.partition('/')[2]:sha256(z.read(item)).digest()
                for item in z.infolist() if item.filename.partition('/')[2].startswith(row['scope'])
                and item.filename.endswith(('.kt','.java','.scala','.groovy'))}


def role(path):
    return next((label for pattern,label in [
        ('gametest|/tests?/', '测试与验证'), ('datagen|data/provider','数据生成'),
        ('mixin|accessor','注入与访问'), ('/api/','接口契约'),
        ('network|packet|payload','网络与同步'), ('renderer|render/|shader|model/|particle|animation','渲染与动画'),
        ('client|screen|/gui/','客户端交互'), ('integration|compat','兼容适配'),
        ('register|registry|registration','注册与装配'), ('recipe|crafting','配方与加工'),
        ('worldgen|structure|biome|levelgen','世界与结构'), ('blockentity|tileentity|/tile/','方块实体与状态'),
        ('entity|/mob/','实体行为'), ('/item/|/block/','方块与物品'), ('config|command','配置与指令'),
        ('storage|persist|serializ|codec','存储与编解码')]
        if re.search(pattern,path.lower())), '其他实现')


def page(title, body):
    return f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title>
<style>body{{font:16px/1.7 system-ui,'Microsoft YaHei';color:#192e3b;max-width:1160px;padding:20px;margin:auto;overflow-wrap:anywhere}}h1{{font-size:25px}}h2{{font-size:19px}}small{{color:#556976}}details{{border-top:1px solid #bbcdd4;padding:10px 0}}summary{{cursor:pointer}}a{{color:#00675a}}input{{font:inherit;width:100%;box-sizing:border-box;padding:9px;border:1px solid #8dada9;margin:10px 0}}code{{color:#795123}}li{{margin:7px 0}}p{{margin:8px 0}}nav{{position:sticky;top:0;background:white;padding:5px 0}}details:target{{background:#f3faf7}}</style>
<a href="index.html">主线目录</a> · <a href="../library/index.html">源码全文</a> · <a href="../../../references/community/handbook/read.html">中文手册</a>
<h1>{escape(title)}</h1><nav><input type="search" placeholder="搜索包、文件、方法或用途" aria-label="检索本页"></nav>{body}
<script>const input=document.querySelector('input'),sections=[...document.querySelectorAll('details')].map(d=>[d,d.textContent.toLowerCase()]);input.oninput=()=>{{const q=input.value.toLowerCase().trim();for(const [d,t] of sections){{d.hidden=!t.includes(q);d.open=!!q&&!d.hidden}}}};</script></html>'''


def build(row, history):
    key,sha=row['id'],row['sha']
    now=source_files(row)
    versions=[(r,source_files(r)) for r in history if r['id']==key and r['project']==key and r['status']!='冲突']
    handbook=docs/'handbook'/(key+'.md')
    cited=set(re.findall(r'`([^`\n]+?\.(?:java|kt|scala|groovy))(?::[^`]+)?`',handbook.read_text(encoding='utf8'))) if handbook.exists() else set()
    packages=defaultdict(list)
    declarations=defaultdict(list)
    imports=defaultdict(set)
    with readonly(cache/(sha+'.sqlite')) as db:
        if db.execute('select * from meta').fetchone()!=(sha,row['sha256']):
            raise ValueError(key)
        for i,path,pkg,issue in db.execute('select id,path,pkg,issue from files order by path'):
            if path in now:
                packages[pkg or path.rpartition('/')[0] or '(根目录)'].append((i,path,issue))
        for i,kind,owner,name,line in db.execute("select file,kind,owner,name,line from symbols where kind in ('class','method') order by file,line"):
            declarations[i].append((kind,owner,name,line))
        for i,body in db.execute("select file,body from evidence where body like 'import %'"):
            imports[i].add(body.removeprefix('import ').removeprefix('static ').strip('; ').rsplit('.',1)[0])
    if sum(map(len,packages.values()))!=len(now):
        raise ValueError('索引和归档文件集合不一致 '+key)
    title=row['name']+' · '+row['branch']
    base=row['repo']+('/-/blob/' if 'gitlab.com' in row['repo'] else '/blob/')+sha+'/'
    stats=Counter(files=len(now),packages=len(packages),cited=len(now.keys()&cited))
    body=[f'<p>默认分支提交 <code>{sha}</code> · {len(packages)} 个包或目录 · {len(now)} 份源码</p>',
          '<p>用途按路径推断，包间联系列出本项目内的显式导入。「正文提及」标记手册命中的路径；要确认主线的调用方向和执行顺序，请沿链接查看方法及其调用点。</p>']
    if not now:
        body.append('<p>默认分支无目标语言源码，检查数据包和发布目录。'+escape(str(row['notes']))+'</p>')
    for r,old in versions:
        common=now.keys()&old.keys()
        diff=sum(now[p]!=old[p] for p in common)
        body.append(f'<p>{r["mc"]} · {escape(r["ref"])} · {r["sha"][:12]}：相同 {len(common)-diff}，同路径内容不同 {diff}，仅主线 {len(now)-len(common)}，仅该快照 {len(old)-len(common)}。</p>')
    for pkg,files in sorted(packages.items()):
        deps=set().union(*(imports[i] for i,_,_ in files)) & packages.keys() - {pkg}
        labels=Counter(role(p) for _,p,_ in files)
        body.append(f'<details><summary><strong>{escape(pkg)}</strong> · {len(files)} · {"、".join(labels)}</summary>')
        if deps:
            body.append('<small>显式导入：'+escape('、'.join(sorted(deps)))+'</small>')
        body.append('<ul>')
        for i,path,issue in files:
            if path.endswith('.groovy'):
                issue='Groovy 原文，未提取声明'
            stats['alerts']+=bool(issue)
            stats['declarations']+=len(declarations[i])
            labels=[]
            for r,old in versions:
                if path not in old:
                    state='无同路径'
                else:
                    state='相同' if now[path]==old[path] else '有差异'
                labels.append(r['mc']+'@'+r['sha'][:8]+' '+state)
            href=escape(base+path)
            body.append(f'<li><a href="{href}">{escape(path)}</a> · {role(path)} · '+('正文提及' if path in cited else '仅作定位')+' '+escape(issue)+'<br><small>'+'；'.join(labels)+'</small>')
            if declarations[i]:
                body.append('<p>'+' · '.join(f'<a href="{href}#L{line}">{escape(owner if kind=="class" else name)}:{line}</a>' for kind,owner,name,line in declarations[i])+'</p>')
            body.append('</li>')
        body.append('</ul></details>')
    (out/(key+'.html')).write_text(page(title,''.join(body)),encoding='utf8')
    return dict(stats)


def main():
    out.mkdir(exist_ok=True)
    rows=json.loads((cache/'heads.json').read_text(encoding='utf8'))
    history=json.loads((docs/'manifest.json').read_text(encoding='utf8'))
    results={}
    links=[]
    totals=Counter()
    for r in rows:
        key=r['id']
        stats=build(r,history)
        results[key]=dict(sha=r['sha'],**stats)
        totals.update(stats)
        links.append(f'<details><summary>{escape(r["name"])} · {stats["packages"]} 包 · {stats["files"]} 文件</summary><a href="{key}.html">阅读主线实现与版本差异</a> · 分支 {escape(r["branch"])} · {r["sha"][:12]} · 中文手册路径命中 {stats["cited"]} · 解析提示 {stats.get("alerts",0)}</details>')
    if len(results)!=45:
        raise ValueError('项目数量不符')
    intro=f'<p>{len(results)} 个项目 · {totals["packages"]} 个包或目录 · {totals["files"]} 份 Java、Kotlin、Scala、Groovy 源码。按提交比对同路径文件的原始字节。路径变化时，按类型名和调用点追查功能是否迁移。源码链接定位至上游固定提交，完整本地副本见源码全文。</p>'
    (out/'index.html').write_text(page('社区模组 · 主线实现与版本差异',intro+''.join(links)),encoding='utf8')
    (out/'coverage.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf8')
    print(totals)


if __name__=='__main__':
    main()
