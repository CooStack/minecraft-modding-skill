"""从分篇手册生成单文件阅读版，逐项核对源码位置和未引用的包。"""
from collections import Counter, defaultdict
from html import escape
import json
from pathlib import Path
import re
import sqlite3
import zipfile

root = Path(__file__).resolve().parents[2]
community = root / 'references/community'
books = community / 'handbook'
cache = root / 'research/community-cache'
ref_pattern = re.compile(r'`([^`\n]+?\.(?:java|kt|scala|json|mcmeta|toml|gradle|kts|properties|png|nbt|bbmodel|obj|glsl|fsh|vsh|xml|accesswidener))(?::(?:L)?(\d+)(?:[-–]L?(\d+))?)?`')


def read_text(path):
    text = path.read_text(encoding='utf8')
    if text.startswith('\ufeff') or '\ufffd' in text:
        raise ValueError(path)
    return text


def inventory(rows):
    names = defaultdict(list)
    packages = Counter()
    for row in rows:
        if row['status']=='冲突':
            continue
        sha = row['sha']
        db = sqlite3.connect((cache / (sha+'.sqlite')).as_uri()+'?mode=ro',uri=True)
        for path,kind,pkg in db.execute('select path,kind,pkg from files where path like ?', (row['scope']+'%',)):
            names[path].append(row)
            if kind=='code':
                packages[sha,pkg or '(默认包)']+=1
        db.close()
    return names, packages


def audit(text,rows):
    names, packages = inventory(rows)
    cited=set()
    refs={}
    errors=[]
    archives={}
    try:
        for m in ref_pattern.finditer(text):
            path,first,last = m.groups()
            if '/' not in path:
                continue
            if path not in names:
                if not first and (path.startswith(('config/','references/','assets/modid/','skins/','textures/')) or '*' in path or '<' in path):
                    continue
                errors.append(m[0])
                continue
            possible=[]
            for r in names[path]:
                sha=r['sha']
                if first:
                    if sha not in archives:
                        z=zipfile.ZipFile(cache/(sha+'.zip'))
                        archives[sha]=(z,z.namelist()[0].split('/')[0]+'/')
                    z,prefix=archives[sha]
                    if not 1<=int(first)<=int(last or first)<=len(z.read(prefix+path).splitlines()):
                        continue
                possible.append(r)
            if not possible:
                errors.append(m[0])
                continue
            refs[m[0]]=possible
            if len(possible)==1:
                cited.add((possible[0]['sha'],path))
    finally:
        for z,_ in archives.values():
            z.close()
    hits=Counter()
    for sha in {s for s,_ in cited}:
        db=sqlite3.connect((cache/(sha+'.sqlite')).as_uri()+'?mode=ro',uri=True)
        for s,path in cited:
            if s==sha:
                for pkg, in db.execute("select pkg from files where path=? and kind='code'",(path,)):
                    hits[sha,pkg or '(默认包)']+=1
        db.close()
    return packages,hits,refs,errors


def inline(text,refs):
    parts=[]
    pos=0
    for m in re.finditer(r'`([^`\n]+)`|\*\*([^*\n]+)\*\*|\[([^\]]+)\]\((https://[^\s)]+)\)',text):
        parts.append(escape(text[pos:m.start()]))
        if m[0] in refs:
            path,first,_=ref_pattern.fullmatch(m[0]).groups()
            links=[]
            for r in refs[m[0]]:
                url=r['repo']+('/-/blob/' if 'gitlab.com' in r['repo'] else '/blob/')+r['sha']+'/'+path
                label=r['mc']+' · '+r['sha'][:7]
                links.append('<a target="_blank" rel="noopener noreferrer" href="'+escape(url+('#L'+first if first else ''))+'">'+label+'</a>')
            parts.append('<small>'+escape(m[1])+' '+' · '.join(links)+'</small>')
        elif m[1]:
            parts.append('<code>'+escape(m[1])+'</code>')
        elif m[2]:
            parts.append('<strong>'+escape(m[2])+'</strong>')
        else:
            parts.append('<a href="'+escape(m[4])+'">'+escape(m[3])+'</a>')
        pos=m.end()
    return ''.join(parts)+escape(text[pos:])


