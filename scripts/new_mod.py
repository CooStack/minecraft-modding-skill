"""建立一个独立的 1.21.1 NeoForge 工程。只写入空目录，不启动构建。"""
import argparse
import json
from pathlib import Path
import re


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mod_id')
    parser.add_argument('--name', required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    key = args.mod_id
    if not re.fullmatch('[a-z][a-z0-9_]{1,63}', key):
        parser.error('模组 ID 需要 2 到 64 个小写字母、数字或下划线，以字母开头')
    if not args.name.strip() or not args.name.isprintable() or '$' in args.name:
        parser.error('请使用非空、无模板变量的单行展示名')
    dest = args.out
    if dest.is_symlink() or dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        parser.error('目标目录已有内容或为链接，请保留原工程并使用新目录')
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
    print(f'{key} · 已生成构建配置和入口类。继续实现玩法、注册和资源，完成后用系统 gradle build 打包。')


if __name__ == '__main__':
    main()
