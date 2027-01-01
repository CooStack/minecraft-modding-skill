"""交付审查服务。所有入口共享范围计算、版本核销、互斥与台账事务。"""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
import re
import time

if __package__:
    from .mc_assets import ledger
    from .mc_assets.ownership import preserve_legacy_delivery
    from .mc_assets.scope import private_dirs, review_scope
    from .mc_assets.store import mutex, require
    from .mc_checks import records, rules, texture
    from .mc_checks.obligations import reconcile
    from .mc_review_detect import MOTION, impacts, include_related, request_scope, source_index
    from .mc_review_scope import file_path, project_files
    from .mc_review_snapshot import RUN_FILES, RUN_OUTPUTS, SOURCE_DIRS, digest, snapshot
else:
    from mc_assets import ledger
    from mc_assets.ownership import preserve_legacy_delivery
    from mc_assets.scope import private_dirs, review_scope
    from mc_assets.store import mutex, require
    from mc_checks import records, rules, texture
    from mc_checks.obligations import reconcile
    from mc_review_detect import MOTION, impacts, include_related, request_scope, source_index
    from mc_review_scope import file_path, project_files
    from mc_review_snapshot import RUN_FILES, RUN_OUTPUTS, SOURCE_DIRS, digest, snapshot


# 这些值包含本次投影出的工作稿路径、摘要和解释，不能作为下次审查的输入。
TRANSIENT = {'files', 'rules', 'titles', 'physical', 'library', 'proofKeys', 'reassigned', 'artInputs', 'registeredIcons'}


def exclusive(folder):
    # 进程退出自动释放，保留同一锁文件，避免删除另一进程已取得的锁。
    return mutex(folder / 'review.lock')


def _restore(store, workspace, catalog):
    state = store.load()
    if workspace is not None:
        require(Path(state['root']).resolve().is_relative_to(Path(workspace).resolve()), '台账不属于当前工作区')
    preserve_legacy_delivery(state)
    if 'selected' not in state:
        # 旧账保留显式承诺和已经核销过的项。未经确认的关键词命中仅作候选。
        manual = {g for g, why in state['scope'].items() if '手动补充' in why}
        state['selected'] = sorted(set(rules.checklist(catalog, manual)) | {r['id'] for r in state['history']})
        if any(k.startswith('ingame.') for k in state['selected']):
            state['selected'].extend(['ingame.prepare', 'ingame.run'])
    state.setdefault('joint', False)
    state.setdefault('corrections', [])
    state.setdefault('invalidations', {})
    state.setdefault('scanCache', {})
    # 旧账缺建账时间，以第一次升级读取为保守下界。相同字节不能证明来源于旧提交。
    state.setdefault('startedAt', time.time())
    return state


