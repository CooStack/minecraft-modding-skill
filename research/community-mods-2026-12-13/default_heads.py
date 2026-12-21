"""独立锁定上游默认分支；只读归档，不检出或执行项目。"""
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
import json
import os
import re
import sqlite3
import subprocess
import zipfile

from fetch import cache, download, here
from index_mods import build


def pin(row):
    repo = row['repo']
    try:
        out = subprocess.check_output(['git','ls-remote','--symref',repo,'HEAD'], text=True, timeout=45)
        branch, sha = re.findall(r'ref: refs/heads/(\S+)\s+HEAD\s+([0-9a-f]{40})\s+HEAD',out)[0]
    except (subprocess.SubprocessError, IndexError):
        audit = (here.parent/'community-audit/mainline.md').read_text(encoding='utf8')
        if row['id']=='geckolib':
            branch, sha = re.findall(r'ref: refs/heads/(\S+)\s+HEAD\s+([0-9a-f]{40})\s+HEAD',audit)[0]
        else:
            branch, sha = next(line.split('|')[5:7] for line in audit.splitlines() if f']({repo})|' in line)
        row['notes'] = '实时查询失败，回退至 2026-12-13 默认分支审计。'
    if not re.fullmatch('[0-9a-f]{40}',sha):
        raise ValueError(sha)
    row.update(branch=branch,sha=sha)
    return row


def verify(row):
    sha = row['sha']
    path = cache/(sha+'.sqlite')
    if not path.exists():
        build(sha)
    with sqlite3.connect(path.as_uri()+'?mode=ro',uri=True) as db, zipfile.ZipFile(cache/(sha+'.zip')) as z:
        if db.execute('pragma integrity_check').fetchall()!=[('ok',)] or db.execute('select * from meta').fetchall()!=[(sha,row['sha256'])]:
            raise ValueError('分片或摘要不一致')
        if z.comment not in (b'',sha.encode()):
            raise ValueError('错误提交')
        root = z.namelist()[0].split('/',1)[0]
        if root not in (sha,row['repo'].rsplit('/',1)[1]+'-'+sha):
            raise ValueError(root)
        files = dict(db.execute('select id,path from files'))
        pointers = 0
        for i, entry in enumerate(z.infolist()):
            if entry.is_dir():
                continue
            name = files.pop(i)
            if entry.filename!=root+'/'+name or '..' in name.split('/') or '\\' in name or name.startswith('/'):
                raise ValueError(entry.filename)
            data = z.read(entry)
            pointers += data.startswith(b'version https://git-lfs.github.com/spec/v1\n')
        if files or not db.execute('select 1 from files where instr(path,?)=1 limit 1',(row['scope'],)).fetchone():
            raise ValueError('路径范围缺失')
        if not db.execute("select 1 from files where kind='code' and instr(path,?)=1 limit 1",(row['scope'],)).fetchone():
            row['notes'] += '默认分支没有 Java、Kotlin 或 Scala 源码；请查数据包或目标发行版本对应的源码。'
        if pointers:
            row['notes'] += f'LFS 指针 {pointers} 个，未收录对应对象。'
    bare = cache/(sha+'.git')
    if bare.exists():
        tree = subprocess.check_output(['git','--git-dir='+str(bare),'ls-tree','-rz',sha])
        modules = [s.split(b'\t',1)[1].decode() for s in tree.split(b'\0') if s.startswith(b'160000 ')]
        if modules:
            row['notes'] += '未收录子模块：'+', '.join(modules)+'。'
    else:
        row['notes'] += '缺少 Git 树，未独立核查子模块。'
    return row


if __name__=='__main__':
    os.environ.update(GIT_CONFIG_COUNT='0',GIT_TERMINAL_PROMPT='0')
    manifest = json.loads((here.parents[1]/'references/community/manifest.json').read_text(encoding='utf8'))
    projects = {r['id']:{k:r[k] for k in ('id','name','repo','scope')} for r in manifest if r['id']==r['project']}
    projects['geckolib'] = dict(id='geckolib',name='GeckoLib',repo='https://github.com/bernie-g/geckolib',scope='')
    prior = {r['sha']:r['sha256'] for r in manifest}
    ready = {}
    with ThreadPoolExecutor(9) as pool, ProcessPoolExecutor(5) as workers:
        pins = [pool.submit(pin,dict(r,notes='')) for r in projects.values()]
        downloads = {}
        for job in as_completed(pins):
            row = job.result()
            downloads[pool.submit(download,row)] = row
        checks = {}
        for job in as_completed(downloads):
            row = downloads[job]
            try:
                row['sha256'] = job.result()
                if prior.get(row['sha'],row['sha256'])!=row['sha256']:
                    raise ValueError('历史归档摘要不一致')
                checks[workers.submit(verify,row)] = row['id']
            except Exception as e:
                print('FAIL',row['id'],e,flush=True)
        for job in as_completed(checks):
            try:
                ready[checks[job]] = job.result()
                print('OK',checks[job],job.result()['notes'],flush=True)
            except Exception as e:
                print('FAIL',checks[job],repr(e),flush=True)
    if len(ready)!=len(projects):
        raise SystemExit(1)
    (cache/'heads.json').write_text(json.dumps([ready[k] for k in projects],ensure_ascii=False,indent=2),encoding='utf8')
