"""将已核对的上游引用锁定到提交，只读取归档，不运行上游代码。"""
import concurrent.futures
import hashlib
import json
from pathlib import Path
import re
import subprocess
import zipfile

here = Path(__file__).resolve().parent
cache = here.parent / 'community-cache'


def resolve():
    plans = {k: v for k, *v in map(str.split, (here/'pins.txt').read_text().splitlines())}
    for line in (here/'catalog.jsonl').read_text(encoding='utf8').splitlines():
        project = json.loads(line)
        for item in project['variants']:
            key = item['id']
            refs = {}
            for row in (cache/'refs'/f'{key}.txt').read_text(encoding='utf8').splitlines():
                sha, name = row.split('\t', 1)
                if re.fullmatch('[0-9a-f]{40}', sha):
                    refs[name] = sha
            for version, names in zip(('1.21.1', '26.4'), plans[key]):
                builds = [{'build':r['mod_version'], 'url':r['url'], 'channel':r['channel'],
                           'loaders':r['coverage'][version]} for r in item['releases'] if version in r['coverage']]
                assert builds, (key, version)
                for name in names.split(','):
                    ref = next((p+name for p in ['refs/tags/', 'refs/heads/'] if p+name in refs), None)
                    if not ref:
                        raise ValueError((key, version, name))
                    sha = refs.get(ref+'^{}', refs[ref])
                    yield dict(id=key, project=project['id'], mc=version, name=project['name'],
                               repo=item['source']['git_url'], ref=ref[5:], sha=sha, releases=builds,
                               license=item['license'], tags=project['tags'], feature=project['feature'],
                               study=project['study_question'], addon=project.get('addon_route'))


def download(row):
    sha, repo = row['sha'], row['repo']
    path = cache / (sha+'.zip')
    if not path.exists():
        part = path.with_suffix('.gitpart')
        bare = cache/(sha+'.git')
        if not bare.exists():
            subprocess.run(['git','init','--quiet','--bare',str(bare)],check=True)
        git = ['git','--git-dir='+str(bare)]
        subprocess.run([*git,'fetch','--quiet','--depth=1','--no-tags',repo+'.git',sha],check=True,timeout=420)
        subprocess.run([*git,'archive','--format=zip','--prefix='+sha+'/','-o',str(part),sha],check=True)
        with zipfile.ZipFile(part) as z:
            if sha not in z.namelist()[0] and z.comment != sha.encode():
                raise ValueError('归档与提交不一致')
        part.rename(path)
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


if __name__ == '__main__':
    rows = list(resolve())
    unique = {r['sha']:r for r in rows}
    print(len(rows), len(unique), flush=True)
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        jobs = {pool.submit(download, r):sha for sha,r in sorted(unique.items(),key=lambda x:x[1]['id']!='cobblemon')}
        for job in concurrent.futures.as_completed(jobs):
            sha = jobs[job]
            try:
                digest = job.result()
            except Exception as e:
                print('FAIL', unique[sha]['id'], str(e), flush=True)
                continue
            for row in rows:
                if row['sha'] == sha:
                    row['sha256'] = digest
            print('OK', unique[sha]['id'], sha[:10], flush=True)
    (cache/'sources.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding='utf8')
    if not all('sha256' in r for r in rows):
        raise SystemExit(1)
