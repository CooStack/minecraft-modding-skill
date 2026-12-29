"""Minecraft delivery review: local, evidence-backed checklist, not a quality oracle."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import time
from collections import Counter
from datetime import datetime, timezone

if __package__:
    from .mc_assets.scope import private_dirs, review_scope
    from .mc_assets.store import mutex
    from .mc_review_detect import MOTION, detect, impacts, include_related, source_index
    from .mc_review_scope import SHARED, dependencies, project_files, proof_key, file_path
    from .mc_prompt_scope import motion_cues
    from .visual_evidence import check_review
else:
    from mc_assets.scope import private_dirs, review_scope
    from mc_assets.store import mutex
    from mc_review_detect import MOTION, detect, impacts, include_related, source_index
    from mc_review_scope import SHARED, dependencies, project_files, proof_key, file_path
    from mc_prompt_scope import motion_cues
    from visual_evidence import check_review

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'.git', '.gradle', '.idea', '.venv', '__pycache__', 'node_modules', '.pytest_cache'}
RUN_OUTPUTS = {'logs', 'saves', 'screenshots', 'crash-reports', '.fabric', '.mixin.out', 'server-resource-packs'}
RUN_FILES = {'options.txt', 'servers.dat', 'servers.dat_old', 'usercache.json', 'usernamecache.json', 'command_history.txt'}
SOURCE_DIRS = {'src', 'resources', 'assets', 'data', 'minecraft-tests', 'test', 'tests'}
STATES = {'PASS', 'FAIL', 'BLOCKED', 'N/A'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def token(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def rule_digest(path):
    value = digest(path)
    # 归属、提交和自动续跑说明不改变已核实的 5.1.18 游戏内回归、动作与核销契约。
    # 按实际章节而非每个发行包整篇的摘要识别这一兼容基线。
    if path.name == 'delivery-review.md':
        _, heading, body = path.read_text(encoding='utf8').partition('## 游戏内回归')
        if not heading or hashlib.sha256(body.encode()).hexdigest() != '8627db2e5db98195a5cf1ca1ae2d1498a2e08381a7e60ef04594f9c8ee282240':
            return value
        return '7d4acd31e6f5ad989b8528a415031b70be391c02536f221bc1c92d4497b4b1e6'
    return value


def rule_binding(group, guide):
    stamp = rule_digest(ROOT / guide.split('#')[0])
    # 5.1.6 → 5.1.7 只改同文档中的动作专项。仅此版本对的实测契约等价，
    # 不让已完成的 prepare/run 被迫领取新 runId；动作仍按实际规则和标题绑定。
    if group == 'ingame' and stamp == 'dfc20f175a8acb8d8f95a78b39db4e72c1cfb7858040dd61604b0c8801fb52b1':
        stamp = '36eeedec90c1cefb20861238c983d438c2f9085e858d0a57f3f7dd8cf5123d02'
    return token([guide, stamp])


def load_catalog():
    result = {}
    for name in ('art', 'game'):
        table = json.loads((ROOT / 'assets/review' / (name + '.json')).read_text(encoding='utf8'))
        require(not result.keys() & table.keys(), '重复领域')
        result.update(table)
    for category, group in result.items():
        guide = ROOT / group['guide'].split('#')[0]
        require(guide.is_file() and group['checks'], '缺指导或检查项：' + category)
    return result


def categories(raw, catalog):
    keys = [s.strip() for s in raw.split(',')] if raw else []
    require(set(keys) <= catalog.keys(), '未知类别：' + ','.join(sorted(set(keys) - catalog.keys())))
    return keys


def checklist(catalog, scope):
    rows = {}
    for group in sorted(scope):
        for name, title in catalog[group]['checks'].items():
            rows[group + '.' + name] = title
    return rows


def fail_scan(error):
    raise error


def snapshot(root, tracked, run_dirs=(), *, private=None):
    require(root.is_dir(), '找不到工程')
    files = {}
    private = private_dirs(root) if private is None else private
    game_dirs = {root / d for d in run_dirs}
    for base, dirs, names in os.walk(root, onerror=fail_scan):
        folder = Path(base)
        under_source = bool(SOURCE_DIRS.intersection(folder.relative_to(root).parts))
        module = not under_source and ('build.gradle' in names or 'build.gradle.kts' in names)
        game = folder != root and not under_source and (folder.name == 'run' or folder.parent.name == 'runs' or folder in game_dirs)
        dirs[:] = [d for d in dirs if d not in SKIP and folder / d not in private and not (folder / d).is_symlink()
                   and not (module and d == 'build') and not (game and d in RUN_OUTPUTS)
                   and not (folder == root and d in {'build', 'out', 'run', 'runs', 'target', 'dist'})]
        for name in names:
            if game and name in RUN_FILES:
                continue
            path = folder / name
            if not path.is_symlink() and path.is_file():
                files[path.relative_to(root).as_posix()] = digest(path)
    for key in tracked:
        if key.startswith('@library/'):
            continue  # 外挂库只在核实项目映射后按件读取。
        path = root / key
        require(root in path.resolve().parents, '跟踪文件越出工程：' + key)
        files[key] = digest(path) if path.is_file() else None
    return files


def texture_inputs(state, paths):
    return paths | {p for name in paths for p in state['artInputs'].get(name, ())}


def binding(state, key, inputs=None, *, direct_texture=False):
    # Revision protects a write against racing changes. Reuse is a separate,
    # per-result decision: always include detected risk inputs.
    files = state['files']
    group = key.partition('.')[0]
    if inputs:
        paths = set(inputs) | set(state['risks'].get(key, []))
        if group == 'ingame':
            paths.update(state['risks'].get('risk.client', []))
        # 原图盲审只随实际画面输入失效；构建、加载和组合画面仍绑定公共契约。
        if key == 'risk.texture' and direct_texture:
            paths = texture_inputs(state, paths)
        else:
            paths.update(k for k in files if Path(k).name in SHARED)
            paths = dependencies(paths, state.get('affected', {}))
        files = {k: files.get(k) for k in paths}
    rule = 'motion' if key in MOTION else 'textureReview' if key == 'risk.texture' else group
    if key == 'risk.texture':
        files = [files, state['risks'].get(key, [])]
    basis = [files, state['generation'], state['invalidations'].get(key, 0),
             state['titles'].get(key), state['rules'].get(rule),
             state['prompt'] if not inputs or key in MOTION or key == 'risk.texture' else None]
    native = {n: h for n, h in state.get('nativeInputs', {}).items() if not inputs or n in paths}
    if native:
        basis.append(native)
    trial = {n: h for n, h in (state.get('trial') or {}).items() if not inputs or n in paths}
    if trial:
        basis.append(trial)
    return token(basis)


def recorded_binding(state, row):
    return binding(state, row['id'], row.get('inputs'), direct_texture=row.get('directTexture', False))


def intact(proof, hashes, state):
    for path, expected in proof.items():
        if path not in hashes:
            source = file_path(state, path)
            hashes[path] = digest(source) if source.is_file() else None
        if hashes[path] != expected:
            return False
    return True


def active_failures(state, prior_risks):
    """保留上次通过后的全部失败，不用后来的空记录或缩窄的 inputs 覆盖原范围。"""
    failures, retained = {}, {}
    for i in reversed(range(len(state['history']))):
        row = state['history'][i]
        key = row['id']
        if not key.startswith('risk.'):
            continue
        if row['status'] == 'PASS':
            # 本单通过的结果没有重验被剔除的他单件；这些路径仍依赖有效的纠偏依据。
            excluded = set(row.get('reassigned', ()))
            retained[key] = retained.get(key, excluded) & excluded
            continue
        if row['status'] not in ('FAIL', 'BLOCKED') or key in retained and not retained[key]:
            continue
        versions = row.get('riskTargets', state.get('legacyTargets', {}).get(str(i)))
        if versions is None:
            # 旧账不改原记录。仅在原始未过滤快照能重现失败时的 binding 时迁移版本。
            names = row.get('textureTargets') or (prior_risks.get(key) if row.get('revision') == state['revision'] else [])
            raw = state['files'].copy()
            for name, owner in state['foreign'].items():
                if owner['sha256'] is None:
                    raw.pop(name, None)
                else:
                    raw[name] = owner['sha256']
            old = dict(state, files=raw, risks={**prior_risks, key: names}, affected={})
            if names and binding(old, key, row.get('inputs')) == row.get('binding'):
                versions = {name: raw.get(name) for name in names}
                state.setdefault('legacyTargets', {})[str(i)] = versions
        if key in retained:
            versions = {k: v for k, v in (versions or {}).items() if k in retained[key]}
            if not versions:
                continue
        failures.setdefault(key, []).append((i, row, versions or {}))
    return failures


def foreign_claim(state, failures, key, name):
    owner = state['foreign'].get(name)
    if not owner or not owner['sha256'] or state['blocked']:
        return None
    indices = []
    for i, row, versions in failures.get(key, []):
        if name in versions:
            if (row['status'] != 'FAIL' or name in row.get('ownedTargets', ()) or
                    versions[name] != owner['sha256']):
                return None
            indices.append(i)
    return dict(owner=owner, failures=indices) if indices else None


def refresh(state, catalog, corrections=(), folder=None, initial=False):
    root = Path(state['root'])
    private = private_dirs(root)
    files = state['baseline'].copy() if initial and not state['tracked'] else snapshot(
        root, state['tracked'], state.get('runDirs', []), private=private)
    # 旧账缺建账时间，以第一次升级读取为保守下界。相同字节不能证明来源于旧提交。
    state.setdefault('startedAt', time.time())
    work = review_scope(root, folder, state.get('work'), state['baseline'], files, state['tracked'], state['joint'],
                        since=state['startedAt'])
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
    if motion_cues(state['prompt'], force_only=True):
        selected_motion.add('risk.force')
    candidates, risks = impacts(root, changed, state.get('sources', {}), state['tracked'],
                                motion=selected_motion, ingame=ingame, physical=state['physical'])
    for group, why in detect(state['prompt'], []).items():
        if group != 'core':
            candidates.setdefault(group, []).extend(why)
    prior_risks = state.get('risks', {})
    state.update(files=files, candidates=candidates, risks=risks, changed=sorted(changed))
    titles = {**checklist(catalog, catalog), **state['extra']}
    state['titles'] = titles
    state['rules'] = {g: rule_binding(g, spec['guide']) for g, spec in catalog.items()}
    selected = {'core.verify', *state['extra'], *state['selected'], *risks}
    # A previously reported failure cannot disappear through a new classifier.
    latest = {r['id']: r for r in state['history']}
    unresolved = {k for k, row in latest.items() if row['status'] in ('FAIL', 'BLOCKED')}
    selected.update(unresolved)
    reassessed = {key for key, row in latest.items() if row.get('reassigned')}
    if 'risk.texture' in selected | reassessed:
        state['rules']['textureReview'] = digest(ROOT / 'references/texture-review.md')
    if (selected | reassessed).intersection(MOTION):
        state['rules']['motion'] = token([rule_digest(ROOT / 'references' / name) for name in
                                        ('delivery-review.md', 'visual-evidence.md', 'animation-authoring.md')])
    # risk.client asks whether an actual run is needed. Only this decision
    # can be revisited with fresh scope evidence, never an actual failed run.
    decision = latest.get('risk.client', {})
    if decision.get('status') == 'BLOCKED' and not any(
            r['id'] == 'risk.client' and r['status'] == 'FAIL' for r in state['history']):
        unresolved.discard('risk.client')
    for key in selected:
        require(key in titles, '历史检查项缺失，需迁移：' + key)
    failures = active_failures(state, prior_risks)
    failed_textures = {name for _, row, targets in failures.get('risk.texture', ())
                       for name in (targets or row.get('textureTargets', ()))}
    for target, reason, filename in corrections:
        key, _, name = target.partition(':')
        if name and key in failures and name in state['foreign']:
            claim = foreign_claim(state, failures, key, name)
            require(claim and reason.strip(), '不能通过纠偏丢弃失败或受阻结论：需核实历史版本、归属及影响')
            proof = evidence([filename], folder, state)
            paths = independent(state, proof, folder)
            owner = claim['owner']
            require(not set(proof.values()) & {owner['sha256'], state['baseline'].get(name)} and
                    not any(set(proof.values()).intersection(row['evidence'].values())
                            for i, row, _ in failures[key] if i in claim['failures']), '误挂纠偏须补独立依据')
            text = paths[0].read_text(encoding='utf-8-sig')
            if paths[0].suffix.lower() == '.json':
                text = json.dumps(json.loads(text), ensure_ascii=False)
            require(all(re.search(r'(?<![\w./@\\-])' + re.escape(ref) + r'(?![\w./@\\-])', text)
                        for ref in (name, owner['work'], owner['sha256'])),
                    '误挂证据须定位逻辑路径、他单编号、SHA-256 并说明无影响依据')
            state['corrections'].append(dict(target=key, foreignPath=name, claim=claim, reason=reason,
                                             evidence=proof, basis={key: binding(state, key)},
                                             time=datetime.now(timezone.utc).isoformat()))
            continue
        texture = target.removeprefix('risk.texture:') if target.startswith('risk.texture:') else None
        if texture is not None:
            require(texture in risks.get('risk.texture', []), '须指明误报图片的工程相对路径')
            target = 'risk.texture'
        elif target == 'risk.texture':
            require(not risks.get(target), '纹理误报须逐件举证：--correct risk.texture:工程相对路径 原因 证据')
        keys = sorted(k for k in selected if k == target or k.startswith(target + '.'))
        require(keys and reason.strip() and target != 'risk' and not target.startswith(('core', 'extra', 'ingame.')),
                '需指明已选领域或误判项及纠正原因；不可移除核心、自定义或单个实测步骤')
        require(not unresolved.intersection(keys) or texture and texture not in failed_textures,
                '不能通过纠偏丢弃失败或受阻结论，请先核实并补验原问题')
        proof = evidence([filename], folder, state)
        paths = independent(state, proof, folder)
        if target == 'risk.client' and decision.get('status') == 'BLOCKED':
            require(not set(proof.values()).intersection(decision['evidence'].values()), '需补充本次等效覆盖的独立证据')
        refs = {texture} if texture else {Path(k).name for k in risks.get(target, changed)} | {target}
        require(any(any(ref.encode() in line and line.strip() != ref.encode() for ref in refs)
                    for p in paths for line in p.read_bytes().splitlines()),
                '纠偏证据须可定位：附含改动文件名或目标项标识的差异、引用、策略或测试记录')
        state['corrections'].append(dict(target=target, reason=reason, evidence=proof, texture=texture,
                                         basis={k: binding(state, k) for k in keys},
                                         time=datetime.now(timezone.utc).isoformat()))
    corrected, hashes, excluded, reassigned = set(), {}, set(), {}
    for row in state['corrections']:
        if intact(row['evidence'], hashes, state):
            if row.get('foreignPath'):
                key, name = row['target'], row['foreignPath']
                if (row['claim'] == foreign_claim(state, failures, key, name) and
                        row['basis'][key] == binding(state, key)):
                    reassigned.setdefault(key, set()).add(name)
                    corrected.add(key + ':' + name)
                continue
            if row.get('texture'):
                if ('risk.texture' in selected and row['texture'] not in failed_textures and
                        row['basis']['risk.texture'] == binding(state, 'risk.texture')):
                    excluded.add(row['texture'])
                continue
            corrected.update(k for k, stamp in row['basis'].items() if k in selected and stamp == binding(state, k)
                             and (k != 'risk.client' or row['time'] > decision.get('time', '')))
    if excluded:
        risks['risk.texture'] = [k for k in risks['risk.texture'] if k not in excluded]
        if not risks['risk.texture'] and 'risk.texture' not in state['selected']:
            corrected.add('risk.texture')
        corrected.update('risk.texture:' + k for k in excluded)
    for key, names in reassigned.items():
        # 只撤销已证实的误挂路径，同类的当前风险与手动选项仍要核销。
        if key not in risks and key not in state['selected'] and all(
                versions and versions.keys() <= names for _, _, versions in failures[key]):
            unresolved.discard(key)
            corrected.add(key)
    state['reassigned'] = {k: sorted(names) for k, names in reassigned.items()}
    state['foreignFailures'] = {}
    for key, rows in failures.items():
        names = {name for _, row, versions in rows for name in (versions or row.get('textureTargets', ()))
                 if name in state['foreign']}
        pending = names - reassigned.get(key, set())
        if pending:
            state['foreignFailures'][key] = sorted(pending)
            selected.add(key)
            unresolved.add(key)
    corrected -= unresolved
    selected -= corrected
    if 'ingame.run' in selected:
        selected.discard('risk.client')  # the two actual checks discharge this decision
    checks = {k: titles[k] for k in sorted(selected)}
    scope = {k.partition('.')[0]: ['已确认'] for k in checks}
    guides = {g: catalog[g]['guide'] for g in scope if g in catalog}
    if 'risk.texture' in selected:
        guides['textureReview'] = 'references/texture-review.md'
    if selected.intersection(MOTION):
        guides['motion'] = 'references/delivery-review.md#游戏内动作专项'
    state.update(scope=scope, checks=checks, corrected=sorted(corrected), guides=guides)
    version = [files, state['generation'], state['prompt'], state['tracked'], state.get('runDirs', []), checks,
               state['invalidations'], state['corrections'], {g: state['rules'][g] for g in guides}]
    if state['work'] or state['joint'] or state['affected'] or state['blocked']:
        version.extend([state['work'], state['joint'], state['changed'], state['affected'], state['blocked']])
    if state['nativeInputs']:
        version.append(state['nativeInputs'])
    if state['trial']:
        version.append(state['trial'])
    if state.get('texturePrompts'):
        version.append(state['texturePrompts'])
    fingerprint = token(version)
    if state.get('fingerprint') != fingerprint:
        state['revision'] = token([state.get('revision'), fingerprint])
        state['fingerprint'] = fingerprint
    state['missing'] = sorted({k for k in state['tracked'] if not files.get(k)} | set(work.get('missingPublished', [])))
    state['manifest'] = {k: files.get(k) for k in state['changed']}


def evidence_path(name, folder, state):
    path = (folder / name).resolve()
    root = Path(state['root'])
    key = path.relative_to(root).as_posix() if root in path.parents else name
    return file_path(state, key) if key in state['physical'] or key in state['owned'] and not path.exists() else path


def evidence(paths, folder, state):
    require(isinstance(paths, list), 'evidence 必须是文件路径列表')
    result = {}
    for name in paths:
        path = evidence_path(name, folder, state)
        require(path.is_file() and path.stat().st_size > 0, '证据缺失或为空：' + str(path))
        result[str(path)] = digest(path)
    return result


def usable_artifact(path, *, entry=False, report=False):
    # 只排除明显空壳和说明文档；不假设测试框架、语言、目录或回执格式。
    if not report and path.suffix.lower() in {'.md', '.markdown', '.rst'}:
        return False
    with path.open('rb') as f:
        sample = f.read(65536).removeprefix(b'\xef\xbb\xbf').strip()
    if sample in {b'', b'{}', b'[]', b'null'} or report and sample.lower() in {
            b'pass', b'passed', b'ok', b'true', b'success', '通过'.encode()}:
        return False
    if path.suffix.lower() == '.json' and path.stat().st_size <= 65536:
        try:
            payload = json.loads(sample)
        except (ValueError, UnicodeError, RecursionError):
            return False
        if entry and isinstance(payload, dict) and 'steps' in payload:
            return bool(payload['steps'])
        return bool(payload)
    return True


def independent(state, proof, folder):
    """A source file, the ledger, or a copy of either is not a test result."""
    # Reports may be produced inside the project. Exclude implementation files
    # and known deliveries, not an entire filesystem location.
    inputs = set(state['tracked']) | {name for paths in state['risks'].values() for name in paths}
    excluded = {state[group].get(k) for group in ('files', 'baseline') for k in inputs}
    if (folder / 'review.json').is_file():
        excluded.add(digest(folder / 'review.json'))
    paths = []
    for p, h in proof.items():
        path = Path(p)
        if h in excluded or path.suffix.lower() in {'.java', '.kt', '.kts', '.js', '.ts', '.py', '.scala', '.groovy'}:
            continue
        if not usable_artifact(path, report=True):
            continue
        with path.open('rb') as stream:
            sample = stream.read(65536).strip()
        if sample.startswith(b'{'):
            try:
                data = json.loads(sample)
            except ValueError:
                pass  # a partial read or stream, not necessarily one JSON document
            else:
                if isinstance(data, dict) and (data.keys() <= {'status', 'success', 'ok', 'passed'} or
                                               data.keys() == {'revision', 'results'} or {'checksum', 'history'} <= data.keys()):
                    continue
        paths.append(path)
    require(paths, '需独立结果或范围证据，不可仅附改动本身、台账、空文件或说明')
    return paths


def capture_receipts(value):
    if isinstance(value, dict):
        if 'mediaId' in value:
            yield value
        for child in value.values():
            yield from capture_receipts(child)
    elif isinstance(value, list):
        for child in value:
            yield from capture_receipts(child)


def motion_source(media, paths, *, require_complete=True):
    # 本地原片按内容识别；归档回执按完整标识匹配，clip1 不能命中 clip10。
    marker = re.compile(rb'(?<![\w.-])' + re.escape(media.encode()) + rb'(?![\w.-])')
    found = None
    for path in paths:
        with path.open('rb') as stream:
            header = stream.read(32)
            if (header[4:8] == b'ftyp' or header.startswith((b'\x1aE\xdf\xa3', b'GIF8')) or
                    header[:4] == b'RIFF' and header[8:12] == b'AVI '):
                if media in (str(path), path.name):
                    found = digest(path)
            elif b'\0' not in header:
                if path.suffix.lower() == '.json':
                    stream.seek(0)
                    receipts = list(capture_receipts(json.load(stream)))
                    if receipts:
                        for receipt in receipts:
                            if receipt['mediaId'] == media:
                                if require_complete:
                                    require(receipt.get('coverage') != 'incomplete', '流畅性未验证，原片采集回执覆盖不完整：' + media)
                                found = found or media
                        continue
                stream.seek(0)
                for line in stream:
                    if marker.search(line) and line.strip() != media.encode():
                        # 单路原始回执的明确缺口不能被观测表中的 complete 覆盖。
                        if require_complete and line.count(b'mediaId') == 1:
                            require(not re.search(rb'\bcoverage"?\s*[:=]\s*"?incomplete\b', line, re.I),
                                    '原片采集回执覆盖不完整：' + media)
                        found = found or media
    require(found, '缺原片或包含该 media 标识的独立采集回执：' + media)
    return found


def motion_outcome(state, row, paths, folder, previous):
    def attachment(key):
        name = row.get(key)
        require(isinstance(name, str) and (folder / name).resolve() in paths,
                '游戏内动作须在 evidence 中附 motionPlan 和 motionRecords 指向的原帧计划与观测')
        return (folder / name).resolve()

    plan, records = attachment('motionPlan'), attachment('motionRecords')
    review = check_review(plan, records)
    # 已达标的旧 smooth 计划可复用；独立力度行不受其他流畅性行缺证影响。
    force = row['id'] == 'risk.force'
    ids = (review['force_ids'] if force else []) or review['motion_ids']
    require(ids and review['source'] == 'client', '力度须有实机 motion 原帧，流畅性须有 smooth 全段及关键段')
    blocked = [r for r in review['results'] if r['id'] in ids and r['id'] in review['blocking_ids']]
    require(not blocked, '动作原帧未通过：' + '；'.join(
        f"{r['id']} {r['status']} {'，'.join(r['gaps'])}" for r in blocked[:5]))
    # 媒体不能由手填的计划或观测自证。允许本地原片或可定位的采集回执。
    sources = [p for p in paths if p not in (plan, records)]
    media = {r['media'] for r in review['results'] if r['id'] in ids}
    clips = {motion_source(ref, sources, require_complete=not force) for ref in media}
    if previous and (previous['status'] != 'PASS' or previous['binding'] != binding(state, row['id'], previous.get('inputs'))):
        used = {clip for r in state['history'] if r['id'] == row['id'] for clip in r.get('motionSources', [])}
        require(clips - used, '返修需新原片或新采集标识，不可复用旧记录')
    return dict(motionPlan=str(plan), motionRecords=str(records), motionSources=sorted(clips), motionIds=ids)


def media(path, audio=False):
    with path.open('rb') as stream:
        header = stream.read(32)
    if header[4:8] == b'ftyp' or header.startswith(b'\x1aE\xdf\xa3'):
        return True
    if audio:
        return header.startswith((b'OggS', b'fLaC', b'ID3', b'\xff\xfb')) or header[8:12] == b'WAVE'
    return header.startswith((b'\x89PNG\r\n\x1a\n', b'GIF8', b'\xff\xd8\xff', b'BM')) or header[8:12] == b'WEBP'


def texture_receipt(row, paths, folder):
    name = row.get('textureReview')
    require(isinstance(name, str) and (folder / name).resolve() in paths,
            '须在 evidence 中附独立子代理的 textureReview 回执，见 references/texture-review.md')
    receipt = (folder / name).resolve()
    data = json.loads(receipt.read_bytes())
    require(isinstance(data, dict) and data.get('method') == 'subagent', '须新建 subagent 盲审，禁止继承上下文')
    require(isinstance(data.get('reviewer'), str) and data['reviewer'].strip(), '须注明 reviewer 实际标识')
    return dict(textureReview=str(receipt), textureReviewer=data['reviewer'].strip().casefold()), data


def texture_links(item, inputs):
    local = item.get('inputs', [])
    refs = item.get('references', [])
    require(isinstance(local, list) and all(isinstance(k, str) and k in inputs for k in local),
            '逐件 inputs 须同时列入本行 inputs')
    require(isinstance(refs, list) and all(isinstance(p, str) and p.strip() for p in refs),
            '逐件 references 须列对照附件路径')
    return local, refs


def texture_context(state, item, common, inputs, proof, folder, shared_refs):
    """未分件的输入共同生效；组合中作为输入的另一张交付图也须按版本绑定。"""
    asset = item['asset']
    local, refs = texture_links(item, inputs)
    paths = texture_inputs(state, {asset, *common, *local})
    prompt = state['prompt']
    if 'texturePrompts' in state:
        prompt = '\n'.join(text for text, scope in state['texturePrompts'] if not scope or paths.intersection(scope)).strip()
    context = [state['generation'], state['invalidations'].get('risk.texture', 0), prompt,
               state['rules']['textureReview'], {k: state['files'].get(k) for k in paths if k != asset}]
    # 保持无附加依赖的旧版签名格式。引用必须同时绑定路径和当次内容。
    for field in ('nativeInputs', 'trial'):
        versions = {k: h for k, h in (state.get(field) or {}).items() if k in paths}
        if versions:
            context.append([field, versions])
    if shared_refs:
        context.append(shared_refs)
    for name in refs:
        path = str(evidence_path(name, folder, state))
        require(path in proof, '须附本件参照：' + name)
        context.append([name, proof[path]])
    return token(context)


def texture_recheck(state, items, covered, common):
    """后续缺证或换人不得清除原件退回；修后仍须覆盖当初的组合与对照。"""
    for old in reversed(state['history']):
        if old['id'] != 'risk.texture':
            continue
        if old['status'] == 'PASS':
            break
        for asset in old.get('unloadedTextures', ()):
            require(asset in covered and all(i.get('loaded') is True for i in items if i['asset'] == asset),
                    '原图未加载，恢复后须明确 loaded:true：' + asset)
        for failed in old.get('textureRejected', ()):
            asset = failed['asset']
            if asset in state['reassigned'].get('risk.texture', ()):
                continue
            require(asset in covered and set(failed.get('common', ())) <= common and any(i['asset'] == asset and
                    set(failed['inputs']) <= set(i.get('inputs', ())) and
                    set(failed['references']) <= set(i.get('references', ())) for i in items),
                    '须按原退回条件复审：' + asset)
            require(any(state['files'].get(k) and state['files'][k] != h for k, h in failed['versions'].items()),
                    '退回作品或组合未修正，不可只换评委：' + asset)


def texture_outcome(state, row, paths, proof, folder):
    """核对盲审回执结构和对应版本；真实委派、原话和画面仍须对照会话。"""
    fields, data = texture_receipt(row, paths, folder)
    passing = row['status'] == 'PASS'
    reviewer = fields['textureReviewer']
    authors = row.get('authors')
    items = data.get('items')
    if isinstance(items, list):
        unloaded = [i for i in items if isinstance(i, dict) and i.get('loaded', True) is not True]
        if unloaded:
            fields['unloadedTextures'] = sorted({i['asset'] for i in unloaded if isinstance(i.get('asset'), str)})
            if row['status'] != 'FAIL':
                require(row['status'] == 'BLOCKED' and row.get('textureBlock', 'image') == 'image',
                        '图片未加载，须记 BLOCKED，恢复取图后再审')
                fields['textureBlock'] = 'image'
    # 缺证也可登记退回并保留评委名，但不能给不独立或缺证的结果签发复用凭据。
    try:
        require(isinstance(authors, list) and authors and all(isinstance(a, str) and a.strip() for a in authors),
                '须注明 authors 的实际标识')
        require(reviewer not in {'lead', 'main', 'self', *(a.strip().casefold() for a in authors)}, '作者不能自审纹理')
        require(not any(r.get('textureReviewer') == reviewer for r in state['history']), '复审须新建独立子代理')
        require(isinstance(items, list) and items, '缺少逐件盲审结果 items')
    except ValueError:
        if passing:
            raise
        return fields
    targets = set(state['risks'].get('risk.texture', []))
    inputs = row.get('inputs', [])
    require(isinstance(inputs, list), 'inputs 须为工程路径列表')
    # 未派审的等待记录没有新结论；已有退回、缺图和实际派审仍以最近一轮为准。
    previous = next((r for r in reversed(state['history']) if r['id'] == row['id'] and
                     (r.get('textureBlock') != 'dependency' or 'textureReview' in r)), {})
    signed, covered = {}, set()
    assigned = {k for i in items if isinstance(i, dict) and isinstance(i.get('inputs'), list)
                for k in i['inputs'] if isinstance(k, str)}
    common = set(inputs or state['files']) - targets - assigned
    # 旧回执只在 evidence 列对照图，无法分件归属时共同绑定，不能改图后沿用旧判断。
    linked = set()
    for item in items:
        if isinstance(item, dict):
            refs = item.get('references', [])
            names = [item.get('view'), *(refs if isinstance(refs, list) else [])]
            linked.update(str(evidence_path(p, folder, state)) for p in names if isinstance(p, str) and p)
    shared_refs = {proof_key(state, p): h for p, h in proof.items() if p not in linked and media(Path(p))}

    def validate_item(item):
        require(isinstance(item, dict) and all(isinstance(item.get(k), str) and item[k].strip()
                for k in ('asset', 'sha256', 'view', 'blind', 'reference')), '每件须有版本、匿名视图、首读原答和画风依据')
        asset = item['asset']
        require(item.get('loaded', True) is True, '图片未加载：' + asset)
        require((asset in targets or asset in inputs) and state['files'].get(asset) == item['sha256'],
                '盲审与本版纹理不符：' + asset)
        view = evidence_path(item['view'], folder, state)
        require(str(view) in proof and media(view), '须附实际盲审画面：' + item['view'])
        for key in ('identity', 'material', 'style'):
            finding = item.get(key)
            require(isinstance(finding, dict) and finding.get('verdict') == 'PASS' and
                    isinstance(finding.get('reason'), str) and finding['reason'].strip(),
                    f'{asset} 的 {key} 缺证或未通过，不能以其他项抵消')
        # 同一文件可包含多件或多个状态；原样保留未受影响项的原评委和原答。
        signed_item = {k: v for k, v in item.items() if k != 'reuse'}
        view_key = proof_key(state, str(view))
        if not Path(view_key).is_absolute():
            signed_item['view'] = view_key
        context = texture_context(state, item, common, inputs, proof, folder, shared_refs)
        stamp = token([context, signed_item, proof[str(view)]])
        if 'reuse' in item:
            require(item['reuse'] and previous.get('textureSigned', {}).get(stamp) == item['reuse'] and
                    item['reuse'] not in {a.strip().casefold() for a in authors},
                    '仅可复用上版未变且已通过的逐件原答与画面')
        return asset, stamp

    rejected, failures = set(), []
    for item in items:
        try:
            asset, stamp = validate_item(item)
        except ValueError:
            if passing:
                raise
            if isinstance(item, dict) and isinstance(item.get('asset'), str):
                asset = item['asset']
                rejected.add(asset)
                failed = any(isinstance(item.get(k), dict) and item[k].get('verdict') == 'FAIL'
                             for k in ('identity', 'material', 'style'))
                if failed and asset in targets and item.get('loaded', True) is True:
                    require(row['status'] == 'FAIL', '实际退回须记 FAIL')
                    local, refs = texture_links(item, inputs)
                    shared = sorted(common) if inputs else []
                    versions = {k: state['files'].get(k) for k in texture_inputs(state, {asset, *local, *shared})}
                    failures.append(dict(asset=asset, versions=versions, inputs=local, common=shared, references=refs))
            continue
        signed[stamp] = (asset, item.get('reuse', reviewer))
        covered.add(asset)
    # 同一文件只要有一个视图失败，就不能靠复用其他视图跳过它。
    signed = {stamp: name for stamp, (asset, name) in signed.items() if asset not in rejected}
    require('unloadedTextures' not in fields or row['status'] == 'BLOCKED' or failures,
            '图片未加载须记 BLOCKED；仅实际退回项记 FAIL')
    if failures:
        fields['textureRejected'] = failures
    if passing:
        require(reviewer in signed.values(), '须附本次新评委的实际复审结果')
        require(targets <= covered, '盲审漏项：' + '、'.join(sorted(targets - covered)))
        texture_recheck(state, items, covered, common)
        # 部分图片没加载的评委只可为旧轮中成功并完整复用的签名作证。
        partial = {r['textureReviewer'] for r in state['history'] if r.get('unloadedTextures') and r.get('textureReviewer')}
        if partial:
            fields['reusedAfterBlock'] = sorted(partial.intersection(signed.values()))
    return dict(**fields, authors=authors, textureSigned=signed)


def outcome(state, row, proof, folder):
    key = row['id']
    require(key != 'risk.client', '请先确认 ingame 或凭独立证据纠正客户端风险')
    paths = independent(state, proof, folder)
    for field in ('expected', 'observed'):
        require(isinstance(row.get(field), str) and row[field].strip(), '风险项须注明 expected 和 observed')
    previous = next((r for r in reversed(state['history']) if r['id'] == key), None)
    if previous and (previous['status'] != 'PASS' or previous.get('binding') != recorded_binding(state, previous)):
        require(any(proof[str(p)] not in previous['evidence'].values() for p in paths),
                '需补充本次受影响部分的独立验证记录，不能仅重复旧证据')
    if key in ('risk.visual', 'risk.audio'):
        ref = row.get('mediaId')
        require(any(media(Path(p), audio=key == 'risk.audio') for p in proof) or isinstance(ref, str) and ref.strip() and
                any(ref.encode() in p.read_bytes() and p.read_bytes().strip() != ref.encode() for p in paths),
                '须提供实际媒体或含可追溯 mediaId 的采集回执')
    result = {k: row[k] for k in ('expected', 'observed', 'mediaId') if k in row}
    if key in MOTION:
        result.update(motion_outcome(state, row, paths, folder, previous))
    if key == 'risk.texture':
        result.update(texture_outcome(state, row, paths, proof, folder))
    return result


def ingame_record(state, row, proof, folder):
    require(row['status'] != 'N/A', '已指定游戏实测，缺证据请记 BLOCKED')
    if row['status'] != 'PASS':
        if row['id'] == 'ingame.run' and 'runId' in row:
            require(isinstance(row['runId'], str) and row['runId'].strip(), '执行标识 runId 不能为空')
            return dict(runId=row['runId'].strip())
        return {}
    if row['id'] == 'ingame.prepare':
        mode = row.get('mode')
        require(mode in ('project', 'inline'), '可复用入口填 mode=project，一次性填 inline 并说明依据')
        if mode == 'inline':
            require(any(usable_artifact(Path(p)) for p in proof), '一次性检查需提供实际内联步骤或预检记录')
            return dict(mode=mode)
        entry = row.get('entry')
        root = Path(state['root'])
        require(isinstance(entry, str) and not Path(entry).is_absolute(), 'entry 须为工程相对路径')
        logical = (root / entry).resolve()
        require(root in logical.parents, '需工程内有效回归入口')
        key = logical.relative_to(root).as_posix()
        path = file_path(state, key)
        require(not key.startswith('@library/') and path.is_file() and usable_artifact(path, entry=True), '需工程内有效回归入口，不能仅给说明或空文件')
        proof[str(path)] = digest(path)
        return dict(mode=mode, entry=key)

    prep = report(state)['checks']['ingame.prepare']
    require(prep.get('status') == 'PASS', '启动或复用前先单独记录本版 ingame.prepare')
    run_id = row.get('runId')
    require(isinstance(run_id, str) and run_id.strip(), '请填本次可追溯的执行标识 runId')
    run_id = run_id.strip()
    old = [r for r in state['history'] if r['id'] == 'ingame.run' and r['status'] != 'N/A']
    require(all(r.get('runId') != run_id for r in old), '返修后需新执行标识，不能沿用旧 runId')
    used = set(prep['evidence'].values())
    for run in old:
        used.update(run['evidence'].values())
    paths = independent(state, proof, folder)
    require(any(proof[str(path)] not in used and usable_artifact(path) for path in paths),
            '需本次独立运行证据，不能只给说明、准备材料或旧回执')
    return dict(runId=run_id)


def permission_block(state, row, proof, folder):
    """An optional, evidence-bound stop reason; never discharges a check."""
    block = row['permissionBlock']
    require(row['status'] in ('BLOCKED', 'FAIL') and isinstance(block, dict) and
            all(isinstance(block.get(k), str) and block[k].strip()
                for k in ('permission', 'noAlternative', 'evidence')),
            '仅确认缺权且无其他路径的受阻或失败项可填 permissionBlock：permission、noAlternative、evidence')
    permission = block['permission'].strip()
    require(len(permission) <= 48 and not re.search(r'[\r\n`]|[\\/]|\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-', permission),
            'permission 只写简短权限名称，不含路径、编号或日志')
    path = (folder / block['evidence']).resolve()
    require(str(path) in proof, '缺权依据须同时列入本项 evidence')
    independent(state, {str(path): proof[str(path)]}, folder)
    # Require affirmative evidence, rather than inferring denial from a failed
    # launch or from a missing boolean in an incomplete preflight response.
    require(path.stat().st_size <= 4 * 1024 * 1024, '请单独摘录相关授权字段及来源')
    try:
        data = json.loads(path.read_bytes())
    except (ValueError, RecursionError):
        data = None
    require(isinstance(data, dict), '请附授权回执或含来源的授权范围摘录（JSON）')
    receipt = data.get('receipt', data)
    if isinstance(receipt, dict):
        receipt = receipt.get('state_after', receipt)
    require(isinstance(receipt, dict) and receipt.get('phase') != 'discover'
            and receipt.get('nextAction') != 'request_mod' and receipt.get('readyToRun') is not True,
            '请核实操作授权，单独提供授权依据')
    grant = receipt.get('permissions')
    denied = (receipt.get('status') == 'server_denied' and isinstance(grant, dict)
              and grant.get('serverAuthorized') is False and grant.get('status') == 'denied')
    scoped = (receipt.get('permission') == permission and receipt.get('granted') is False
              and 'status' not in receipt and all(isinstance(receipt.get(k), str) and receipt[k].strip()
                                                  for k in ('source', 'scope')))
    require(denied or scoped, '需服务端拒绝回执或对应权限的来源、实际授权范围和未授权结论')
    return dict(permission=permission, noAlternative=block['noAlternative'].strip(), evidence=proof_key(state, str(path)))


def record(state, data, folder, source=None):
    require(data['revision'] == state['revision'], '版本已变，请读 status，复核差异和失效项')
    require(isinstance(data['results'], list) and data['results'], '缺少逐项结果')
    seen = set()
    if any(r['id'] == 'ingame.prepare' for r in data['results']):
        require(not any(r['id'] == 'ingame.run' and r['status'] == 'PASS' for r in data['results']),
                '启动或复用前先单独记录本版 ingame.prepare')
    for row in data['results']:
        key, status = row['id'], row['status']
        require(key in state['checks'] and key not in seen, '未知或重复检查项：' + key)
        seen.add(key)
        require(status in STATES and isinstance(row['note'], str) and row['note'].strip(), '需有效状态和实测结论或原因')
        proof = evidence(row.get('evidence', []), folder, state)
        require(str(folder / 'review.json') not in proof, '审查台账不能自证')
        require(not source or str(source.resolve()) not in proof, '结果输入不能自证')
        if status == 'PASS':
            require(key not in state['foreignFailures'], '有历史失败路径未复核：请逐件举证纠偏或联合验收原问题')
            require(proof and any(usable_artifact(Path(p), report=True) for p in proof), '通过须提供非空证据文件')
        if status == 'N/A':
            require(not key.startswith(('core.', 'risk.', 'extra.')) and proof, '核心和风险项不可豁免；不适用须提供范围依据文件')
            last = next((r for r in reversed(state['history']) if r['id'] == key), None)
            require(not last or last['status'] not in ('FAIL', 'BLOCKED'), '失败或受阻不能改签不适用')
        fields = ingame_record(state, row, proof, folder) if key.startswith('ingame.') else {}
        if 'textureBlock' in row:
            require(key == 'risk.texture' and status == 'BLOCKED' and row['textureBlock'] in ('image', 'dependency'),
                    'textureBlock 仅限纹理 BLOCKED 行，填 image 或 dependency')
            fields['textureBlock'] = row['textureBlock']
        if status == 'FAIL' and key in ('risk.visual', 'ingame.run'):
            # 允许已改图进入原条件复测；同图重签或只改台账不能解锁。
            fields['failedTextures'] = {k: state['files'].get(k) for k in state['risks'].get('risk.texture', ())}
        if 'permissionBlock' in row:
            fields['permissionBlock'] = permission_block(state, row, proof, folder)
        if key.startswith('risk.') and status == 'PASS':
            fields.update(outcome(state, row, proof, folder))
            if key in state['reassigned']:
                fields['reassigned'] = state['reassigned'][key]
        elif key == 'risk.texture':
            fields['textureTargets'] = state['risks'].get(key, [])
            if 'textureReview' in row:
                fields.update(texture_outcome(state, row, independent(state, proof, folder), proof, folder))
        if key.startswith('risk.'):
            fields['riskTargets'] = {k: state['files'].get(k) for k in state['risks'].get(key, ())}
            if status in ('FAIL', 'BLOCKED'):
                fields['ownedTargets'] = sorted(fields['riskTargets'].keys() & set(state['owned']))
        inputs = row.get('inputs')
        if inputs is not None:
            require(key != 'core.verify' and isinstance(inputs, list) and inputs and
                    all(isinstance(k, str) and k in state['files'] and k not in state['foreign'] for k in inputs),
                    'inputs 须列实际相关工程路径；整体差异复核不可缩限')
            fields['inputs'] = sorted(set(inputs))
        proof = {proof_key(state, path): sha for path, sha in proof.items()}
        if key == 'risk.texture' and inputs and status == 'PASS':
            fields['directTexture'] = True
        result = dict(id=key, status=status, note=row['note'], evidence=proof, **fields)
        result['binding'] = recorded_binding(state, result)
        if key == 'ingame.prepare' and status == 'PASS':
            previous = next((r for r in reversed(state['history']) if r['id'] == key), None)
            if previous and all(previous.get(k) == result.get(k) for k in ('status', 'mode', 'entry', 'inputs', 'evidence', 'binding')):
                continue  # 重复登记同一预检不能令已有实测作废。
        state['history'].append(dict(**result, revision=state['revision'], time=datetime.now(timezone.utc).isoformat()))


def report(state, *, candidate=False):
    latest = {r['id']: i for i, r in enumerate(state['history'])}
    checks, hashes = {}, {}
    for key, title in state['checks'].items():
        row = state['history'][latest[key]] if key in latest else {}
        status = row.get('status', 'PENDING')
        if row and (row.get('binding') != recorded_binding(state, row) or not intact(row['evidence'], hashes, state)
                    or status == 'PASS' and key in state['foreignFailures']):
            status = 'STALE'
        checks[key] = dict(title=title, **{**row, 'status': status})
    if 'ingame.run' in checks:
        prep, run = checks['ingame.prepare'], checks['ingame.run']
        if run['status'] in {'PASS', 'N/A'} and (prep['status'] != run['status'] or
                run['status'] == 'PASS' and latest['ingame.prepare'] > latest['ingame.run']):
            run['status'] = 'STALE'
    counts = Counter(c['status'] for c in checks.values())
    ready = bool(checks and not state['blocked'] and not state['missing'] and counts.keys() <= {'PASS', 'N/A'})
    return {**{k: state[k] for k in ('root','prompt','revision','scope','candidates','risks','corrected','guides','changed','missing','replacements',
                                     'work','joint','blocked','pending','needsAuthorization','protectedOverwrites','manifest','nativeInputs','allChanged','foreign',
                                     'foreignFailures','unassigned','affected','owned','managed')},
             'textureApproval': state.get('textureApproval', False),
             'pendingAssets': state.get('pendingAssets', {}),
             'runDirs': state.get('runDirs', []), 'candidateReady': ready, 'complete': ready and (candidate or not state['pending']),
            'counts': dict(counts), 'checks': checks}


def exclusive(folder):
    # 进程退出自动释放，保留同一锁文件，避免删除另一进程已取得的锁。
    return mutex(folder / 'review.lock')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['list','init','sync','record','status','gate'])
    parser.add_argument('--category', default='')
    parser.add_argument('--check', action='append', default=[], help='选择实际适用的专项 ID，可重复')
    parser.add_argument('--correct', nargs=3, action='append', default=[], metavar=('TARGET','WHY','PROOF'), help='凭独立依据纠正误判项或已选领域')
    parser.add_argument('--invalidate-check', action='append', default=[], help='局部环境或输入改变，指定检查项失效')
    parser.add_argument('--revision', help='轻量记录使用本次 revision')
    parser.add_argument('--note', help='core.verify 的验证方法和结果')
    parser.add_argument('--evidence', action='append', default=[], help='core.verify 的证据，可重复')
    parser.add_argument('--stage', choices=['acceptance'], default='acceptance')
    parser.add_argument('--root', type=Path)
    parser.add_argument('--workspace', type=Path, help='DSH 交付检查：核对台账工程归属')
    parser.add_argument('--state', type=Path, help='独立任务目录，必须在工程外')
    parser.add_argument('--prompt', default='')
    parser.add_argument('--texture-scope', action='append', default=[], metavar='PATH',
                        help='sync 追加局部要求时列全受影响的纹理逻辑路径，可重复；省略按全局处理')
    parser.add_argument('--file', action='append', default=[], help='工程相对路径，追加跟踪原有或生成的交付物')
    parser.add_argument('--work-order', help='绑定资产工作单，绑定后不可切换')
    parser.add_argument('--joint', action='store_true', help='联合验收，纳入其他工作单的正式变化，不能缩回')
    parser.add_argument('--candidate', action='store_true', help='仅供 gate 核对提交前候选版本；实际交付使用普通 gate')
    parser.add_argument('--run-dir', action='append', default=[], help='已核实的游戏工作目录（工程相对路径），仅略过已知运行产物')
    parser.add_argument('--replace-file', action='append', nargs=3, default=[], metavar=('OLD','NEW','REASON'), help='留痕替换已更名的交付物')
    parser.add_argument('--add', action='append', default=[], help='自定义项 name=验收要求')
    parser.add_argument('--invalidate', action='store_true', help='外部环境或未落盘动作变化后强制作废')
    parser.add_argument('--input', type=Path, help='逐项记录 JSON；省略从 stdin 读取')
    args = parser.parse_args(argv)
    require(not args.texture_scope or args.action == 'sync' and args.prompt.strip(),
            '--texture-scope 仅用于 sync --prompt 追加局部要求')
    require(not args.candidate or args.action == 'gate', '仅提交前 gate 可用 --candidate')
    require(args.action in ('init', 'sync') or args.work_order is None and not args.joint, '绑定工作单和联合验收用 init 或 sync')
    catalog = load_catalog()
    groups = categories(args.category, catalog)
    if args.action == 'list':
        rows = checklist(catalog, groups) if groups else {'core.verify': catalog['core']['checks']['verify']}
        guides = {g: [] for g in ['core', *groups]}
        include_related(guides)
        return {'categories': sorted(catalog), 'checks': rows,
                'guides': {g: catalog[g]['guide'] for g in guides}}, 0
    require(not (args.revision or args.note or args.evidence) or args.action == 'record' and
            args.revision and args.note and args.evidence and not args.input, '轻量 record 需同时指定 --revision --note --evidence，不与 --input 混用')
    require(args.action == 'sync' or not (args.correct or args.invalidate_check), '纠偏与局部失效用 sync')
    require(args.action in ('init', 'sync') or not args.check, '追加检查用 sync')
    require(args.state, '必须指定 --state')
    folder = args.state.resolve()
    path = folder / 'review.json'
    if args.action == 'init':
        require(args.root and args.prompt.strip(), 'init 必须指定 --root 和 --prompt')
        root = args.root.resolve()
        require(root not in folder.parents and root != folder, '任务目录必须在工程外')
        require(not path.exists(), '不得覆盖既有审查，请使用 sync')
        folder.mkdir(parents=True, exist_ok=True)
    else:
        require(path.is_file(), '请先 init')
        require(not args.root, '不能更换工程')
    with exclusive(folder):
        def update():
            if args.action == 'init':
                require(not path.exists(), '任务已存在')
                root = args.root.resolve()
                state = dict(root=str(root), prompt='', scope={'core':['必审']},
                             tracked=[], extra={}, checks={}, generation=0, history=[], replacements=[], selected=[])
            else:
                state = json.loads(path.read_text(encoding='utf8'))
                require(state.pop('checksum', None) == token(state), '台账内容异常，请核对原始记录')
                root = Path(state['root'])
                if args.workspace:
                    workspace = args.workspace.resolve()
                    require(root.resolve() == workspace or workspace in root.resolve().parents, '台账不属于当前工作区')
            if 'selected' not in state:
                # Legacy ledgers: keep confirmations, explicit commitments and recorded
                # obligations. Unconfirmed keyword hits remain advisory.
                manual = {g for g, why in state['scope'].items() if '手动补充' in why}
                state['selected'] = sorted(set(checklist(catalog, manual)) | {r['id'] for r in state['history']})
                if any(k.startswith('ingame.') for k in state['selected']):
                    state['selected'].extend(['ingame.prepare', 'ingame.run'])
            state.setdefault('corrections', [])
            state.setdefault('invalidations', {})
            if args.work_order is not None:
                order = args.work_order.strip()
                require(order and state.get('work') in (None, order), '需有效的工作单，不能切换已绑定的工作单')
                state['work'] = order
            state['joint'] = state.get('joint', False) or args.joint
            if args.action in ('init', 'sync'):
                for name in args.run_dir:
                    game_dir = (root / name).resolve()
                    require(not Path(name).is_absolute() and root in game_dir.parents and
                            not SOURCE_DIRS.intersection(game_dir.relative_to(root).parts) and
                            (not game_dir.exists() or game_dir.is_dir()), '运行目录须为工程内的非源码相对目录')
                    key = game_dir.relative_to(root).as_posix()
                    if key not in state.setdefault('runDirs', []):
                        state['runDirs'].append(key)
                if args.action == 'init':
                    state['startedAt'] = time.time()
                    state['baseline'] = snapshot(root, [], state.get('runDirs', []))
                    state['sources'] = {k: info for k in state['baseline'] if (info := source_index(root / k))}
                if args.prompt.strip():
                    # 完整委托仍绑定整行和全部其他检查。只有显式限定的追加项才分件适用。
                    if args.texture_scope or 'texturePrompts' in state:
                        if args.texture_scope:
                            require(not re.search(r'全局|全套|全部|所有|每[件张个种]|统统|一律|都(?:改|换|要)|'
                                                  r'\b(?:all|every|each|entire|global(?:ly)?)\b', args.prompt, re.I),
                                    '含全局范围的要求不可用 --texture-scope 缩限，请拆分局部和全局要求')
                        parts = state.setdefault('texturePrompts', [[state['prompt'], []]])
                        parts.append([args.prompt, sorted(set(args.texture_scope))])
                    state['prompt'] = (state['prompt'] + '\n' + args.prompt).strip()
                state['generation'] += int(args.invalidate)
                require('risk' not in groups, '风险按实际结果选择，用 --check risk.…')
                additions = set(checklist(catalog, groups)) | set(args.check)
                require(additions <= checklist(catalog, catalog).keys(), '未知检查项')
                if any(k.startswith(('client.', 'ingame.')) for k in additions):
                    additions.update(('ingame.prepare', 'ingame.run'))
                state['selected'] = sorted(set(state['selected']) | additions)
                for key in [*args.invalidate_check, *sorted(additions)]:
                    if key in args.invalidate_check:
                        require(key in state['checks'], '未找到局部失效项：' + key)
                    elif not any(key in c['basis'] for c in state['corrections']):
                        continue
                    state['invalidations'][key] = state['invalidations'].get(key, 0) + 1
                for old, new, reason in args.replace_file:
                    old_path = (root / old).resolve()
                    key = old_path.relative_to(root).as_posix()
                    require(key in state['tracked'] and reason.strip(), '仅替换已移走的跟踪文件并注明原因')
                    state['tracked'].remove(key)
                    state['replacements'].append(dict(old=key, new=new, reason=reason, revision=state['revision']))
                    args.file.append(new)
                for f in args.file:
                    item = (root / f).resolve()
                    require(root in item.parents, '需工程内已有产物：' + f)
                    state['tracked'] = sorted(set(state['tracked']) | {item.relative_to(root).as_posix()})
                for entry in args.add:
                    name, _, title = entry.partition('=')
                    require(re.fullmatch('[a-z][a-z0-9_]*',name) and title.strip() and 'extra.'+name not in state['extra'], '自定义项须唯一 name=要求')
                    state['extra']['extra.' + name] = title
            else:
                require(not (args.prompt or args.category or args.file or args.run_dir or args.replace_file or args.add or args.invalidate), '增补范围用 sync')
            refresh(state, catalog, args.correct, folder, args.action == 'init')
            require(set(args.texture_scope) <= set(state['risks'].get('risk.texture', ())),
                    '--texture-scope 须为本轮 risk.texture 内的完整逻辑路径；漏检先用 --file')
            for old, _, _ in args.replace_file:
                key = (root / old).resolve().relative_to(root).as_posix()
                require(not file_path(state, key).exists(), '仅替换已移走的跟踪文件并注明原因')
            for f in args.file:
                key = (root / f).resolve().relative_to(root).as_posix()
                require(state['files'].get(key), '需工程内已有产物：' + f)
            if args.action == 'record':
                if args.note:
                    data = dict(revision=args.revision, results=[dict(id='core.verify', status='PASS', note=args.note, evidence=args.evidence)])
                else:
                    data = json.loads(args.input.read_text(encoding='utf8') if args.input else sys.stdin.buffer.read().decode('utf8'))
                record(state, data, folder, args.input)
            output = report(state, candidate=args.candidate)
            # Derived scan data belongs to the current invocation only.
            for k in ('files', 'rules', 'titles', 'physical', 'library', 'proofKeys', 'reassigned', 'artInputs'):
                state.pop(k)
            temp = folder / 'review.tmp'
            state['checksum'] = token(state)
            temp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding='utf8')
            temp.replace(path)
            return output, int(args.action == 'gate' and not output['complete'])
        return update()


if __name__ == '__main__':
    try:
        value, code = main()
        print(json.dumps(value, ensure_ascii=False, indent=2))
        sys.exit(code)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print('审查未通过：' + str(exc), file=sys.stderr)
        sys.exit(2)
