"""绑定逐件盲读、参考和复核条件，按件保留未被返修影响的签名。"""
import json
from pathlib import Path
import re
from hashlib import sha256

from . import proof_key, require
from .evidence import Check, evidence_path, media
from .rules import texture_inputs, texture_parts, token


FINDINGS = ('identity', 'material', 'style')


def append_prompt(state, prompt, scope):
    """完整委托仍绑定整行和所有其他检查。只有显式限定的追加项才分件适用。"""
    if scope or 'texturePrompts' in state:
        if scope:
            require(not re.search(r'全局|全套|全部|所有|每[件张个种]|统统|一律|都(?:改|换|要)|'
                                  r'\b(?:all|every|each|entire|global(?:ly)?)\b', prompt, re.I),
                    '含全局范围的要求不可用 --texture-scope 缩限，请拆分局部和全局要求')
        parts = state.setdefault('texturePrompts', [[state['prompt'], []]])
        parts.append([prompt, sorted(set(scope))])
    state['prompt'] = (state['prompt'] + '\n' + prompt).strip()


def texture_receipt(check):
    receipt = check.attachment('textureReview', '须在 evidence 中附独立子代理的 textureReview 回执，见 references/texture-review.md')
    data = json.loads(receipt.read_bytes())
    require(isinstance(data, dict) and data.get('method') == 'subagent', '须新建 subagent 盲审，禁止继承上下文')
    require(isinstance(data.get('reviewer'), str) and data['reviewer'].strip(), '须注明 reviewer 实际标识')
    return dict(textureReview=str(receipt), textureReviewer=data['reviewer'].strip().casefold()), data


def declared_parts(items, assets):
    """把已声明的稳定状态与回执条目一起冻结。未分件的受审源也保留资产名。"""
    parts = {}
    for item in items:
        if (not isinstance(item, dict) or not isinstance(item.get('asset'), str) or
                assets is not None and item['asset'] not in assets):
            continue
        names = parts.setdefault(item['asset'], set())
        part = item.get('part')
        if isinstance(part, str) and part.strip():
            names.add(part)
    return {asset: sorted(names) for asset, names in parts.items()}


def recover_scopes(state):
    """旧行没有分件表。仅从摘要一致的原回执补记范围，不能凭后写的同名文件推断。"""
    for row in state['history']:
        if row['id'] != 'risk.texture' or 'textureParts' in row or not row.get('textureReview'):
            continue
        key = token([row['textureReview'], row['evidence']])
        if key in state.get('legacyTextureParts', {}):
            continue
        path = Path(row['textureReview'])
        expected = row['evidence'].get(str(path)) or row['evidence'].get(proof_key(state, str(path)))
        if not expected or not path.is_absolute():
            continue
        try:
            raw = path.read_bytes()
            if sha256(raw).hexdigest() != expected:
                continue
            data = json.loads(raw)
        except (OSError, ValueError, RecursionError):
            continue  # 旧附件已失效，原有的明确退回、缺图及证据失效记录仍独立生效。
        if isinstance(data, dict) and isinstance(data.get('items'), list):
            known = set(row.get('riskTargets', row.get('textureTargets', ()))) | set(row.get('inputs', ()))
            if row['status'] == 'PASS' and 'riskTargets' not in row and 'textureTargets' not in row:
                known = None  # 更早的已签发回执只在 items 列全受审资产。
            state.setdefault('legacyTextureParts', {})[key] = declared_parts(data['items'], known)


def part_gaps(state, current, *, skip=None):
    """上次完整签发及之后每轮仍在本件范围内的状态均须出现，不能用另一状态抵消。"""
    missing, retained = set(), set(current)
    for row in reversed(state['history']):
        if row['id'] != 'risk.texture' or row is skip:
            continue
        prior = texture_parts(state, row)
        for asset, names in prior.items():
            if asset in retained:
                missing.update(f'{asset}:{name}' for name in set(names) - set(current[asset]))
        if row['status'] == 'PASS':
            # 旧版 PASS 自身也可能漏项。沿用同件的已知范围，直到完整签发或本件退出范围。
            retained.intersection_update(prior)
            if 'textureParts' in row or not retained:
                break
    return sorted(missing)


def texture_links(item, inputs):
    local = item.get('inputs', [])
    require(isinstance(local, list) and all(isinstance(k, str) and k in inputs for k in local),
            '逐件 inputs 须同时列入本行 inputs')
    return local, item.get('references', [])