@dataclass(frozen=True)
class ScopeUpdate:
    """一次明确的审查范围增补；先选择逻辑项，再用本轮工作稿投影核对路径。"""
    prompt: str = ''
    texture_scope: tuple[str, ...] = ()
    categories: tuple[str, ...] = ()
    checks: tuple[str, ...] = ()
    custom: tuple[str, ...] = ()
    files: tuple[str, ...] = ()
    replacements: tuple[tuple[str, str, str], ...] = ()
    run_dirs: tuple[str, ...] = ()
    corrections: tuple[tuple[str, str, str], ...] = ()
    invalidate: bool = False
    invalidate_checks: tuple[str, ...] = ()
    work_order: str | None = None
    joint: bool = False

    def apply(self, state, catalog):
        if self.work_order is not None:
            order = self.work_order.strip()
            require(order and state.get('work') in (None, order), '需有效的工作单，不能切换已绑定的工作单')
            state['work'] = order
        state['joint'] = state['joint'] or self.joint
        require(not self.texture_scope or self.prompt.strip(), '--texture-scope 仅用于 sync --prompt 追加局部要求')
        if self.prompt.strip():
            texture.append_prompt(state, self.prompt, self.texture_scope)
        state['generation'] += int(self.invalidate)
        require('risk' not in self.categories, '风险按实际结果选择，用 --check risk.…')
        additions = set(rules.checklist(catalog, self.categories)) | set(self.checks)
        require(additions <= rules.checklist(catalog, catalog).keys(), '未知检查项')
        if any(k.startswith(('client.', 'ingame.')) for k in additions):
            additions.update(('ingame.prepare', 'ingame.run'))
        state['selected'] = sorted(set(state['selected']) | additions)
        for key in [*self.invalidate_checks, *sorted(additions)]:
            if key in self.invalidate_checks:
                require(key in state['checks'], '未找到局部失效项：' + key)
            elif not any(key in c['basis'] for c in state['corrections']):
                continue
            state['invalidations'][key] = state['invalidations'].get(key, 0) + 1
        for entry in self.custom:
            name, _, title = entry.partition('=')
            require(re.fullmatch('[a-z][a-z0-9_]*', name) and title.strip() and 'extra.' + name not in state['extra'],
                    '自定义项须唯一 name=要求')
            state['extra']['extra.' + name] = title
        self._track(state)

    def _track(self, state):
        root = Path(state['root'])
        for name in self.run_dirs:
            game_dir = (root / name).resolve()
            require(not Path(name).is_absolute() and root in game_dir.parents and
                    not SOURCE_DIRS.intersection(game_dir.relative_to(root).parts) and
                    (not game_dir.exists() or game_dir.is_dir()), '运行目录须为工程内的非源码相对目录')
            key = game_dir.relative_to(root).as_posix()
            if key not in state.setdefault('runDirs', []):
                state['runDirs'].append(key)
        tracked = set(state['tracked'])
        for old, new, reason in self.replacements:
            key = (root / old).resolve().relative_to(root).as_posix()
            require(key in tracked and reason.strip(), '仅替换已移走的跟踪文件并注明原因')
            tracked.remove(key)
            state['replacements'].append(dict(old=key, new=new, reason=reason, revision=state['revision']))
        for name in self.added_files():
            item = (root / name).resolve()
            require(root in item.parents, '需工程内已有产物：' + name)
            tracked.add(item.relative_to(root).as_posix())
        state['tracked'] = sorted(tracked)

    def added_files(self):
        yield from self.files
        for _, new, _ in self.replacements:
            yield new

    def verify(self, state):
        root = Path(state['root'])
        require(set(self.texture_scope) <= set(state['risks'].get('risk.texture', ())),
                '--texture-scope 须为本轮 risk.texture 内的完整逻辑路径；漏检先用 --file')
        for old, _, _ in self.replacements:
            key = (root / old).resolve().relative_to(root).as_posix()
            require(not file_path(state, key).exists(), '仅替换已移走的跟踪文件并注明原因')
        for name in self.added_files():
            key = (root / name).resolve().relative_to(root).as_posix()
            require(state['files'].get(key), '需工程内已有产物：' + name)


def _project(state, files, work, private):
    """先确定本单的物理版本和差异，再按实际影响推导候选与风险。"""
    state['nativeInputs'] = work.get('nativeInputs', {})
    state['artInputs'] = work.get('artInputs', {})
    state['textureApproval'] = work.get('textureApproval', False)
    state['pendingAssets'] = work.get('pendingAssets', {})
    state['trial'] = work.get('trial')
    changed = project_files(state, files, work, private, digest)
    # sync 后确认了自定义目录，基线中的旧存档和日志没有被删，不能误报为交付变更。
    for run in state.get('runDirs', []):
        changed = {k for k in changed if not k.startswith(run + '/') or
                   k[len(run)+1:].split('/', 1)[0] not in RUN_OUTPUTS | RUN_FILES}
    changed.update(state['tracked'])
    changed.update(state['owned'])
    selected_motion = set(MOTION).intersection(state['selected'])
    ingame = bool(selected_motion) or 'ingame.run' in state['selected']
    requested, force = request_scope(state['prompt'])
    if force:
        selected_motion.add('risk.force')
    candidates, risks = impacts(Path(state['root']), changed, state.get('sources', {}), state['tracked'],
                                motion=selected_motion, ingame=ingame, physical=state['physical'])
    for group, why in requested.items():
        candidates.setdefault(group, []).extend(why)
    state.update(files=files, candidates=candidates, risks=risks, changed=sorted(changed))
    # 自动发现的交付目标进入任务版本；仅在回执中声明的生成源按实际受审项绑定。
    state['registeredIcons'] = set(work.get('icons', ()))
    state['iconTargets'] = sorted(state['registeredIcons'].intersection(risks.get('risk.texture', ())))
    texture.recover_scopes(state)
    state['missing'] = sorted({k for k in state['tracked'] if not files.get(k)} | set(work.get('missingPublished', [])))
    state['manifest'] = {k: files.get(k) for k in state['changed']}


