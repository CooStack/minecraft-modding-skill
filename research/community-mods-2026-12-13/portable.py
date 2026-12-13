"""从已校验的本地分片构建便携声明、引用、显式导入和资源索引。"""
from collections import Counter
from contextlib import closing
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import sys
import zlib

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root/'scripts'))
from mc_community import catalog, heads, verified_archive

cache = root/'research/community-cache'
target = root/'references/community'


def inputs():
    current = list(heads(cache))
    old = next(r for r in current if r['id']=='geckolib').copy()
    sha = 'cc08a276569a00597fecb8ed639874a5107aebd1'
    with (cache/(sha+'.zip')).open('rb') as archive:
        old.update(sha=sha, sha256=hashlib.file_digest(archive, 'sha256').hexdigest(),
                   mc='1.21.1', ref='1.21.1', branch='1.21.1', status='GeckoLib 4.9.6 源码快照')
    return current + [old]


def encode(rows):
    return zlib.compress(json.dumps(rows, ensure_ascii=False, separators=(',', ':')).encode(), 6)


def pack(db, source, r, counts):
    sha = r['sha']
    if source.execute('select * from meta').fetchall() != [(sha,r['sha256'])]:
        raise ValueError(sha)
    verified_archive(cache, r)
    files = list(source.execute('select id,path,kind,pkg,side,issue,detail from files order by id'))
    files = [f for f in files if f[1].startswith(r['scope'])]
    ids = {f[0] for f in files}
    counts.update(f[2] for f in files)
    db.execute('insert into snapshots values(?,?,?,?)', (sha,r['sha256'],r['scope'],len(files)))
    for i in range(0,len(files),512):
        block = files[i:i+512]
        db.execute('insert into paths values(?,?,?,?)',(sha,block[0][0],block[-1][0],encode(block)))
    for mode,sql in [('symbol','select name,file,kind,owner,line,last,params from symbols order by name collate nocase,rowid'),
                     ('refs','select name,file,lines from refs order by name collate nocase,rowid'),
                     ('imports',"select body,file,line from evidence where body like 'import %' order by file,line")]:
        batch = []
        def emit():
            counts[mode] += len(batch)
            db.execute('insert into blocks values(?,?,?,?,?,?)',
                       (sha, mode, batch[0][0], batch[-1][0], len(batch), encode(batch)))
            batch.clear()
        for row in source.execute(sql):
            if row[1] not in ids:
                continue
            if mode=='imports':
                match = re.match(r'import\s+(?:static\s+)?([\w.$*]+)',row[0])
                if not match:
                    continue
                row = (match[1], *row[1:])
            batch.append(row)
            if len(batch)>=4096:
                emit()
        if batch:
            emit()


def main():
    extra = inputs()
    unique = {}
    for r in catalog()+extra:
        if 'warning' in r:
            continue
        item = unique.setdefault(r['sha'], r)
        assert (item['scope'],item['sha256']) == (r['scope'],r['sha256'])
    counts = Counter()
    with closing(sqlite3.connect(':memory:')) as db:
        db.executescript('''create table snapshots(sha primary key,digest,scope,files);
            create table paths(sha,lo,hi,body);
            create index ranges on paths(sha,lo);
            create table blocks(sha,mode,lo collate nocase,hi collate nocase,entries,body);
            create index names on blocks(sha,mode,lo);''')
        for i,r in enumerate(unique.values(),1):
            path = cache/(r['sha']+'.sqlite')
            with closing(sqlite3.connect(path.as_uri()+'?mode=ro',uri=True)) as src:
                pack(db,src,r,counts)
            if i % 20 == 0:
                print(i, r['id'], flush=True)
        db.commit()
        print(len(unique), counts, db.execute('select sum(files) from snapshots').fetchone(), flush=True)
        with closing(sqlite3.connect(target/'portable.sqlite')) as out:
            db.backup(out)
            assert out.execute('pragma integrity_check').fetchone()==('ok',)
    (target/'snapshots.json').write_bytes((json.dumps(extra,ensure_ascii=False,indent=2)+'\n').encode())


if __name__=='__main__':
    main()
