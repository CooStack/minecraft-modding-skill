"""从已锁定的 ZIP 和 SQLite 生成离线阅读库。--sample 使用旧版小项目。"""
import argparse
from base64 import b64encode
from collections import Counter, defaultdict
from contextlib import closing
import hashlib
from html import escape
import io
import json
from pathlib import Path
import re
import sqlite3
import zipfile

from PIL import Image
from fetch import cache, resolve


STYLE = '''body{margin:auto;max-width:1120px;padding:24px;color:#202c34;background:#fafbf9;font:15px/1.65 system-ui;overflow-wrap:anywhere}
a{color:#006e66;text-decoration:none}a:hover{text-decoration:underline}h1{font-size:24px}h2{font-size:18px}small,summary{color:#52646b}
input{width:100%;padding:12px;border:1px solid #93aaa6;font:inherit;box-sizing:border-box}nav,article,section{padding:12px 0;border-bottom:1px solid #cbd8d4}
article:target{border-top:4px solid #c64e21}pre{display:flex;overflow:auto;background:#17232d;color:#ecf2f1;padding:14px;font:14px/1.55 Consolas,monospace;tab-size:4}aside{user-select:none;color:#91adaf;text-align:right;padding-right:20px}
img{image-rendering:pixelated;max-width:100%;background:repeating-conic-gradient(#eee 0 25%,#ccc 0 50%) 0/20px 20px}i{display:inline-block;width:16px;height:16px;margin:0 5px}section a{display:block}b{color:#a03d15}'''
SEARCH = '''const q=document.querySelector('input');if(q){const rows=Array.from(document.querySelectorAll('section'),s=>[s,s.textContent.toLowerCase()]);q.oninput=()=>{const words=q.value.toLowerCase().trim().split(/\\s+/);for(const [s,t] of rows)s.hidden=!words.every(w=>t.includes(w))}}'''
SCRIPT_HASH = b64encode(hashlib.sha256(SEARCH.encode()).digest()).decode()
FILTER = '<input type="search" placeholder="筛选项目、目录、文件或包名" aria-label="筛选">'


def page(dest, title, body):
    policy = f"default-src 'none'; base-uri 'none'; form-action 'none'; img-src data:; style-src 'unsafe-inline'; script-src 'sha256-{SCRIPT_HASH}'"
    text = f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{policy}">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><style>{STYLE}</style>
