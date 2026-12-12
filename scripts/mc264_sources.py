"""从官方发行包构建供本地检索的 26.4 反编译源码，不启动游戏。"""

import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
from urllib.request import urlopen
from zipfile import ZipFile, ZIP_DEFLATED


def fetch(path, url, digest, size=None):
    if path.exists():
        data = path.read_bytes()
    else:
        with urlopen(url, timeout=180) as response:
            data = response.read()
    if hashlib.sha1(data).hexdigest() != digest or (size and len(data) != size):
        raise ValueError(f'校验失败：{path}')
    if not path.exists():
        with path.open('xb') as dest:
            dest.write(data)
    return path


def main():
    root = Path.home() / '.cache/mc-kb/26.4'
    root.mkdir(parents=True, exist_ok=True)
    digest = '3a6156214e8e872d28b5b9e8a0ec6d668db7508c'
    manifest = fetch(root / '26.4.json', f'https://piston-meta.mojang.com/v1/packages/{digest}/26.4.json', digest)
    version = json.loads(manifest.read_bytes())
    if version['id'] != '26.4' or version['type'] != 'release':
        raise ValueError('不是 26.4 正式版')
    for side in ('client', 'server'):
        entry = version['downloads'][side]
        fetch(root / f'{side}.jar', entry['url'], entry['sha1'], entry['size'])

    sha = '85570609a0a5941a7d2918b6260b209de810f66f'
    name = 'vineflower-1.12.0.jar'
    gradle = Path(os.environ.get('GRADLE_USER_HOME', Path.home() / '.gradle'))
    local = gradle / 'caches/modules-2/files-2.1/org.vineflower/vineflower/1.12.0' / sha / name
    tool = fetch(local if local.is_file() else root / name,
                 f'https://repo.maven.apache.org/maven2/org/vineflower/vineflower/1.12.0/{name}', sha)
    with ZipFile(root / 'server.jar') as bundle:
        checksum, release, path = bundle.read('META-INF/versions.list').decode().strip().split('\t')
        inner = bundle.read('META-INF/versions/' + path)
        if release != '26.4' or hashlib.sha256(inner).hexdigest() != checksum:
            raise ValueError('服务端内包校验失败')

    def classes(jar):
        return {n for n in jar.namelist() if n.endswith('.class')}

    merged = root / 'merged.jar'
    archive = root / 'sources.zip'
    with ZipFile(root / 'client.jar') as client, ZipFile(io.BytesIO(inner)) as server:
        c, s = classes(client), classes(server)
        print('客户端、服务端、服务端独有类：', len(c), len(s), len(s - c), flush=True)
        if not archive.exists():
            with ZipFile(merged, 'w') as out:
                for n in sorted(c | s):
                    out.writestr(n, (client if n in c else server).read(n))
    expected = {n[:-6] + '.java' for n in c | s if '$' not in n}
    if not archive.exists():
        raw = root / 'vineflower.zip'
        with (root / 'vineflower.log').open('wb') as log:
            subprocess.run(['java', '-Xmx5g', '-Dfile.encoding=UTF-8', '-jar', str(tool),
                            '-thr=8', '-log=WARN', str(merged), str(raw)], cwd=root,
                           stdout=log, stderr=subprocess.STDOUT, check=True)
        with ZipFile(raw) as source:
            missing = expected.difference(source.namelist())
            if missing:
                raise ValueError(sorted(missing)[:20])
            with ZipFile(archive, 'x', ZIP_DEFLATED) as out:
                for n in sorted(source.namelist()):
                    if n.endswith('.java'):
                        out.writestr(n, source.read(n).decode('utf-8-sig'))
    with ZipFile(archive) as result:
        if expected.difference(result.namelist()) or result.testzip():
            raise ValueError('源码包不完整')
        failures = [n for n in result.namelist() if b"Couldn't be decompiled" in result.read(n)]
        print(archive, len(result.namelist()), '顶层路径', len(expected),
              '服务端独有顶层路径', sum('$' not in n for n in s - c), '反编译失败标记', failures)


if __name__ == '__main__':
    main()