def reference_hashes(check, item):
    """新回执明确引用的固定参照必须可核实；缺证报障可不声明该附件。"""
    refs = item.get('references', [])
    require(isinstance(refs, list) and all(isinstance(p, str) and p.strip() for p in refs),
            '逐件 references 须列对照附件路径')
    hashes = {}
    for name in refs:
        path = str(evidence_path(name, check.folder, check.state))
        require(path in check.proof, '须在 evidence 附本件固定参照：' + name)
        hashes[name] = check.proof[path]
    return hashes


def texture_scores(item, registered):
    """只核对图标回执是否自洽；可见关系、辨识层级和复核结论由评委判断。"""
    if item.get('kind') != 'icon':
        require(not registered, '已登记图标须注明 kind:icon 并附 scores：' + item['asset'])
        return  # 非图标可有自己的评分方式
    scores = item.get('scores')
    require(isinstance(scores, dict) and scores.keys() == {'form', 'beauty', 'material', 'style'} and
            all(type(v) is int and 0 <= v <= 5 for v in scores.values()),
            '图标 scores 需 form、beauty、material、style 四项 0–5 整数')
    require(min(scores.values()) >= 3, '图标存在未通过项，不能凭均分放行')
    if 3 in scores.values() or 'recheck' in item:
        require(isinstance(item.get('recheck'), str) and item['recheck'].strip(),
                '图标 3 分或有分歧须在 recheck 写出争议部位、使用尺寸下的依据和复核结论')


def texture_context(check, item, common, shared_refs, hashes):
    """未分件的输入共同生效；组合中作为输入的另一张交付图也须按版本绑定。"""
    state, proof, folder = check.state, check.proof, check.folder
    asset = item['asset']
    local, refs = texture_links(item, check.row.get('inputs', []))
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
        context.append([name, hashes[name]])
    # 本版放大等观察图只绑定使用它的条目。修订后可换图，原退回参照仍由 texture_recheck 核对。
    details = item.get('detailViews', [])
    require(isinstance(details, list) and all(isinstance(n, str) and n.strip() for n in details),
            'detailViews 须为本版辅助画面路径列表')
    for name in details:
        path = evidence_path(name, folder, state)
        require(str(path) in proof and media(path), '须附本件实际辅助画面：' + name)
        context.append([name, proof[str(path)]])
    return token(context)


def texture_recheck(check, items, covered, common, parts):
    """后续缺证或换人不得清除原件退回；修后仍须覆盖当初的组合与对照。"""
    state = check.state
    for old in reversed(state['history']):
        if old['id'] != 'risk.texture':
            continue
        if old['status'] == 'PASS':
            break
        pending = old.get('texturePending', [])
        for entry in pending:
            asset, part = entry['asset'], entry.get('part')
            matches = [i for i in items if i['asset'] == asset and (not part or i.get('part') == part)]
            require(matches, '须按原待验条件复核：' + asset)
            if not entry['loaded']:
                require(all(i.get('loaded') is True for i in matches), '原图未加载，恢复后须明确 loaded:true：' + asset)
        if not pending:  # 旧回执仅记录缺图文件。
            for asset in old.get('unloadedTextures', ()):
                require(asset in covered and all(i.get('loaded') is True for i in items if i['asset'] == asset),
                        '原图未加载，恢复后须明确 loaded:true：' + asset)
        for failed in old.get('textureRejected', ()):
            asset = failed['asset']
            if asset in state['reassigned'].get('risk.texture', ()):
                continue
            require(asset in covered and set(failed.get('common', ())) <= common and any(i['asset'] == asset and
                    (not failed.get('part') or i.get('part') == failed['part']) and
                    set(failed['inputs']) <= set(i.get('inputs', ())) and
                    set(failed['references']) <= set(i.get('references', ())) for i in items),
                    '须按原退回条件复审：' + asset)
            for name in failed['references']:
                path = str(evidence_path(name, check.folder, state))
                # 老行没有逐件参照摘要时，回查当时存下的整行附件。
                expected = (failed.get('referenceHashes', {}).get(name) or old['evidence'].get(path) or
                            old['evidence'].get(proof_key(state, path)))
                require(not expected or check.proof.get(path) == expected, '须核对原退回条件的固定参照：' + name)
            require(any(state['files'].get(k) and state['files'][k] != h for k, h in failed['versions'].items()),
                    '退回作品或组合未修正，不可只换评委：' + asset)
    missing = part_gaps(state, parts)
    require(not missing, '盲审分件漏项：' + '、'.join(missing))