def render(text,refs):
    output=[]
    for line in text.splitlines():
        if not line.strip() or line.startswith('# '):
            continue
        if line.startswith('### '):
            output.append('<h3>'+inline(line[4:],refs)+'</h3>')
        else:
            output.append('<p>'+inline(re.sub('^[-*] ','• ',line),refs)+'</p>')
    return ''.join(output)


def main():
    manifest=json.loads(read_text(community/'manifest.json'))
    groups=defaultdict(list)
    for r in manifest:
        groups[r['project']].append(r)
    assert len(groups)==44
    output=[]
    index=['# 社区模组子系统手册','','[离线全文阅读与搜索](read.html) · [设计案例](../ideas.md) · [版本覆盖](../coverage.md)','',
           '正文来自固定快照的静态研究。章节数量包含范围说明、扩展构想等内容，不代表经实测的独立功能数。每篇末尾的研究边界与版本信息优先于类比。','']
    gaps=[]
    total=Counter()
    for key,rows in [*groups.items(),('deep-systems',[])]:
        path=books/(key+'.md')
        if not path.exists():
            gaps.append(key)
            continue
        text=read_text(path)
        label=rows[0]['name'] if rows else '跨系统专题：卸载、同步和失败处理'
        anchors=rows or [r for r in manifest if r['id'] in ('ae2','create','mekanism','cobblemon') and r['mc']=='1.21.1']
        packages,hits,refs,errors=audit(text,anchors)
        if errors:
            gaps.append((key,errors))
        parts=re.split(r'(?m)^## +([^\n]+)\n',text)
        if len(parts)<3:
            gaps.append((key,'无二级标题'))
        chapters=[(t.strip(),render(body,refs)) for t,body in zip(parts[1::2],parts[2::2])]
        output.append('<article id="'+key+'"><h1>'+escape(label)+'</h1><header>'+render(parts[0],refs)+'</header>')
        for i,(title,body) in enumerate(chapters):
            output.append(f'<section id="{key}-{i}"><h2>'+escape(title)+'</h2>'+body+'</section>')
        if rows:
            output.append('<details><summary>核查范围 · 源码包与正文引用</summary><p>按提交分别统计。右列是正文中能唯一定位到该提交的文件数 / 包内源码文件数。零不代表未读；多版本同路径未计入。只检查路径和行号，不证明行为或兼容性。</p>')
            for r in rows:
                output.append('<h3>'+escape(r['mc']+' · '+r['ref']+' · '+r['sha'][:12]+' · '+r['status'])+'</h3>')
                if r.get('warning'):
                    output.append('<p>'+escape(r['warning'])+'</p>')
                for (sha,pkg),count in sorted(packages.items()):
                    if sha==r['sha']:
                        output.append(f'<div class="pkg"><span>{escape(pkg)}</span><b>{hits[sha,pkg]} / {count}</b></div>')
            output.append('</details>')
        output.append('</article>')
        index.append(f'- [{label}]({key}.md) · {len(chapters)} 节 · '+'；'.join(t.replace('`','') for t,_ in chapters[:3]))
        total.update(books=1,chapters=len(chapters),refs=len(refs),chinese=len(re.findall('[一-鿿]',text)))
    print(total,'需要核查',gaps)
    if gaps:
        raise SystemExit(1)
    page=read_text(Path(__file__).with_name('reader.html')).replace('<!--BOOKS-->', '\n'.join(output))
    (books/'read.html').write_text(page,encoding='utf8')
    (books/'index.md').write_text('\n'.join(index)+'\n',encoding='utf8')


if __name__=='__main__':
    main()
