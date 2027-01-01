"""将本轮选项、历史失败和逐件纠偏合成为当前不可遗漏的检查。"""
from datetime import datetime, timezone
import json
from pathlib import Path
import re

from . import require
from .evidence import evidence, independent, intact
from .rules import binding, checklist, rule_bindings, selected_guides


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


def obligations(state):
    """历史失败即使不再命中检测器也须核销；仅未实际失败的客户端决策允许重判。"""
    latest = {r['id']: r for r in state['history']}
    unresolved = {k for k, row in latest.items() if row['status'] in ('FAIL', 'BLOCKED')}
    selected = {'core.verify', *state['extra'], *state['selected'], *state['risks'], *unresolved}
    reassessed = {key for key, row in latest.items() if row.get('reassigned')}
    decision = latest.get('risk.client', {})
    if decision.get('status') == 'BLOCKED' and not any(
            r['id'] == 'risk.client' and r['status'] == 'FAIL' for r in state['history']):
        unresolved.discard('risk.client')
    return selected, unresolved, reassessed, decision


def register_corrections(state, folder, corrections, selected, unresolved, failures, failed_textures, decision):
    risks, changed = state['risks'], state['changed']
    for target, reason, filename in corrections:
        key, _, name = target.partition(':')
        if name and key in failures and name in state['foreign']:
            claim = foreign_claim(state, failures, key, name)
            require(claim and reason.strip(), '不能通过纠偏丢弃失败或受阻结论：需核实历史版本、归属及影响')
            proof = evidence([filename], folder, state)
            paths = independent(state, proof)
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
        paths = independent(state, proof)
        if target == 'risk.client' and decision.get('status') == 'BLOCKED':
            require(not set(proof.values()).intersection(decision['evidence'].values()), '需补充本次等效覆盖的独立证据')
        refs = {texture} if texture else {Path(k).name for k in risks.get(target, changed)} | {target}
        require(any(any(ref.encode() in line and line.strip() != ref.encode() for ref in refs)
                    for p in paths for line in p.read_bytes().splitlines()),
                '纠偏证据须可定位：附含改动文件名或目标项标识的差异、引用、策略或测试记录')
        state['corrections'].append(dict(target=target, reason=reason, evidence=proof, texture=texture,
                                         basis={k: binding(state, k) for k in keys},
                                         time=datetime.now(timezone.utc).isoformat()))


def valid_corrections(state, selected, failures, failed_textures, decision):
    """先按未裁剪的风险核实全部依据，再成组应用；顺序不能影响其他项的版本绑定。"""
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
    return corrected, excluded, reassigned


def reconcile(state, catalog, prior_risks, corrections, folder, *, skill_root, read_rule):
    selected, unresolved, reassessed, decision = obligations(state)
    risks = state['risks']
    state['titles'] = {**checklist(catalog, catalog), **state['extra']}
    for key in selected:
        require(key in state['titles'], '历史检查项缺失，需迁移：' + key)
    state['rules'] = rule_bindings(catalog, selected | reassessed, root=skill_root, read=read_rule)
    failures = active_failures(state, prior_risks)
    failed_textures = {name for _, row, targets in failures.get('risk.texture', ())
                       for name in (targets or row.get('textureTargets', ()))}
    register_corrections(state, folder, corrections, selected, unresolved, failures, failed_textures, decision)
    corrected, excluded, reassigned = valid_corrections(state, selected, failures, failed_textures, decision)
    if excluded:
        risks['risk.texture'] = [k for k in risks['risk.texture'] if k not in excluded]
        state['iconTargets'] = [k for k in state['iconTargets'] if k not in excluded]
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
    checks = {k: state['titles'][k] for k in sorted(selected)}
    scope = {k.partition('.')[0]: ['已确认'] for k in checks}
    guides = selected_guides(catalog, scope, selected)
    state.update(scope=scope, checks=checks, corrected=sorted(corrected), guides=guides)