def pending_items(row, items, fields):
    if not isinstance(items, list):
        return
    unloaded, pending = [], []
    for item in items:
        if not isinstance(item, dict):
            continue
        loaded = item.get('loaded', True) is True
        if not loaded:
            unloaded.append(item)
        if isinstance(item.get('asset'), str) and (not loaded or has_verdict(item, 'BLOCKED')):
            pending.append(dict(asset=item['asset'], part=item.get('part'), loaded=loaded))
    if pending:
        fields['texturePending'] = pending
    if unloaded:
        fields['unloadedTextures'] = sorted({i['asset'] for i in unloaded if isinstance(i.get('asset'), str)})
        if row['status'] != 'FAIL':
            require(row['status'] == 'BLOCKED' and row.get('textureBlock', 'image') == 'image',
                    '图片未加载，须记 BLOCKED，恢复取图后再审')
            fields['textureBlock'] = 'image'


def has_verdict(item, status):
    return any(isinstance(item.get(k), dict) and item[k].get('verdict') == status for k in FINDINGS)


def last_review(state):
    # 未派审的依赖等待不产生新结论，保留最近实际审查的受审源与签名。
    return next((r for r in reversed(state['history']) if r['id'] == 'risk.texture' and
                 (r.get('textureBlock') != 'dependency' or 'textureReview' in r)), {})


def batch_context(check, items, targets, inputs):
    state, proof, folder = check.state, check.proof, check.folder
    assigned = {k for i in items if isinstance(i, dict) and isinstance(i.get('inputs'), list)
                for k in i['inputs'] if isinstance(k, str)}
    if inputs:
        # 以生成源本身作 asset 时，它与独立交付图一样归本件；跨件依赖另列在受影响件的 inputs。
        assigned.update(i['asset'] for i in items if isinstance(i, dict) and isinstance(i.get('asset'), str))
    common = set(inputs or state['files']) - targets - assigned
    # 归属未声明的媒体仍共同绑定，不能猜文件名或忽略已变的共享依据。
    linked = set()
    for item in items:
        if isinstance(item, dict):
            names = [item.get('view')]
            for field in ('references', 'detailViews'):
                if isinstance(item.get(field), list):
                    names.extend(item[field])
            linked.update(str(evidence_path(p, folder, state)) for p in names if isinstance(p, str) and p)
    shared_refs = {proof_key(state, p): h for p, h in proof.items() if p not in linked and media(Path(p))}
    return common, shared_refs


def validate(check: Check):
    """缺证也登记退回和原条件；仅为独立且完备的结果签发复用凭据。"""
    state, row = check.state, check.row
    passing = row['status'] == 'PASS'
    fields = {}
    if 'textureBlock' in row:
        require(row['status'] == 'BLOCKED' and row['textureBlock'] in ('image', 'dependency'),
                'textureBlock 仅限纹理 BLOCKED 行，填 image 或 dependency')
        fields['textureBlock'] = row['textureBlock']
    if not passing:
        fields['textureTargets'] = state['risks'].get(row['id'], [])
        if 'textureReview' not in row:
            return fields
    elif row.get('inputs'):
        fields['directTexture'] = True
    receipt, data = texture_receipt(check)
    fields.update(receipt)
    reviewer = fields['textureReviewer']
    authors = row.get('authors')
    items = data.get('items')
    pending_items(row, items, fields)
    try:
        require(isinstance(authors, list) and authors and all(isinstance(a, str) and a.strip() for a in authors),
                '须注明 authors 的实际标识')
        require(reviewer not in {'lead', 'main', 'self', *(a.strip().casefold() for a in authors)}, '作者不能自审纹理')
        require(not any(r.get('textureReviewer') == reviewer for r in state['history']), '复审须新建独立子代理')
        require(isinstance(items, list) and items, '缺少逐件盲审结果 items')
    except ValueError:
        if passing:
            raise
        if not isinstance(items, list) or not items:
            return fields
        authors = []
    return sign_items(check, fields, items, authors)