<body id="top"><h1>{escape(title)}</h1>{body}<script>{SEARCH}</script></body></html>'''
    dest.write_text(text, encoding='utf8', newline='\n')


def guide(folder, kinds):
    words = set(re.split(r'[/._-]', folder.lower())) | set(kinds)
    for keys, text in [
        ('mixin mixins', '从配置里的类名追到目标方法、注入点及取消条件。'),
        ('network networking packet packets', '对照发送端、编解码字段顺序与接收端线程，检查服务端校验。'),
        ('render renderer rendering client', '先找客户端注册入口，再追绘制调用、模型绑定和纹理标识。'),
        ('registry registries init', '从注册名定位对象工厂，按命名空间反查资源和数据。'),
        ('entity entities ai', '对照实体创建、逐刻更新、目标选择与存档字段。'),
        ('animation animations', '核对片段名、骨骼与循环设置；纹理动画按同名 PNG 核对帧序。'),
        ('model models geo', '沿 parent 追父模型，再查纹理变量、面 UV、骨骼层级与枢轴。'),
        ('texture textures', '按命名空间和相对路径反查模型引用；对照尺寸、透明区域与同名动画元数据。'),
        ('state blockstates', '从属性组合或 multipart 条件定位模型变体与旋转。'),
        ('recipe recipes tag tags data', '按资源 ID 对照配方输入输出、标签聚合和数据加载条件。'),
        ('lang', '以翻译键反查界面调用，比较各语言占位符。'),
        ('code', '从包内入口与注册调用开始，沿导入和方法调用核对状态写入与读取。')]:
        if words.intersection(keys.split()):
            return text
    return '先核对项目说明、许可与构建配置，再按路径关联源码和资源。'


def content(raw, path, detail):
    if raw.startswith(b'\x89PNG\r\n\x1a\n'):
        with Image.open(io.BytesIO(raw), formats=['PNG']) as image:
            width, height = image.size
            info = json.loads(detail or '{}')
            colors = info.get('main', [])
            if not colors:
                image.thumbnail((128, 128))
                colors = ['#%02x%02x%02x' % c[:3] for c, _ in Counter(p for p in image.convert('RGBA').getdata() if p[3]).most_common(5)]
        chips = ''.join(f'<i style="background:{c}"></i>{c} ' for c in colors if re.fullmatch('#[0-9a-fA-F]{6}', c))
        return 'PNG', f'<p>{width} × {height} px · 主色 {chips or "全透明"}</p><img loading="lazy" alt="纹理" width="{min(max(width,192),960)}" src="data:image/png;base64,{b64encode(raw).decode()}">'
    encoding = 'utf16' if raw.startswith((b'\xff\xfe', b'\xfe\xff')) else 'utf-8-sig'
    try:
        if encoding != 'utf16' and b'\0' in raw:
            return '二进制', ''
        text = raw.decode(encoding)
    except UnicodeError:
        if not path.lower().endswith(('.java','.kt','.scala','.json','.properties','.txt','.md','.lang','.xml','.gradle','.toml','.mcmeta','.bbmodel')):
            return '二进制', ''
        text = raw.decode('latin1')
        encoding = '按 Latin-1 映射原字节，编码待核对'
    text = text.replace('\r\n','\n').replace('\r','\n')
    numbers = '\n'.join(map(str, range(1, text.count('\n')+2)))
    return '文本', f'<small>{encoding}</small><pre><aside>{numbers}</aside><code>{escape(text, quote=False)}</code></pre>'


def project(row, dest, report):
    sha = row['sha']
    if not re.fullmatch('[a-f0-9]{40}', sha):
        raise ValueError('提交格式错误')
    archive = cache/(sha+'.zip')
    with archive.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    report['sha256'] = digest
    with closing(sqlite3.connect((cache/(sha+'.sqlite')).as_uri()+'?mode=ro', uri=True)) as db:
        if digest != row['sha256'] or db.execute('select sha,digest from meta').fetchall() != [(sha,digest)]:
            raise ValueError('清单、归档和索引摘要不一致')
        files = {p:(k,pkg,issue,d) for p,k,pkg,issue,d in db.execute('select path,kind,pkg,issue,detail from files')}
    dest.mkdir(exist_ok=True)
    groups = defaultdict(list)
    with zipfile.ZipFile(archive) as z:
        for entry in z.infolist():
            if not entry.is_dir():
                path = entry.filename.split('/',1)[-1]
                groups[path.rpartition('/')[0]].append((path,entry))
        paths = [p for group in groups.values() for p,_ in group]
        report.update(archive=len(paths), indexed=len(files), missing=sorted(set(files)-set(paths)), unindexed=sorted(set(paths)-set(files)))
        if report['missing'] or report['unindexed'] or len(paths)!=len(files):
            raise ValueError('归档与索引路径不一致或重复')
        index = ['<nav><a href="../index.html">全部项目</a></nav>', escape(' · '.join(str(row.get(k,'')) for k in ('repo','branch','scope','notes'))), f'<p>{sha} · {len(paths)} 文件<br>SHA-256 {digest}</p>', FILTER]
        counts = Counter()
        pages = 0
        for number, (folder, entries) in enumerate(sorted(groups.items())):
            kinds = Counter(files[p][0] for p,_ in entries)
            packages = sorted({files[p][1] for p,_ in entries if files[p][1]})
            intro = f'<h2>{escape(folder or "/")} · {len(entries)}</h2>{escape(", ".join(packages))}<p>{guide(folder,kinds)}</p>'
            index.append(f'<section id="d{number}">{intro}</section>')
            chunks = [[]]
            size = 0
            for pair in sorted(entries, key=lambda e:e[0]):
                if size and (size+pair[1].file_size>800000 or len(chunks[-1])>=80):
                    chunks.append([])
                    size = 0
                chunks[-1].append(pair)
                size += pair[1].file_size
            for part, chunk in enumerate(chunks):
                filename = f'{pages}.html'
                nav = f'<nav><a href="../index.html">全部项目</a> / <a href="index.html#d{number}">{escape(row["name"])}</a> · {part+1}/{len(chunks)} '
                for step,label in ((-1,'上一页'),(1,'下一页')):
                    if 0<=part+step<len(chunks):
                        nav += f'<a href="{pages+step}.html">{label}</a> '
                articles, links = [], []
                for i,(path,entry) in enumerate(chunk):
                    kind,pkg,issue,detail = files[path]
                    name = escape(path.rsplit('/',1)[-1])
                    raw = z.read(entry)
                    checksum = hashlib.sha256(raw).hexdigest()
                    try:
                        mode,body = content(raw,path,detail)
                    except (ValueError,OSError,Image.DecompressionBombError) as error:
                        report['errors'].append([path,str(error)])
                        mode,body = '二进制','<b>预览失败</b>'
                    if mode=='二进制' or 'Latin-1' in body[:60]:
                        body += f'<a download="f{i}.bin" href="data:application/octet-stream;base64,{b64encode(raw).decode()}">下载原始字节 (.bin)</a>'
                    if issue:
                        report['issues'].append([path,issue])
                    counts[mode] += 1
                    links.append(f'<a href="#f{i}">{name}</a>')
                    index.append(f'<section><a href="{filename}#f{i}">{escape(path)}</a><small>{escape(pkg)} · {escape(kind)} · {mode} · {len(raw)} B</small></section>')
                    articles.append(f'<article id="f{i}"><h2>{name} · <a href="#top">↑</a></h2><small>{escape(kind)} · {len(raw)} B · SHA-256 {checksum}</small><p>{escape(issue or "")} {escape(detail or "")}</p>{body}</article>')
                target = dest/filename
                page(target,folder or '/',nav+'</nav>'+intro+' · '.join(links)+''.join(articles))
                if target.read_bytes().count(b'<article id=')!=len(chunk):
                    raise ValueError('页面文件数不一致 '+filename)
                pages += 1
                report['rendered'] += len(chunk)
        report.update(counts=dict(counts),pages=pages,directories=len(groups))
        page(dest/'index.html',row['name'],''.join(index))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sample',action='store_true')
    args = parser.parse_args()
    root = cache/('sample-reader' if args.sample else 'library')
    if args.sample:
        candidates = [r for r in resolve() if all((cache/(r['sha']+ext)).is_file() for ext in ('.zip','.sqlite'))]
        row = min(candidates,key=lambda r:(cache/(r['sha']+'.zip')).stat().st_size)
        with (cache/(row['sha']+'.zip')).open('rb') as stream:
            rows = [dict(row,branch=row['ref'],sha256=hashlib.file_digest(stream,'sha256').hexdigest())]
    else:
        rows = json.loads((cache/'heads.json').read_text(encoding='utf8'))
        if len(rows)!=45 or len({r['id'] for r in rows})!=45:
            raise ValueError('默认分支清单应有 45 个独立项目')
    root.mkdir(exist_ok=True)
    reports, links = [], []
    for n,row in enumerate(rows):
        report = dict(id=row['id'],sha=row['sha'],rendered=0,errors=[],issues=[])
        reports.append(report)
        label = escape(row['name']+' · '+row['branch'])
        try:
            project(row,root/f'p{n}',report)
            label = f'<a href="p{n}/index.html">{label}</a>'
        except Exception as error:
            report['errors'].append(str(error))
        stats = f"{report['rendered']} / {report.get('archive','?')} 文件 · 索引提示 {len(report['issues'])} · 错误 {len(report['errors'])}"
        print(row['name'],stats,report['errors'][:1],flush=True)
        links.append(f'<section>{label}<small>{stats} · {escape(row["repo"])}</small></section>')
    (root/'audit.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2),encoding='utf8')
    page(root/'index.html','社区模组 · '+('旧版样本' if args.sample else '默认分支全文库'),f'<p>{len(rows)} 项目 · {sum(r["rendered"] for r in reports)} 文件 · <a href="audit.json" download>下载校验报告</a></p>'+FILTER+''.join(links))
    return int(any(r['errors'] for r in reports))


if __name__=='__main__':
    raise SystemExit(main())
