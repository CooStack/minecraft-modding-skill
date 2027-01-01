"""指导目录、契约版本及每条证据实际绑定的输入。"""
import hashlib
import json
from functools import cache
from pathlib import Path

from . import MOTION, require

if '.' in __package__:
    from ..mc_review_scope import SHARED, dependencies
else:
    from mc_review_scope import SHARED, dependencies

ROOT = Path(__file__).resolve().parents[2]
TEXTURE_GUIDE = 'references/texture-review.md'
MOTION_GUIDE = 'references/delivery-review.md#游戏内动作专项'
MOTION_RULES = (MOTION_GUIDE.partition('#')[0], 'references/visual-evidence.md', 'references/animation-authoring.md')


def token(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def rule_digest(path):
    raw = path.read_bytes()
    # 归属、提交和自动续跑说明不改变已核实的 5.1.18 游戏内回归、动作与核销契约。
    # 按实际章节而非每个发行包整篇的摘要识别这一兼容基线。
    if path.name == 'delivery-review.md':
        text = raw.decode('utf8').replace('\r\n', '\n').replace('\r', '\n')
        _, heading, body = text.partition('## 游戏内回归')
        if heading and hashlib.sha256(body.encode()).hexdigest() == '8627db2e5db98195a5cf1ca1ae2d1498a2e08381a7e60ef04594f9c8ee282240':
            return '7d4acd31e6f5ad989b8528a415031b70be391c02536f221bc1c92d4497b4b1e6'
    return hashlib.sha256(raw).hexdigest()


def rule_binding(group, guide, *, root=ROOT, read=rule_digest):
    stamp = read(root / guide.partition('#')[0])
    # 5.1.6 → 5.1.7 只改同文档中的动作专项。仅此版本对的实测契约等价，
    # 不让已完成的 prepare/run 被迫领取新 runId；动作仍按实际规则和标题绑定。
    if group == 'ingame' and stamp == 'dfc20f175a8acb8d8f95a78b39db4e72c1cfb7858040dd61604b0c8801fb52b1':
        stamp = '36eeedec90c1cefb20861238c983d438c2f9085e858d0a57f3f7dd8cf5123d02'
    return token([guide, stamp])


def rule_bindings(catalog, keys, *, root=ROOT, read=rule_digest):
    # 同一份文档可能同时供不同锚点、实测和动作专项使用。摘要只在这轮共用。
    once = cache(read)
    groups = {key.partition('.')[0] for key in keys}
    stamps = {g: rule_binding(g, catalog[g]['guide'], root=root, read=once) for g in groups if g in catalog}
    if 'risk.texture' in keys:
        stamps['textureReview'] = once(root / TEXTURE_GUIDE)
    if keys.intersection(MOTION):
        stamps['motion'] = token([once(root / name) for name in MOTION_RULES])
    return stamps


def selected_guides(catalog, scope, selected):
    guides = {g: catalog[g]['guide'] for g in scope if g in catalog}
    if 'risk.texture' in selected:
        guides['textureReview'] = TEXTURE_GUIDE
    if selected.intersection(MOTION):
        guides['motion'] = MOTION_GUIDE
    return guides


def load_catalog(root=ROOT):
    result = {}
    for name in ('art', 'game'):
        table = json.loads((root / 'assets/review' / (name + '.json')).read_text(encoding='utf8'))
        require(not result.keys() & table.keys(), '重复领域')
        result.update(table)
    for category, group in result.items():
        guide = root / group['guide'].partition('#')[0]
        require(guide.is_file() and group['checks'], '缺指导或检查项：' + category)
    return result


def checklist(catalog, scope):
    groups = sorted(scope)
    unknown = set(groups) - catalog.keys()
    require(not unknown, '未知类别：' + ','.join(sorted(unknown)))
    rows = {}
    for group in groups:
        for name, title in catalog[group]['checks'].items():
            rows[group + '.' + name] = title
    return rows


def texture_inputs(state, paths):
    return paths | {p for name in paths for p in state['artInputs'].get(name, ())}


def texture_parts(state, row):
    if 'textureParts' in row:
        return row['textureParts']
    # 不重写历史。旧回执的完整分件范围由核实后的旁表补齐。
    if row.get('textureReview'):
        return state.get('legacyTextureParts', {}).get(token([row['textureReview'], row['evidence']]), {})
    return {}


def icon_targets(state, assets):
    # item.asset 才是审查对象；仅作协同输入的画源、遮罩等不扩项。
    return sorted(set(state.get('iconTargets', ())) | set(assets).intersection(state.get('registeredIcons', ())))


def binding(state, key, inputs=None, *, direct_texture=False, texture_assets=()):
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
        registered = icon_targets(state, texture_assets)
        if registered:
            files.append(registered)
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
    return binding(state, row['id'], row.get('inputs'), direct_texture=row.get('directTexture', False),
                   texture_assets=texture_parts(state, row))


def update_revision(state):
    """保留原有版本格式。只有实际审查输入参与，扫描缓存、物理位置和历史不参与。"""
    version = [state['files'], state['generation'], state['prompt'], state['tracked'], state.get('runDirs', []),
               state['checks'], state['invalidations'], state['corrections'], {g: state['rules'][g] for g in state['guides']}]
    if state['work'] or state['joint'] or state['affected'] or state['blocked']:
        version.extend([state['work'], state['joint'], state['changed'], state['affected'], state['blocked']])
    for name in ('nativeInputs', 'trial', 'texturePrompts', 'iconTargets'):
        if state.get(name):
            version.append(state[name])
    fingerprint = token(version)
    if state.get('fingerprint') != fingerprint:
        state['revision'] = token([state.get('revision'), fingerprint])
        state['fingerprint'] = fingerprint
