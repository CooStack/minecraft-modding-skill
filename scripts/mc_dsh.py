"""检查本地 DSH 插件包，交由当前配置档的插件管理器完成变更。"""

import json
import os
from pathlib import Path
import shutil
import subprocess


BUNDLE = Path(__file__).resolve().with_name('dsh')
NAME = '@local/minecraft-modding-context'


def manage(action, root, dry_run):
    if action not in ('install', 'update', 'uninstall', 'doctor'):
        raise ValueError(f'未知 DSH 操作 {action!r}，可选 install、update、uninstall、doctor')
    if root is not None:
        raise ValueError('DSH 插件按配置档生效，请去掉 --root；项目级配置用 --target codex --root <项目目录>')
    prefix = 'dry-run：' if dry_run else ''
    if action == 'uninstall':
        return prefix + f'待手动卸载：在 DSH 插件管理器核对 {NAME}，选择移除（list_bundles → remove_bundle）。'

    manifest = json.loads((BUNDLE / 'package.json').read_text(encoding='utf8'))
    if manifest.get('name') != NAME:
        raise ValueError(f'{BUNDLE / "package.json"}：name 应为 {NAME}')
    for path in (BUNDLE / manifest['exports']['.'], BUNDLE / manifest['dsh']['bundle']['patch'],
                 BUNDLE / manifest['exports']['./icon'], BUNDLE / 'locale/zh.json',
                 BUNDLE / 'locale/en.json', BUNDLE.parent / 'mc_hook.py'):
        if not path.is_file():
            raise FileNotFoundError(f'DSH 缺少文件：{path}')
    python = os.getenv('MC_DSH_PYTHON') or ('python' if os.name == 'nt' else 'python3')
    executable = shutil.which(python)
    if not executable:
        raise FileNotFoundError(f'找不到 {python}，请设置 MC_DSH_PYTHON 为 Python 解释器路径。')
    result = subprocess.run([executable, '-c',
                             'import sys; print("%d.%d" % sys.version_info[:2]); raise SystemExit(sys.version_info < (3, 10))'],
                            capture_output=True, text=True, encoding='utf8', timeout=3, check=False)
    if result.returncode or not result.stdout.strip():
        raise RuntimeError(f'MC_DSH_PYTHON 需要 Python 3.10+，{executable} 返回：{result.stderr.strip() or result.stdout.strip() or "无版本输出"}')
    if action == 'doctor':
        return prefix + (f'DSH 本地文件就绪：{BUNDLE}；Python {result.stdout.strip()}：{executable}。'
                         f'激活状态未验证，用 list_plugins 检查当前配置档中的 {NAME}。')
    if action == 'update':
        return prefix + (f'待手动更新：核对 {NAME} 仍链接到 {BUNDLE}，在 DSH 中重新启用插件'
                         '（list_plugins → set_plugin enabled=true）；路径变化时先移除再安装。')
    return prefix + (f'待手动安装：DSH 插件 → 添加插件 → 本地目录，选择 {BUNDLE} '
                     f'（install_bundle，包名 {NAME}）。影响当前配置档所有会话。')