def sign_items(check, fields, items, authors):
    state, row, proof, folder = check.state, check.row, check.proof, check.folder
    passing, reviewer = row['status'] == 'PASS', fields['textureReviewer']
    targets = set(state['risks'].get('risk.texture', []))
    inputs = row.get('inputs', [])
    require(isinstance(inputs, list), 'inputs 须为工程路径列表')
    fields['textureParts'] = declared_parts(items, targets | set(inputs))
    previous = last_review(state)
    signed, covered = {}, set()
    common, shared_refs = batch_context(check, items, targets, inputs)

    def validate_item(item, references):
        require(isinstance(item, dict) and all(isinstance(item.get(k), str) and item[k].strip()
                for k in ('asset', 'sha256', 'view', 'blind', 'reference')), '每件须有版本、匿名视图、首读原答和画风依据')
        asset = item['asset']
        require(item.get('loaded', True) is True, '图片未加载：' + asset)
        require((asset in targets or asset in inputs) and state['files'].get(asset) == item['sha256'],
                '盲审与本版纹理不符：' + asset)
        view = evidence_path(item['view'], folder, state)
        require(str(view) in proof and media(view), '须附实际盲审画面：' + item['view'])
        for key in FINDINGS:
            finding = item.get(key)
            require(isinstance(finding, dict) and finding.get('verdict') == 'PASS' and
                    isinstance(finding.get('reason'), str) and finding['reason'].strip(),
                    f'{asset} 的 {key} 缺证或未通过，不能以其他项抵消')
        registered = asset in state['registeredIcons']
        texture_scores(item, registered)
        # 同一文件可包含多件或多个状态；原样保留未受影响项的原评委和原答。
        signed_item = {k: v for k, v in item.items() if k != 'reuse'}
        view_key = proof_key(state, str(view))
        if not Path(view_key).is_absolute():
            signed_item['view'] = view_key
        context = texture_context(check, item, common, shared_refs, references)
        original = token([context, signed_item, proof[str(view)]])
        stamp = token([original, 'registeredIcon']) if registered else original
        if 'reuse' in item:
            prior = previous.get('textureSigned', {}).get(stamp)
            if not prior and 'textureParts' not in previous and asset in state['iconTargets']:
                # 旧版已登记的自动图标按原格式签名；仍须逐项通过当前 kind、评分及画面核对。
                prior = previous.get('textureSigned', {}).get(original)
            require(item['reuse'] and prior == item['reuse'] and
                    item['reuse'] not in {a.strip().casefold() for a in authors},
                    '仅可复用上版未变且已通过的逐件原答与画面')
        return asset, stamp

    rejected, missing, failures = set(), {}, []
    for item in items:
        if isinstance(item, dict) and 'part' in item:
            require(isinstance(item['part'], str) and item['part'].strip(), 'part 须为稳定的部件或状态标识')
        hashes = reference_hashes(check, item) if isinstance(item, dict) else {}
        try:
            require(authors, '缺少独立签发依据')
            asset, stamp = validate_item(item, hashes)
        except ValueError:
            if passing:
                raise
            if isinstance(item, dict) and isinstance(item.get('asset'), str):
                asset = item['asset']
                if item.get('loaded') is False and item.get('part'):
                    missing.setdefault(asset, set()).add(item['part'])
                else:
                    rejected.add(asset)
                failed = has_verdict(item, 'FAIL')
                if failed and (asset in targets or asset in inputs) and item.get('loaded', True) is True:
                    require(row['status'] == 'FAIL', '实际退回须记 FAIL')
                    local, refs = texture_links(item, inputs)
                    shared = sorted(common) if inputs else []
                    versions = {k: state['files'].get(k) for k in texture_inputs(state, {asset, *local, *shared})}
                    failures.append(dict(asset=asset, part=item.get('part'), versions=versions,
                                         inputs=local, common=shared, references=refs, referenceHashes=hashes))
            continue
        signed[stamp] = (asset, item.get('part'), item.get('reuse', reviewer))
        covered.add(asset)
    # 真实退回仍令同文件全部签名作废。仅缺图时可保留明确属于其他稳定部件的签名。
    signed = {stamp: name for stamp, (asset, part, name) in signed.items() if asset not in rejected and
              (asset not in missing or part and part not in missing[asset])}
    require('unloadedTextures' not in fields or row['status'] == 'BLOCKED' or failures,
            '图片未加载须记 BLOCKED；仅实际退回项记 FAIL')
    if failures:
        fields['textureRejected'] = failures
    if passing:
        require(reviewer in signed.values(), '须附本次新评委的实际复审结果')
        require(targets <= covered, '盲审漏项：' + '、'.join(sorted(targets - covered)))
        texture_recheck(check, items, covered, common, fields['textureParts'])
        # 部分图片没加载的评委只可为旧轮中成功并完整复用的签名作证。
        partial = {r['textureReviewer'] for r in state['history'] if r.get('unloadedTextures') and r.get('textureReviewer')}
        if partial:
            fields['reusedAfterBlock'] = sorted(partial.intersection(signed.values()))
    return dict(**fields, authors=authors, textureSigned=signed)
