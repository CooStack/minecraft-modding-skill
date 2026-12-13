"""生成共享查询用的源码与文本资源摘要。仅记录文件键和 SHA-256。"""
from contextlib import closing
import hashlib
import json
import sqlite3
from zipfile import ZipFile

from portable import cache, target, catalog, verified_archive


def main():
    rows = {r['sha']:r for r in catalog()+json.loads((target/'snapshots.json').read_bytes()) if 'warning' not in r}
    with closing(sqlite3.connect(':memory:')) as out:
        out.execute('create table sources(sha,file,digest,primary key(sha,file)) without rowid')
        for sha,r in rows.items():
            with closing(sqlite3.connect((cache/(sha+'.sqlite')).as_uri()+'?mode=ro',uri=True)) as db, ZipFile(verified_archive(cache,r)) as archive:
                assert db.execute('select * from meta').fetchone()==(sha,r['sha256'])
                prefix = archive.namelist()[0].split('/')[0]+'/'
                for fid,path,kind in db.execute('select id,path,kind from files order by id'):
                    if not path.startswith(r['scope']):
                        continue
                    if kind not in ('code','build','license') and not path.endswith(('.json','.json5','.mcmeta','.bbmodel','.toml','.lang','.glsl','.vsh','.fsh')):
                        continue
                    if archive.getinfo(prefix+path).file_size>16*1024*1024:
                        continue
                    data = archive.read(prefix+path)
                    if b'\0' not in data:
                        out.execute('insert into sources values(?,?,?)',(sha,fid,hashlib.sha256(data).digest()))
        out.commit()
        print(out.execute('select count(*),count(distinct sha) from sources').fetchone())
        with closing(sqlite3.connect(target/'source-digests.sqlite')) as dest:
            out.backup(dest)
            assert dest.execute('pragma integrity_check').fetchone()==('ok',)


if __name__=='__main__':
    main()
