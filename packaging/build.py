"""从可信检出生成共享的 DSH 插件、Codex 本地市场和独立 Skill。"""
import argparse
from hashlib import file_digest
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / 'packaging/guide'
BINARY = {'.sqlite', '.png'}


def runtime_files():
    items = subprocess.check_output(['git', 'ls-files', '--stage', '-z', '--', 'SKILL.md',
                                     'agents', 'assets', 'references', 'scripts'], cwd=ROOT)
    for entry in items.decode('utf8').split('\0')[:-1]:
        meta, name = entry.split('\t', 1)
        path = ROOT / name
        if not meta.startswith('100644 ') or not meta.endswith(' 0') or path.resolve(strict=True) != path:
            raise ValueError(f'{name}：打包要求 Git 模式 100644、阶段 0，路径不能经过链接')
        if path.suffix == '.png' and not name.startswith('references/'):
            raise ValueError(f'{name}：仅允许在 references 下发布 PNG 参考图')
        if path.suffix not in BINARY | {'.md', '.yaml', '.yml', '.py', '.template', '.json',
                                        '.jsonl', '.csv', '.tsv', '.html', '.js', '.svg'} or any(
                part.startswith('.') or part in ('__pycache__', 'node_modules') for part in Path(name).parts):
            raise ValueError(f'{name}：检查 runtime_files() 允许的文件扩展名和目录')
        yield name


def build(output):
    package = json.loads((GUIDE / 'package.json').read_bytes())
    name = package['name']
    if name != 'minecraft-modding-guide':
        raise ValueError('packaging/guide/package.json 的 name 应为 minecraft-modding-guide')
    skill = (ROOT / 'SKILL.md').read_text(encoding='utf8')
    version = re.search(r'^Skill version: `(\d+\.\d+\.\d+)`\.', skill, re.M)[1]
    if f'\nname: {name}\n' not in skill or package['version'] != version:
        raise ValueError(f'请核对 SKILL.md 的 name（应为 {name}）和 packaging/guide/package.json 的 version（应为 {version}）')
    if package.keys() & {'scripts', 'dependencies', 'optionalDependencies', 'devDependencies', 'peerDependencies', 'bin'}:
        raise ValueError('插件不允许安装脚本、依赖或命令入口')
    folder = output / f'Minecraft-Modding-Guide-{version}'
    archive = output / (folder.name + '.zip')
    checksum = archive.with_suffix('.zip.sha256')
    for path in (archive, checksum):
        if path.exists() or path.is_symlink():
            raise FileExistsError(f'发布文件已存在，请用 --out 指定新位置：{path}')
    folder.mkdir(parents=True, exist_ok=False)
    plugin = f'plugins/{name}'
    runtime = f'{plugin}/skills/{name}'
    files = {f'{runtime}/{path}': ROOT / path for path in runtime_files()}
    files[f'{plugin}/client.js'] = ROOT / 'scripts/dsh/client.js'
    files.update({f'{plugin}/{path}': GUIDE / path for path in
                  ('package.json', 'index.js', 'cordis.patch.yml', 'locale/en.json', 'locale/zh.json')})
    files[f'{plugin}/LICENSE'] = ROOT / 'LICENSE'
    for target, source in files.items():
        if source.resolve(strict=True) != source:
            raise ValueError(f'{target}：请使用真实源文件路径，移除路径中的链接')
        data = source.read_bytes()
        if target == f'{plugin}/client.js':
            data = data.replace(b'@local/minecraft-modding-context', name.encode())
        if source.suffix not in BINARY:
            if data.startswith(b'\xef\xbb\xbf'):
                raise ValueError(f'{target}：请另存为 UTF-8 无 BOM')
            data = data.decode('utf8').replace('\r\n', '\n').encode()
        dest = folder / target
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)

    title = json.loads((GUIDE / 'locale/zh.json').read_bytes())['meta']['title']
    manifest = {k: package[k] for k in ('name', 'version', 'description', 'keywords', 'license')}
    manifest.update(skills='./skills/', interface=dict(displayName=title, shortDescription=package['description'],
                                                      category='Developer Tools', capabilities=['Read']))
    entry = dict(name=name, source=dict(source='local', path=f'./{plugin}'), category='Developer Tools',
                 policy=dict(installation='AVAILABLE', authentication='ON_INSTALL'))
    market = dict(name='coostack-modding', interface=dict(displayName='Minecraft-Modding-Guide'), plugins=[entry])
    generated = {f'{plugin}/.codex-plugin/plugin.json': manifest, '.agents/plugins/marketplace.json': market}
    for target, body in generated.items():
        dest = folder / target
        dest.parent.mkdir(parents=True)
        dest.write_bytes((json.dumps(body, ensure_ascii=False, indent=2) + '\n').encode())

    subprocess.run([sys.executable, '-B', '-X', 'utf8', 'scripts/mc_index.py', '--check'],
                   cwd=folder / runtime, check=True)
    with ZipFile(archive, 'x') as bundle:
        for target in sorted(files.keys() | generated.keys()):
            item = ZipInfo(target)
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            bundle.writestr(item, (folder / target).read_bytes(), compress_type=ZIP_DEFLATED)
    with archive.open('rb') as stream:
        digest = file_digest(stream, 'sha256')
    with checksum.open('xb') as stream:
        stream.write(f'{digest.hexdigest()}  {archive.name}\n'.encode())
    print(archive, digest.hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT / 'dist', help='发布目录，默认 dist；生成带版本号的目录、ZIP 和 SHA-256 文件，遇同名产物停止')
    build(parser.parse_args().out.resolve())
