"""Minecraft delivery review: local, evidence-backed checklist, not a quality oracle."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from collections import Counter
from contextlib import contextmanager
from datetime import datetime, timezone

if __package__:
    from .mc_review_detect import MOTION, detect, impacts, include_related, source_index
    from .mc_prompt_scope import motion_cues
    from .visual_evidence import check_review
else:
    from mc_review_detect import MOTION, detect, impacts, include_related, source_index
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


def snapshot(root, tracked, run_dirs=()):
    require(root.is_dir(), '找不到工程')
    files = {}
    game_dirs = {root / d for d in run_dirs}
    for base, dirs, names in os.walk(root, onerror=fail_scan):
        folder = Path(base)
        under_source = bool(SOURCE_DIRS.intersection(folder.relative_to(root).parts))
        module = not under_source and ('build.gradle' in names or 'build.gradle.kts' in names)
        game = folder != root and not under_source and (folder.name == 'run' or folder.parent.name == 'runs' or folder in game_dirs)
        dirs[:] = [d for d in dirs if d not in SKIP and not (folder / d).is_symlink()
                   and not (module and d == 'build') and not (game and d in RUN_OUTPUTS)
                   and not (folder == root and d in {'build', 'out', 'run', 'runs', 'target', 'dist'})]
        for name in names:
            if game and name in RUN_FILES:
                continue
            path = folder / name
            if not path.is_symlink() and path.is_file():
                files[path.relative_to(root).as_posix()] = digest(path)
    for key in tracked:
        path = root / key
        files[key] = digest(path) if path.is_file() else None
    return files


def binding(state, key, inputs=None):
    # Revision protects a write against racing changes. Reuse is a separate,
    # per-result decision: always include detected risk inputs and shared contracts.
    files = state['files']
    group = key.partition('.')[0]
    if inputs:
        paths = set(inputs) | set(state['risks'].get(key, []))
        if group == 'ingame':
            paths.update(state['risks'].get('risk.client', []))
        paths.update(k for k in files if Path(k).name in {
            'build.gradle', 'build.gradle.kts', 'gradle.properties', 'pom.xml', 'libs.versions.toml',
            'settings.gradle', 'settings.gradle.kts', 'fabric.mod.json', 'mods.toml', 'neoforge.mods.toml'})
        files = {k: files.get(k) for k in paths}
    return token([files, state['generation'], state['invalidations'].get(key, 0),
                  state['titles'].get(key), state['rules'].get('motion' if key in MOTION else group),
                  state['prompt'] if not inputs or key in MOTION else None])


def intact(proof, hashes):
    for path, expected in proof.items():
        if path not in hashes:
            hashes[path] = digest(Path(path)) if Path(path).is_file() else None
        if hashes[path] != expected:
            return False
    return True


def refresh(state, catalog, corrections=(), folder=None, initial=False):
    root = Path(state['root'])
    files = state['baseline'].copy() if initial and not state['tracked'] else snapshot(root, state['tracked'], state.get('runDirs', []))
    changed = {k for k in state['baseline'].keys() | files.keys() if state['baseline'].get(k) != files.get(k)}
    # sync 后确认了自定义目录，基线中的旧存档和日志没有被删，不能误报为交付变更。
    for run in state.get('runDirs', []):
        changed = {k for k in changed if not k.startswith(run + '/') or
                   k[len(run)+1:].split('/', 1)[0] not in RUN_OUTPUTS | RUN_FILES}
    changed.update(state['tracked'])
    selected_motion = bool(set(MOTION).intersection(state['selected']))
    candidates, risks = impacts(root, changed, state.get('sources', {}), state['tracked'],
                                motion=selected_motion or bool(motion_cues(state['prompt'])),
                                ingame=selected_motion or 'ingame.run' in state['selected'])
    for group, why in detect(state['prompt'], []).items():
        if group != 'core':
            candidates.setdefault(group, []).extend(why)
    state.update(files=files, candidates=candidates, risks=risks, changed=sorted(changed))
    titles = {**checklist(catalog, catalog), **state['extra']}
    state['titles'] = titles
    state['rules'] = {g: token([spec['guide'], digest(ROOT / spec['guide'].split('#')[0])])
                      for g, spec in catalog.items()}
    selected = {'core.verify', *state['extra'], *state['selected'], *risks}
    # A previously reported failure cannot disappear through a new classifier.
    latest = {r['id']: r for r in state['history']}
    unresolved = {k for k, row in latest.items() if row['status'] in ('FAIL', 'BLOCKED')}
    selected.update(unresolved)
    if selected.intersection(MOTION):
        state['rules']['motion'] = token([digest(ROOT / 'references' / name) for name in
                                        ('delivery-review.md', 'visual-evidence.md', 'animation-authoring.md')])
    # risk.client asks whether an actual run is needed. Only this decision
    # can be revisited with fresh scope evidence, never an actual failed run.
    decision = latest.get('risk.client', {})
    if decision.get('status') == 'BLOCKED' and not any(
            r['id'] == 'risk.client' and r['status'] == 'FAIL' for r in state['history']):
        unresolved.discard('risk.client')
    for key in selected:
        require(key in titles, '历史检查项缺失，需迁移：' + key)
    for target, reason, filename in corrections:
        keys = sorted(k for k in selected if k == target or k.startswith(target + '.'))
        require(keys and reason.strip() and target != 'risk' and not target.startswith(('core', 'extra', 'ingame.')),
                '需指明已选领域或误判项及纠正原因；不可移除核心、自定义或单个实测步骤')
        require(not unresolved.intersection(keys), '不能通过纠偏丢弃失败或受阻结论，请先核实并补验原问题')
        proof = evidence([filename], folder)
        paths = independent(state, proof, folder)
        if target == 'risk.client' and decision.get('status') == 'BLOCKED':
            require(not set(proof.values()).intersection(decision['evidence'].values()), '需补充本次等效覆盖的独立证据')
        refs = {Path(k).name for k in risks.get(target, changed)} | {target}
        require(any(any(ref.encode() in line and line.strip() != ref.encode() for ref in refs)
                    for p in paths for line in p.read_bytes().splitlines()),
                '纠偏证据须可定位：附含改动文件名或目标项标识的差异、引用、策略或测试记录')
        state['corrections'].append(dict(target=target, reason=reason, evidence=proof,
                                         basis={k: binding(state, k) for k in keys},
                                         time=datetime.now(timezone.utc).isoformat()))
    corrected, hashes = set(), {}
    for row in state['corrections']:
        if intact(row['evidence'], hashes):
            corrected.update(k for k, stamp in row['basis'].items() if k in selected and stamp == binding(state, k)
                             and (k != 'risk.client' or row['time'] > decision.get('time', '')))
    corrected -= unresolved
    selected -= corrected
    if 'ingame.run' in selected:
        selected.discard('risk.client')  # the two actual checks discharge this decision
    checks = {k: titles[k] for k in sorted(selected)}
    scope = {k.partition('.')[0]: ['已确认'] for k in checks}
    guides = {g: catalog[g]['guide'] for g in scope if g in catalog}
    if selected.intersection(MOTION):
        guides['motion'] = 'references/delivery-review.md#游戏内动作专项'
    state.update(scope=scope, checks=checks, corrected=sorted(corrected), guides=guides)
    fingerprint = token([files, state['generation'], state['prompt'], state['tracked'], state.get('runDirs', []), checks,
                         state['invalidations'], state['corrections'], {g: state['rules'][g] for g in guides}])
    if state.get('fingerprint') != fingerprint:
        state['revision'] = token([state.get('revision'), fingerprint])
        state['fingerprint'] = fingerprint
    state['missing'] = sorted(k for k in state['tracked'] if not files.get(k))


def evidence(paths, folder):
    require(isinstance(paths, list), 'evidence 必须是文件路径列表')
    result = {}
    for name in paths:
        path = (folder / name).resolve()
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


def motion_source(media, paths):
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
                                require(receipt.get('coverage') != 'incomplete', '原片采集回执覆盖不完整：' + media)
                                found = found or media
                        continue
                stream.seek(0)
                for line in stream:
                    if marker.search(line) and line.strip() != media.encode():
                        # 单路原始回执的明确缺口不能被观测表中的 complete 覆盖。
                        if line.count(b'mediaId') == 1:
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
    ids = review['motion_ids']
    require(ids and review['source'] == 'client', '须有实机 window=full 与 criticalOf 原帧记录')
    blocked = [r for r in review['results'] if r['id'] in ids and r['id'] in review['blocking_ids']]
    require(not blocked, '动作原帧未通过：' + '；'.join(
        f"{r['id']} {r['status']} {'，'.join(r['gaps'])}" for r in blocked[:5]))
    # 媒体不能由手填的计划或观测自证。允许本地原片或可定位的采集回执。
    sources = [p for p in paths if p not in (plan, records)]
    media = {r['media'] for r in review['results'] if r['id'] in ids}
    clips = {motion_source(ref, sources) for ref in media}
    if previous and (previous['status'] != 'PASS' or previous['binding'] != binding(state, row['id'], previous.get('inputs'))):
        used = {clip for r in state['history'] if r['id'] == row['id'] for clip in r.get('motionSources', [])}
        require(clips - used, '返修需新原片或新采集标识，不可复用旧记录')
    return dict(motionPlan=str(plan), motionRecords=str(records), motionSources=sorted(clips), motionIds=ids)


def outcome(state, row, proof, folder):
    key = row['id']
    require(key != 'risk.client', '请先确认 ingame 或凭独立证据纠正客户端风险')
    paths = independent(state, proof, folder)
    for field in ('expected', 'observed'):
        require(isinstance(row.get(field), str) and row[field].strip(), '风险项须注明 expected 和 observed')
    previous = next((r for r in reversed(state['history']) if r['id'] == key), None)
    if previous and (previous['status'] != 'PASS' or previous.get('binding') != binding(state, key, previous.get('inputs'))):
        require(any(proof[str(p)] not in previous['evidence'].values() for p in paths),
                '需补充本次受影响部分的独立验证记录，不能仅重复旧证据')
    if key in ('risk.visual', 'risk.audio'):
        def media(path):
            with path.open('rb') as stream:
                header = stream.read(32)
            common = header[4:8] == b'ftyp' or header.startswith(b'\x1aE\xdf\xa3')
            if key == 'risk.visual':
                return common or header.startswith((b'\x89PNG\r\n\x1a\n', b'GIF8', b'\xff\xd8\xff', b'BM')) or header[8:12] == b'WEBP'
            return common or header.startswith((b'OggS', b'fLaC', b'ID3', b'\xff\xfb')) or header[8:12] == b'WAVE'
        ref = row.get('mediaId')
        require(any(media(Path(p)) for p in proof) or isinstance(ref, str) and ref.strip() and
                any(ref.encode() in p.read_bytes() and p.read_bytes().strip() != ref.encode() for p in paths),
                '须提供实际媒体或含可追溯 mediaId 的采集回执')
    result = {k: row[k] for k in ('expected', 'observed', 'mediaId') if k in row}
    if key in MOTION:
        result.update(motion_outcome(state, row, paths, folder, previous))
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
        path = (root / entry).resolve()
        require(root in path.parents and path.is_file() and usable_artifact(path, entry=True), '需工程内有效回归入口，不能仅给说明或空文件')
        proof[str(path)] = digest(path)
        return dict(mode=mode, entry=path.relative_to(root).as_posix())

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
    return dict(permission=permission, noAlternative=block['noAlternative'].strip(), evidence=str(path))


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
        proof = evidence(row.get('evidence', []), folder)
        require(str(folder / 'review.json') not in proof, '审查台账不能自证')
        require(not source or str(source.resolve()) not in proof, '结果输入不能自证')
        if status == 'PASS':
            require(proof and any(usable_artifact(Path(p), report=True) for p in proof), '通过须提供非空证据文件')
        if status == 'N/A':
            require(not key.startswith(('core.', 'risk.', 'extra.')) and proof, '核心和风险项不可豁免；不适用须提供范围依据文件')
            last = next((r for r in reversed(state['history']) if r['id'] == key), None)
            require(not last or last['status'] not in ('FAIL', 'BLOCKED'), '失败或受阻不能改签不适用')
        fields = ingame_record(state, row, proof, folder) if key.startswith('ingame.') else {}
        if 'permissionBlock' in row:
            fields['permissionBlock'] = permission_block(state, row, proof, folder)
        if key.startswith('risk.') and status == 'PASS':
            fields.update(outcome(state, row, proof, folder))
        inputs = row.get('inputs')
        if inputs is not None:
            require(key != 'core.verify' and isinstance(inputs, list) and inputs and
                    all(isinstance(k, str) and k in state['files'] for k in inputs),
                    'inputs 须列实际相关工程路径；整体差异复核不可缩限')
            fields['inputs'] = sorted(set(inputs))
        state['history'].append(dict(id=key, status=status, note=row['note'], evidence=proof, **fields,
                                      binding=binding(state, key, inputs), revision=state['revision'], time=datetime.now(timezone.utc).isoformat()))


def report(state):
    latest = {r['id']: i for i, r in enumerate(state['history'])}
    checks, hashes = {}, {}
    for key, title in state['checks'].items():
        row = state['history'][latest[key]] if key in latest else {}
        status = row.get('status', 'PENDING')
        if row and (row.get('binding') != binding(state, key, row.get('inputs')) or not intact(row['evidence'], hashes)):
            status = 'STALE'
        checks[key] = dict(title=title, **{**row, 'status': status})
    if 'ingame.run' in checks:
        prep, run = checks['ingame.prepare'], checks['ingame.run']
        if run['status'] in {'PASS', 'N/A'} and (prep['status'] != run['status'] or
                run['status'] == 'PASS' and latest['ingame.prepare'] > latest['ingame.run']):
            run['status'] = 'STALE'
    counts = Counter(c['status'] for c in checks.values())
    ready = bool(checks and not state['missing'] and counts.keys() <= {'PASS', 'N/A'})
    return {**{k: state[k] for k in ('root','prompt','revision','scope','candidates','risks','corrected','guides','changed','missing','replacements')},
            'runDirs': state.get('runDirs', []), 'complete': ready, 'counts': dict(counts), 'checks': checks}


@contextmanager
def exclusive(folder):
    lock = folder / 'review.lock'
    lock.touch(exist_ok=False)
    try:
        yield
    finally:
        lock.unlink()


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
    parser.add_argument('--file', action='append', default=[], help='工程相对路径，追加跟踪原有或生成的交付物')
    parser.add_argument('--run-dir', action='append', default=[], help='已核实的游戏工作目录（工程相对路径），仅略过已知运行产物')
    parser.add_argument('--replace-file', action='append', nargs=3, default=[], metavar=('OLD','NEW','REASON'), help='留痕替换已更名的交付物')
    parser.add_argument('--add', action='append', default=[], help='自定义项 name=验收要求')
    parser.add_argument('--invalidate', action='store_true', help='外部环境或未落盘动作变化后强制作废')
    parser.add_argument('--input', type=Path, help='逐项记录 JSON；省略从 stdin 读取')
    args = parser.parse_args(argv)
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
                    state['baseline'] = snapshot(root, [], state.get('runDirs', []))
                    state['sources'] = {k: info for k in state['baseline'] if (info := source_index(root / k))}
                if args.prompt.strip():
                    state['prompt'] = (state['prompt'] + '\n' + args.prompt).strip()
                state['generation'] += int(args.invalidate)
                require('risk' not in groups, '风险按实际结果选择，用 --check risk.…')
                additions = set(checklist(catalog, groups)) | set(args.check)
                require(additions <= checklist(catalog, catalog).keys(), '未知检查项')
                if additions.intersection(MOTION):
                    additions.update(MOTION)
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
                    require(key in state['tracked'] and not old_path.exists() and reason.strip(), '仅替换已移走的跟踪文件并注明原因')
                    state['tracked'].remove(key)
                    state['replacements'].append(dict(old=key, new=new, reason=reason, revision=state['revision']))
                    args.file.append(new)
                for f in args.file:
                    item = (root / f).resolve()
                    require(item.is_file() and root in item.parents, '需工程内已有产物：' + f)
                    state['tracked'] = sorted(set(state['tracked']) | {item.relative_to(root).as_posix()})
                for entry in args.add:
                    name, _, title = entry.partition('=')
                    require(re.fullmatch('[a-z][a-z0-9_]*',name) and title.strip() and 'extra.'+name not in state['extra'], '自定义项须唯一 name=要求')
                    state['extra']['extra.' + name] = title
            else:
                require(not (args.prompt or args.category or args.file or args.run_dir or args.replace_file or args.add or args.invalidate), '增补范围用 sync')
            refresh(state, catalog, args.correct, folder, args.action == 'init')
            if args.action == 'record':
                if args.note:
                    data = dict(revision=args.revision, results=[dict(id='core.verify', status='PASS', note=args.note, evidence=args.evidence)])
                else:
                    data = json.loads(args.input.read_text(encoding='utf8') if args.input else sys.stdin.buffer.read().decode('utf8'))
                record(state, data, folder, args.input)
            output = report(state)
            # Derived scan data belongs to the current invocation only.
            for k in ('files', 'rules', 'titles'):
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
