"""将全树快照和受管工作副本投影到本轮验收使用的正式路径。"""
from pathlib import Path

if __package__:
    from .mc_assets.store import checked, require
    from .mc_review_detect import PROGRAMS, source_index
else:
    from mc_assets.store import checked, require
    from mc_review_detect import PROGRAMS, source_index


SHARED = {'build.gradle', 'build.gradle.kts', 'gradle.properties', 'pom.xml', 'libs.versions.toml',
          'settings.gradle', 'settings.gradle.kts', 'fabric.mod.json', 'mods.toml', 'neoforge.mods.toml',
          'gradle-wrapper.properties', '.mod-assets.json'}


def dependencies(paths, affected):
    """专项也要覆盖实际关联的两端；不同资产链的局部证据可独立复用。"""
    result = set(paths)
    edges = {}
    for name, related in affected.items():
        edges.setdefault(name, set()).update(related)
        for other in related:
            edges.setdefault(other, set()).add(name)
    queue = list(result)
    while queue:
        for other in edges.get(queue.pop(), ()):
            if other not in result:
                result.add(other)
                queue.append(other)
    return result


def file_path(state, name):
    """既有独立证据保留绝对路径，工作副本始终按逻辑名回查当前版本。"""
    if name in state['physical']:
        return state['physical'][name]
    if name.startswith('@library/'):
        require(state['library'], '缺少外挂资产库映射：' + name)
        return checked(state['library'], name[9:])
    return Path(state['root']) / name


def proof_key(state, path):
    return state['proofKeys'].get(Path(path), path)


def _restore(files, name, stamp):
    if stamp is None:
        files.pop(name, None)
    else:
        files[name] = stamp


def project_files(state, files, scope, private, digest):
    """只消去有版本佐证且不影响本单的变化。未知文件沿用全树检查。"""
    root = Path(state['root'])
    baseline = state['baseline']
    work = scope['work']
    require(not state.get('work') or state['work'] == work, '验收工作单缺失或不匹配')
    library = Path(scope['library']) if scope['managed'] and scope.get('library') else None
    staged = scope['staged']
    owned = set(scope['owned']) | staged.keys()
    affected = {name: sorted(set(related)) for name, related in scope['affected'].items()}
    links = set(affected).union(*affected.values())
    protected = owned | links | set(state['tracked'])
    # 独立输入是已确认的依赖。不能用另一工作单的后续认领推翻这种关系。
    protected.update(k for row in state['history'] for k in row.get('inputs', ()))
    state.update(work=work, managed=scope['managed'], owned=sorted(owned), affected=affected,
                 pending=sorted(set(scope.get('pending', staged))), blocked=list(scope['blocked']),
                 physical={}, library=library, needsAuthorization=scope.get('needsAuthorization'),
                 protectedOverwrites=sorted(set(scope.get('protectedOverwrites', []))))

    # 不扫描整个外挂库。只读本单实际引用的正式件，避免把库中别的工程算进来。
    referenced = protected | set(scope.get('external', {})) | {k for k in baseline if k.startswith('@library/')}
    for name in referenced:
        if name in files and not name.startswith('@library/'):
            continue
        path = file_path(state, name)
        if name.startswith('@library/'):
            state['physical'][name] = path
        else:
            require(root in path.resolve().parents, '资产路径越出工程：' + name)
        if name not in files and path.is_file():
            files[name] = digest(path)
        if name in state['tracked']:
            files.setdefault(name, None)
        if 'revision' not in state and name.startswith('@library/') and files.get(name):
            baseline[name] = files[name]
            if info := source_index(path, logical=Path(name)):
                state['sources'][name] = info

    def protected_path(name):
        return name in protected or Path(name).name in SHARED

    def delta():
        return {k for k in baseline.keys() | files.keys() if baseline.get(k) != files.get(k)}

    # 旧台账可能在资产管理启用前就扫描过这些目录，不能将现在的剪枝当作删除。
    for name in baseline.keys() - files.keys():
        if name not in protected and any((root / name).is_relative_to(d) for d in private):
            files[name] = baseline[name]
    state['allChanged'] = sorted(delta())
    for name, published in scope.get('hidden', {}).items():
        if scope['managed'] and not protected_path(name):
            _restore(files, name, published)
            if 'revision' not in state:
                _restore(baseline, name, published)
                state['sources'].pop(name, None)

    for name, source in staged.items():
        path = Path(source)
        require(path.is_absolute() and not path.is_symlink(), '无效的资产工作副本：' + name)
        state['physical'][name] = path.resolve()
        files[name] = digest(path) if path.is_file() else None
        if not files[name]:
            state['blocked'].append('工作副本缺失：' + name)

    foreign = {}
    if not state['joint'] and scope['managed']:
        for name, owner in scope['foreign'].items():
            if (not protected_path(name) and owner.get('work') and owner['work'] != work and
                    owner.get('asset') and 'sha256' in owner and owner['sha256'] == files.get(name) and
                    (name in files or name in baseline)):
                foreign[name] = owner
                _restore(files, name, baseline.get(name))
    state['foreign'] = foreign
    unresolved = set()
    if scope['managed'] and work and not state['joint'] and scope.get('unassigned'):
        # 只有尚无归属和验收依据的资产先核归属。原风险、实测输入和失败项不降级。
        prior = {name for names in state.get('risks', {}).values() for name in names}
        for row in state['history']:
            prior.update(row.get('riskTargets', ()))
            prior.update(row.get('textureTargets', ()))
            prior.update(row['evidence'])
        for paths in state.get('legacyTargets', {}).values():
            prior.update(paths)
        for name in scope['unassigned']:
            if (not protected_path(name) and name not in prior and files.get(name) != baseline.get(name)
                    and Path(name).suffix.lower() not in PROGRAMS | {'.class', '.gradle'}):
                unresolved.add(name)
                _restore(files, name, baseline.get(name))
        if unresolved:
            state['blocked'].append('待确认资产归属：' + min(unresolved) + '；请 track、sync --file、--joint 或 scan 核对')
    state['unassigned'] = sorted(unresolved)
    state['proofKeys'] = {path: key for key, path in state['physical'].items()}
    state['proofKeys'].update({root / key: key for key in owned if key not in state['physical']})
    return delta()
