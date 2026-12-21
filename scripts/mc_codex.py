"""Codex UserPromptSubmit 协议与 hooks.json 注册。"""

import json
import os
from pathlib import Path
import shlex
import sys
from tempfile import NamedTemporaryFile


EVENT = 'UserPromptSubmit'
MARKER = '--minecraft-modding-guide'


def main():
    try:
        event = json.load(sys.stdin.buffer)
        if not isinstance(event, dict) or event.get('hook_event_name') != EVENT:
            return
        fields = {key: event.get(key) for key in ('prompt', 'cwd', 'session_id')}
        if not all(isinstance(value, str) and value.strip() for value in fields.values()):
            return
        if __package__:
            from .mc_hook import inject
        else:
            from mc_hook import inject
        context = inject(dict(fields, host='codex', reset=False))
        if context:
            print(json.dumps({'hookSpecificOutput': {'hookEventName': EVENT,
                                                     'additionalContext': context}}))
    except Exception as error:
        print(f'mc_codex: {type(error).__name__}', file=sys.stderr)


def _handler():
    paths = [sys.executable, str(Path(__file__).resolve())]
    if os.name == 'nt':
        python, script = ["'" + path.replace("'", "''") + "'" for path in paths]
        python = '& ' + python
    else:
        python, script = map(shlex.quote, paths)
    return dict(type='command', command=f'{python} -E -s -B -X utf8 {script} {MARKER}', timeout=10)


def _save(path, original, config):
    data = (json.dumps(config, ensure_ascii=False, indent=2, allow_nan=False) + '\n').encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        staged = Path(temp.name)
    try:
        staged.write_bytes(data)
        if (path.read_bytes() if path.exists() else None) != original:
            raise ValueError(f'配置已变化，请重新运行：{path}')
        backup = ''
        if original is not None:
            with NamedTemporaryFile(dir=path.parent, prefix='hooks.json.', suffix='.bak',
                                    delete=False) as saved:
                saved.write(original)
                backup = f'；备份：{saved.name}'
        staged.replace(path)
        return backup
    finally:
        staged.unlink(missing_ok=True)


def _unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('hooks.json 存在重复键，请合并同一对象中的同名字段')
    return result


def manage(action, root, dry_run):
    if action not in ('install', 'update', 'uninstall', 'doctor'):
        raise ValueError(f'未知 Codex 操作 {action!r}，可选 install、update、uninstall、doctor')
    if root is None:
        folder = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex').expanduser()
    else:
        folder = Path(root).resolve(strict=True) / '.codex'
        if folder.is_symlink() or getattr(folder, 'is_junction', lambda: False)():
            raise ValueError(f'--root 下的 .codex 必须是实际目录，当前为链接：{folder}')
    path = folder / 'hooks.json'
    if path.is_symlink():
        raise ValueError(f'hooks.json 必须是普通文件，当前为符号链接：{path}')
    original = path.read_bytes() if path.exists() else None
    config = json.loads(original, object_pairs_hook=_unique) if original is not None else {}
    if not isinstance(config, dict) or not isinstance(config.setdefault('hooks', {}), dict):
        raise ValueError(f'{path}：顶层和 hooks 字段都应为 JSON 对象')
    groups = config['hooks'].setdefault(EVENT, [])
    if not isinstance(groups, list):
        raise ValueError(f'{path}：hooks.{EVENT} 应为数组')
    owned = []
    for index, group in enumerate(groups):
        if not isinstance(group, dict) or not isinstance(group.get('hooks', []), list):
            raise ValueError(f'{path}：hooks.{EVENT}[{index}] 应为对象，其中 hooks 字段应为数组')
        for pos, handler in enumerate(group.get('hooks', [])):
            if not isinstance(handler, dict):
                raise ValueError(f'{path}：hooks.{EVENT}[{index}].hooks[{pos}] 应为处理器对象')
            command = handler.get('command')
            if (handler.get('type') == 'command' and isinstance(command, str)
                    and command.endswith((' ' + MARKER, ' --minecraft-modding-skill')) and 'mc_codex.py' in command):
                owned.append((group, handler))

    target = None if action == 'uninstall' else _handler()
    current = len(owned) == 1 and owned[0][1] == target and not owned[0][0].get('matcher')
    if action == 'doctor':
        if not current:
            scope = ''
            if root is not None:
                project = str(folder.parent)
                quoted = "'" + project.replace("'", "''") + "'" if os.name == 'nt' else shlex.quote(project)
                scope = f' --root {quoted}'
            action = 'update' if owned else 'install'
            raise ValueError(f'{path}：需要 1 个使用当前命令且无 matcher 限制的受管钩子，现有 {len(owned)} 个。用 {action} --target codex{scope} --dry-run 预览')
        if not Path(__file__).with_name('mc_hook.py').is_file():
            raise ValueError('缺少 mc_hook.py，请检查技能目录')
        return f'{path}：{EVENT} 配置正常；请在 Codex /hooks 核实启用和信任状态'
    if current or (not owned and target is None):
        return f'{path}：无需更改'
    for group, handler in owned:
        group['hooks'].remove(handler)
        if not group['hooks'] and set(group) == {'hooks'}:
            groups.remove(group)
    if target:
        groups.append({'hooks': [target]})
    elif not groups:
        del config['hooks'][EVENT]
    if dry_run:
        return f'dry-run {action} {path}：{EVENT}，替换 {len(owned)} 项，写入 {int(bool(target))} 项'
    return f'{action} {path}' + _save(path, original, config)


if __name__ == '__main__':
    main()
