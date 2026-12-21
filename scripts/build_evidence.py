"""只读对照冷热构建产物，分开报告整包字节和解压后的文件差异。"""
import argparse
from hashlib import file_digest
import json
from pathlib import Path
from zipfile import BadZipFile, ZipFile
from zlib import error as CompressionError

if __package__:
    from .mc1211_build_kb import sha256
else:
    from mc1211_build_kb import sha256


def entries(path):
    files = {}
    with ZipFile(path) as jar:
        for info in jar.infolist():
            if info.is_dir():
                continue
            if info.filename in files:
                raise ValueError(f'{path.name} 重复条目：{info.filename}')
            with jar.open(info) as stream:
                files[info.filename] = file_digest(stream, 'sha256').hexdigest()
    if not files:
        raise ValueError(f'{path.name} 没有文件条目')
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cold', type=Path, help='冷构建 JAR')
    parser.add_argument('warm', type=Path, help='热构建 JAR')
    parser.add_argument('--json', action='store_true', help='列出全部差异及对应文件摘要')
    args = parser.parse_args()
    try:
        if args.cold.samefile(args.warm):
            raise ValueError('cold 和 warm 指向同一文件，请分别传入冷构建和热构建的两个独立产物')
        cold, warm = entries(args.cold), entries(args.warm)
        digests = dict(cold=sha256(args.cold), warm=sha256(args.warm))
    except (OSError, ValueError, BadZipFile, RuntimeError, CompressionError, EOFError) as exc:
        parser.error(str(exc))
    differences = {name: dict(cold=cold.get(name), warm=warm.get(name))
                   for name in sorted(cold.keys() | warm.keys()) if cold.get(name) != warm.get(name)}
    identical = digests['cold'] == digests['warm']
    if args.json:
        print(json.dumps(dict(sha256=digests, identical=identical, differences=differences), ensure_ascii=False))
    else:
        for run, digest in digests.items():
            print(run, digest)
        print('整包字节相同' if identical else '整包字节不同', f'文件差异 {len(differences)}')
        for name in list(differences)[:5]:
            print('仅热' if name not in cold else '仅冷' if name not in warm else '变更', name)
        if len(differences) > 5:
            print('… 用 --json 查看其余差异')
    return 0 if identical else 1


if __name__ == '__main__':
    raise SystemExit(main())
