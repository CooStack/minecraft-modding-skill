"""建立一个独立的 1.21.1 NeoForge 工程。只写入空目录，不启动构建。"""
import argparse
import json
from pathlib import Path
import re


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mod_id', help='命名空间，匹配 [a-z][a-z0-9_]{1,63}，如 rain_bell')
    parser.add_argument('--name', required=True, help='模组展示名，如“听雨风铃”；使用单行可打印文字，排除 $')
    parser.add_argument('--out', type=Path, required=True, help='工程根目录，指定新路径或已有空目录')
    args = parser.parse_args()
    key = args.mod_id
    if not re.fullmatch('[a-z][a-z0-9_]{1,63}', key):
        parser.error('mod_id 长度为 2–64，以 a–z 开头，其余字符限 a–z、0–9 和下划线')
    if not args.name.strip() or not args.name.isprintable() or '$' in args.name:
        parser.error('--name 需要非空的单行展示名，去掉 $、换行和其他不可打印字符')
    dest = args.out
    if dest.is_symlink() or dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        parser.error(f'--out 需要新路径或非符号链接的空目录：{dest}')
    template = Path(__file__).resolve().parents[1] / 'assets/templates/neoforge-1.21.1'
    files = {}
    for filename in ('settings.gradle', 'build.gradle', 'gradle.properties',
                     'src/main/resources/META-INF/neoforge.mods.toml', 'src/main/java/dev/mod_MODID/Main.java'):
        source = (template / (filename + '.template')).read_text(encoding='utf8')
        files[filename.replace('MODID', key)] = source.replace('MODID', key).replace('DISPLAY_NAME', json.dumps(args.name, ensure_ascii=False))
    dest.mkdir(parents=True, exist_ok=True)
    for name, code in files.items():
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('x', encoding='utf8', newline='\n') as output:
            output.write(code)
    print(f'{key} · 已在 {dest} 生成构建配置和入口类。打包命令：gradle build')


if __name__ == '__main__':
    main()