@dataclass(frozen=True)
class ReviewService:
    """只持有输入来源。每个操作都在锁内重新核实项目和台账，不跨调用保留审查结果。"""
    skill_root: Path = rules.ROOT
    scope: Callable = review_scope
    private: Callable = private_dirs
    scan: Callable = snapshot
    read_rule: Callable = rules.rule_digest

    def list(self, groups=()):
        catalog = rules.load_catalog(self.skill_root)
        rows = rules.checklist(catalog, groups) if groups else {'core.verify': catalog['core']['checks']['verify']}
        guides = {g: [] for g in ['core', *groups]}
        include_related(guides)
        return {'categories': sorted(catalog), 'checks': rows, 'guides': {g: catalog[g]['guide'] for g in guides}}

    def init(self, folder, root, changes: ScopeUpdate):
        require(root and changes.prompt.strip(), 'init 必须指定 --root 和 --prompt')
        require(not changes.texture_scope, '--texture-scope 仅用于 sync --prompt 追加局部要求')
        require(not (changes.corrections or changes.invalidate_checks), '纠偏与局部失效用 sync')
        return self._run('init', folder, root=Path(root).resolve(), changes=changes)

    def sync(self, folder, changes: ScopeUpdate, *, workspace=None):
        return self._run('sync', folder, changes=changes, workspace=workspace)

    def record(self, folder, data, *, source=None, workspace=None):
        return self._run('record', folder, data=data, source=source, workspace=workspace)

    def status(self, folder, *, workspace=None):
        return self._run('status', folder, workspace=workspace)

    def gate(self, folder, *, workspace=None, candidate=False):
        return self._run('gate', folder, workspace=workspace, candidate=candidate)

    def _refresh(self, action, folder, state, catalog, corrections):
        root = Path(state['root'])
        private, cache = self.private(root), state['scanCache']
        run_dirs, tracked = state.get('runDirs', []), state['tracked']
        if action == 'init':
            baseline = self.scan(root, (), run_dirs, private=private, cache=cache)
            state['baseline'] = baseline
            state['sources'] = {k: info for k in baseline if (info := source_index(root / k))}
        # 首次扫描已覆盖全部项目内跟踪件时，沿用基线；外挂库始终由工作单核实。
        if action == 'init' and all(k in baseline or k.startswith('@library/') for k in tracked):
            files = baseline.copy()
        else:
            files = self.scan(root, tracked, run_dirs, private=private, cache=cache, reuse=action == 'status')
        work = self.scope(root, folder, state.get('work'), state['baseline'], files, tracked, state['joint'],
                          since=state['startedAt'])
        prior_risks = state.get('risks', {})
        _project(state, files, work, private)
        reconcile(state, catalog, prior_risks, corrections, folder, skill_root=self.skill_root, read_rule=self.read_rule)
        rules.update_revision(state)

    def _run(self, action, folder, *, root=None, workspace=None, changes=None, data=None, source=None, candidate=False):
        folder = Path(folder).resolve()
        catalog = rules.load_catalog(self.skill_root)
        if action == 'init':
            require(not folder.is_relative_to(root), '任务目录必须在工程外')
            ledger.require_new(folder)
            folder.mkdir(parents=True, exist_ok=True)
        else:
            require(ledger.exists(folder), '请先 init')
        with exclusive(folder):
            with ledger.opened(folder, writable=True) as store:
                if action == 'init':
                    ledger.require_new(folder)
                    state = dict(root=str(root), prompt='', tracked=[], extra={}, checks={}, generation=0,
                                 history=[], replacements=[], selected=[], joint=False, corrections=[],
                                 invalidations={}, scanCache={}, startedAt=time.time())
                else:
                    state = _restore(store, workspace, catalog)
                if changes:
                    changes.apply(state, catalog)
                self._refresh(action, folder, state, catalog, changes.corrections if changes else ())
                if changes:
                    changes.verify(state)
                if action == 'record':
                    records.record(state, data, folder, source)
                output = records.report(state, candidate=candidate)
                for key in TRANSIENT:
                    state.pop(key)
                store.save(state)
            # 提交失败时不能覆盖旧摘要。摘要写入失败时，历史已经提交，不得让调用方重放。
            try:
                ledger.summary(folder, output)
            except (OSError, ValueError) as exc:
                raise ValueError(f'台账已提交，摘要更新失败；请用 status 恢复，勿重复提交：{exc}') from exc
            return output
