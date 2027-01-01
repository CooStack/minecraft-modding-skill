"""记录级校验和核销报告；校验完成后仅向历史追加结果。"""
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from . import MOTION, digest, file_path, motion, proof_key, require, texture
from .evidence import Check, evidence, intact, permission_block, usable_artifact, validate_media
from .rules import icon_targets, recorded_binding, texture_parts

STATES = {'PASS', 'FAIL', 'BLOCKED', 'N/A'}


def risk_fields(check: Check):
    state, row = check.state, check.row
    key = row['id']
    targets = {k: state['files'].get(k) for k in state['risks'].get(key, ())}
    fields = dict(riskTargets=targets)
    if row['status'] in ('FAIL', 'BLOCKED'):
        fields['ownedTargets'] = sorted(targets.keys() & set(state['owned']))
        return fields
    require(key != 'risk.client', '请先确认 ingame 或凭独立证据纠正客户端风险')
    paths = check.paths
    for field in ('expected', 'observed'):
        require(isinstance(row.get(field), str) and row[field].strip(), '风险项须注明 expected 和 observed')
    if check.needs_retest:
        require(any(check.proof[str(p)] not in check.previous['evidence'].values() for p in paths),
                '需补充本次受影响部分的独立验证记录，不能仅重复旧证据')
    fields.update({k: row[k] for k in ('expected', 'observed', 'mediaId') if k in row})
    if key in state['reassigned']:
        fields['reassigned'] = state['reassigned'][key]
    return fields


def current_status(state, row, hashes):
    """独立核对一行。准备记录和最终报告共用时效判定，启动时无需重读无关附件。"""
    if not row:
        return 'PENDING'
    if (row.get('binding') != recorded_binding(state, row) or not intact(row['evidence'], hashes, state)
            or row['status'] == 'PASS' and row['id'] in state['foreignFailures']):
        return 'STALE'
    if (row['id'] == 'risk.texture' and row['status'] == 'PASS' and 'textureParts' not in row and
            texture.part_gaps(state, texture_parts(state, row), skip=row)):
        return 'STALE'
    return row['status']


def ingame_record(check: Check):
    state, row, proof = check.state, check.row, check.proof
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

    prep = next((r for r in reversed(state['history']) if r['id'] == 'ingame.prepare'), None)
    require('ingame.prepare' in state['checks'] and current_status(state, prep, {}) == 'PASS',
            '启动或复用前先单独记录本版 ingame.prepare')
    run_id = row.get('runId')
    require(isinstance(run_id, str) and run_id.strip(), '请填本次可追溯的执行标识 runId')
    run_id = run_id.strip()
    old = [r for r in state['history'] if r['id'] == 'ingame.run' and r['status'] != 'N/A']
    require(all(r.get('runId') != run_id for r in old), '返修后需新执行标识，不能沿用旧 runId')
    used = set(prep['evidence'].values())
    for run in old:
        used.update(run['evidence'].values())
    require(any(proof[str(path)] not in used and usable_artifact(path) for path in check.paths),
            '需本次独立运行证据，不能只给说明、准备材料或旧回执')
    return dict(runId=run_id)


VALIDATORS = {
    'ingame.prepare': ingame_record,
    'ingame.run': ingame_record,
    'risk.visual': validate_media,
    'risk.audio': validate_media,
    'risk.texture': texture.validate,
    **{key: motion.validate for key in MOTION},
}


def validate(check: Check):
    state, row, proof = check.state, check.row, check.proof
    key, status = row['id'], row['status']
    if status == 'PASS':
        require(key not in state['foreignFailures'], '有历史失败路径未复核：请逐件举证纠偏或联合验收原问题')
        require(proof and any(usable_artifact(Path(p), report=True) for p in proof), '通过须提供非空证据文件')
    if status == 'N/A':
        require(not key.startswith(('core.', 'risk.', 'extra.')) and proof, '核心和风险项不可豁免；不适用须提供范围依据文件')
        require(not check.previous or check.previous['status'] not in ('FAIL', 'BLOCKED'), '失败或受阻不能改签不适用')
    if 'textureBlock' in row:
        require(key == 'risk.texture', 'textureBlock 仅限纹理 BLOCKED 行，填 image 或 dependency')
    fields = risk_fields(check) if key.startswith('risk.') else {}
    if key in VALIDATORS:
        fields.update(VALIDATORS[key](check))
    if status == 'FAIL' and key in ('risk.visual', 'ingame.run'):
        # 允许已改图进入原条件复测；同图重签或只改台账不能解锁。
        fields['failedTextures'] = {k: state['files'].get(k) for k in state['risks'].get('risk.texture', ())}
    if 'permissionBlock' in row:
        fields['permissionBlock'] = permission_block(check)
    inputs = row.get('inputs')
    if inputs is not None:
        require(key != 'core.verify' and isinstance(inputs, list) and inputs and
                all(isinstance(k, str) and k in state['files'] and k not in state['foreign'] for k in inputs),
                'inputs 须列实际相关工程路径；整体差异复核不可缩限')
        fields['inputs'] = sorted(set(inputs))
    logical = {proof_key(state, path): sha for path, sha in proof.items()}
    result = dict(id=key, status=status, note=row['note'], evidence=logical, **fields)
    result['binding'] = recorded_binding(state, result)
    return result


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
        require(not source or str(source.resolve()) not in proof, '结果输入不能自证')
        check = Check(state, row, folder, proof)
        result = validate(check)
        if key == 'ingame.prepare' and status == 'PASS':
            previous = check.previous
            if previous and all(previous.get(k) == result.get(k) for k in ('status', 'mode', 'entry', 'inputs', 'evidence', 'binding')):
                continue  # 重复登记同一预检不能令已有实测作废。
        state['history'].append(dict(**result, revision=state['revision'], time=datetime.now(timezone.utc).isoformat()))


def report(state, *, candidate=False):
    latest = {r['id']: i for i, r in enumerate(state['history'])}
    checks, hashes = {}, {}
    for key, title in state['checks'].items():
        row = state['history'][latest[key]] if key in latest else {}
        checks[key] = {'title': title, **row, 'status': current_status(state, row, hashes)}
    if 'ingame.run' in checks:
        prep, run = checks['ingame.prepare'], checks['ingame.run']
        if run['status'] in {'PASS', 'N/A'} and (prep['status'] != run['status'] or
                run['status'] == 'PASS' and latest['ingame.prepare'] > latest['ingame.run']):
            run['status'] = 'STALE'
    counts = Counter(c['status'] for c in checks.values())
    ready = bool(checks and not state['blocked'] and not state['missing'] and counts.keys() <= {'PASS', 'N/A'})
    reviewed = texture_parts(state, texture.last_review(state)) if 'risk.texture' in checks else ()
    return {**{k: state[k] for k in ('root','prompt','revision','scope','candidates','risks','corrected','guides','changed','missing','replacements',
                                     'work','joint','blocked','pending','needsAuthorization','protectedOverwrites','manifest','nativeInputs','allChanged','foreign',
                                     'foreignFailures','unassigned','affected','owned','managed')},
             'textureApproval': state.get('textureApproval', False),
             'pendingAssets': state.get('pendingAssets', {}), 'iconTargets': icon_targets(state, reviewed),
             'runDirs': state.get('runDirs', []), 'candidateReady': ready, 'complete': ready and (candidate or not state['pending']),
            'counts': dict(counts), 'checks': checks}
