#!/usr/bin/env python3
"""只读核对模组清单、图像、限色范围、连续轨迹、波前或逐关系验收记录。"""

import argparse
from itertools import product
import json
import math
from pathlib import Path, PureWindowsPath
from zipfile import BadZipFile, ZipFile

if __package__:
    from .mc1211_build_kb import sha256
else:
    from mc1211_build_kb import sha256


def text(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'{field} 需要非空文本')
    return value


def number(value, field):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError(f'{field} 需要有限数值')
    return value


def resolution(value):
    if not isinstance(value, list) or len(value) != 2 or not all(type(v) is int and v > 0 for v in value):
        raise ValueError('resolution 应为 [宽, 高]，两项均为正整数（像素）')
    return value


def read_record(path):
    record = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(record, dict) or record['source'] not in ('fixture', 'offline', 'client'):
        raise ValueError(f'{path.name} 须为 JSON 对象，source 取 fixture、offline 或 client')
    return record


def inventory(folder, target):
    jars = {}
    for path in sorted(folder.iterdir()):
        if path.suffix.lower() != '.jar' or path.name.startswith('.'):
            continue
        with ZipFile(path) as jar:
            item = dict(sha256=sha256(path))
            if 'fabric.mod.json' in jar.namelist():
                meta = json.loads(jar.read('fabric.mod.json'))
                item.update(id=text(meta['id'], 'id'), version=text(meta['version'], 'version'))
        jars[path.name] = item
    if target not in jars:
        raise ValueError(f'{folder} 顶层未找到目标模组 {target}，请核对非隐藏 JAR 的文件名')
    ids = [jar['id'] for jar in jars.values() if 'id' in jar]
    if len(ids) != len(set(ids)) or len({jar['sha256'] for jar in jars.values()}) != len(jars):
        raise ValueError(f'{folder} 存在重复的模组 ID 或相同内容的 JAR，请核对目录清单')
    return jars


def compare_mods(folders, targets):
    if folders[0].samefile(folders[1]):
        raise ValueError('需两个独立的模组目录')
    inventories = [inventory(folder, target) for folder, target in zip(folders, targets)]
    subjects = [jars[target] for jars, target in zip(inventories, targets)]
    common = []
    for jars, target in zip(inventories, targets):
        deps = {name: info for name, info in jars.items() if name != target}
        for name, dep in deps.items():
            if any(dep['sha256'] == s['sha256'] or ('id' in dep and dep['id'] == s.get('id')) for s in subjects):
                raise ValueError(f'混装目标模组 {name}，该组仅供兼容性观察；主对照每个目录只放一个目标')
        common.append(deps)
    if common[0] != common[1]:
        raise ValueError('两组前置模组的文件名或内容不一致，请核对除目标外的顶层 JAR')
    return dict(scope='top-level-jars', targets=dict(left=subjects[0], right=subjects[1]),
                target_files=targets, common=common[0])


def loaded_dependencies(run, target, common):
    loaded = run['loaded']
    if not isinstance(loaded, dict) or not loaded:
        raise ValueError('source=client 时，loaded 须为非空对象，按本次加载日志填写“模组 ID: 版本字符串”')
    for key, version in loaded.items():
        text(key, 'loaded.id')
        text(version, 'loaded.version')
    subject = text(run['target_id'], 'target_id')
    if subject not in loaded or subject != target.get('id', subject):
        raise ValueError(f'target_id={subject} 须出现在 loaded 中；目标 JAR 有 Fabric 声明时，ID 须与声明一致')
    for item in [target, *common.values()]:
        if 'id' in item and loaded.get(item['id']) != item['version']:
            raise ValueError(f"请核对 loaded 中的 {item['id']}：JAR 版本为 {item['version']}，记录为 {loaded.get(item['id'], '缺失')}")
    return {key: version for key, version in loaded.items() if key != subject}


def measure(path, screen=None):
    try:
        import numpy as np
        from PIL import Image
    except ImportError as exc:
        raise ValueError('未测图像，需要 Pillow 和 NumPy') from exc
    try:
        with Image.open(path, formats=['PNG']) as image:
            size = list(image.size)
            if screen is not None:
                if size != screen['resolution']:
                    raise ValueError(f"{path.name} 实际分辨率 {size} 与 view.resolution {screen['resolution']} 不符（像素）")
                image = image.crop(screen['roi'])
            rgba = np.asarray(image.convert('RGBA'))
    except (Image.DecompressionBombError, SyntaxError) as exc:
        raise ValueError(f'{path.name} PNG 过大或损坏') from exc
    rgb = rgba[rgba[:, :, 3] > 0, :3]
    if not len(rgb):
        raise ValueError(f'{path.name} 采样区域全透明')
    # 直接使用编码值，与底图复盘口径一致。分位数在相邻次序统计量间线性插值。
    luma = rgb @ np.array([0.2126, 0.7152, 0.0722])
    p10, median, p90 = np.percentile(luma, [10, 50, 90]).round(4).tolist()
    return dict(file=path.name, sha256=sha256(path), size=size, pixels=len(rgb),
                mean=round(float(luma.mean()), 4), p10=p10, median=median, p90=p90,
                mean_rgb=rgb.mean(axis=0).round(2).tolist())


def check_view(run):
    for field in ('copy', 'target', 'key_feedback', 'load_evidence'):
        text(run[field], field)
    view = run['view']
    for field in ('baseline', 'game', 'loader', 'weather', 'camera', 'packs', 'phase', 'key', 'lighting'):
        text(view[field], field)
    for field in ('time', 'tick', 'gamma', 'distance'):
        number(view[field], field)
    width, height = resolution(view['resolution'])
    x, y, right, bottom = view['roi']
    if not all(type(v) is int for v in view['roi']) or not (0 <= x < right <= width and 0 <= y < bottom <= height):
        raise ValueError(f'view.roi 须为 {width}×{height} 画面内的非空选区，按左、上、右、下填整数像素边界，右下不含')
    if view['distance'] < 0 or view['tick'] < 0:
        raise ValueError('view.distance（格）和 view.tick（动作相对刻）须为非负数')
    return view


def compare_stages(paths, delta):
    if number(delta, 'delta') <= 0:
        raise ValueError('--delta 须大于 0，按屏幕选区的 8 位亮度均值差设定')
    runs = [read_record(path) for path in paths]
    left, right = [check_view(run) for run in runs]
    if runs[0]['source'] != runs[1]['source'] or runs[0]['copy'] == runs[1]['copy']:
        raise ValueError('两份清单的 source 须相同，世界副本标识 copy 须各自独立')
    if left != right:
        keys = [key for key in left.keys() | right.keys() if left.get(key) != right.get(key)]
        raise ValueError('取景条件不一致：' + ', '.join(sorted(keys)))
    roots = [path.resolve().parent for path in paths]
    mods = compare_mods([root / 'mods' for root in roots], [run['target'] for run in runs])
    if runs[0]['source'] == 'client':
        loaded = [loaded_dependencies(run, mods['targets'][side], mods['common'])
                  for run, side in zip(runs, ('left', 'right'))]
        if loaded[0] != loaded[1]:
            raise ValueError('两份 loaded 中的非目标模组或版本不一致，请核对两次加载日志')
    stages = {}
    first = None
    repeated = []
    for stage in ('texture', 'base', 'glow', 'post'):
        images = []
        for root, run in zip(roots, runs):
            file = text(run['stages'][stage], stage)
            path = (root / file).resolve()
            if PureWindowsPath(file).anchor or not path.is_relative_to(root):
                raise ValueError(f'stages.{stage} 需要指向清单目录内 PNG 的相对路径')
            images.append(measure(path, None if stage == 'texture' else left))
        diff = round(images[1]['mean'] - images[0]['mean'], 4)
        stages[stage] = dict(left=images[0], right=images[1], mean_delta=diff)
        if stage != 'texture' and first is None and abs(diff) >= delta:
            first = stage
        if stage in ('glow', 'post'):
            previous = stages['base' if stage == 'glow' else 'glow']
            for side in ('left', 'right'):
                if stages[stage][side]['sha256'] == previous[side]['sha256']:
                    repeated.append(f'{side}/{stage}')
    return dict(source=runs[0]['source'], manifests=[sha256(p) for p in paths], mods=mods,
                stages=stages, threshold=delta, first_screen_difference=first, repeated_files=repeated)


def check_wave(path):
    data = read_record(path)
    variants = data['variants']
    if not isinstance(variants, list) or not variants or len(set(variants)) != len(variants):
        raise ValueError('variants 需要非空且无重复的波形列表')
    for variant in variants:
        text(variant, 'variant')
    tolerance = number(data['tolerance'], 'tolerance')
    if tolerance < 0 or not isinstance(data['rows'], list):
        raise ValueError('波前容差 tolerance（格）须为非负数，rows 须为观测记录数组')
    scenes = ('flat', 'step', 'slope', 'wall', 'near', 'far')
    modes = ('on', 'off', 'reload', 'resize')
    missing = set(product(variants, scenes, modes))
    controls = {}
    problems = []
    for i, row in enumerate(data['rows'], 1):
        key = row['variant'], row['scene'], row['mode']
        if key not in missing:
            raise ValueError(f'第 {i} 行的 (variant, scene, mode) 未知或重复：{key}；按 variants、{scenes}、{modes} 各组合填一次')
        missing.remove(key)
        text(row['proof'], f'第 {i} 行 proof')
        size = resolution(row['resolution'])
        if type(row['hit']) is not bool or type(row['expected_hit']) is not bool:
            raise ValueError(f'第 {i} 行需要布尔值 hit 和 expected_hit')
        for field in ('tick', 'distance', 'height', 'server'):
            if number(row[field], f'第 {i} 行 {field}') < 0 and field != 'height':
                raise ValueError(f'第 {i} 行 {field} 须为非负数')
        state = [row[k] for k in ('tick', 'distance', 'height', 'server', 'expected_hit')]
        baseline, sizes = controls.setdefault(key[:2], (state, {}))
        if baseline != state:
            raise ValueError(f'第 {i} 行与同波形、同场景的取样条件不一致，请核对 tick、distance、height、server 和 expected_hit')
        sizes[key[2]] = size
        if 'on' in sizes and any((s != sizes['on']) != (mode == 'resize') for mode, s in sizes.items()):
            raise ValueError(f'第 {i} 行所在组的分辨率与模式不符：off、reload 须与 on 一致，resize 须与 on 不同')
        issues = []
        if row['hit'] != row['expected_hit']:
            issues.append('hit')
        if row['read'] != row['variant']:
            issues.append('read')
        for field in ('center', 'particles'):
            radius = row[field]
            if radius is None or number(radius, f'第 {i} 行 {field}') < 0 or abs(radius - row['server']) > tolerance:
                issues.append(field)
        if issues:
            problems.append(dict(row=i, case=key, issues=issues))
    return dict(source=data['source'], sha256=sha256(path), rows=len(data['rows']),
                missing=len(missing), next_missing=sorted(missing)[:5],
                flagged=len(problems), examples=problems[:5])


def check_palette(path, colors, tolerance, max_other, roi):
    try:
        import numpy as np
        from PIL import Image
    except ImportError as exc:
        raise ValueError('未测图像，需要 Pillow 和 NumPy') from exc
    colors = [c.upper() for c in colors]
    if not 0 <= tolerance <= 255 or not 0 <= max_other < 1:
        raise ValueError('--tolerance 须为 0–255 的整数，--max-other 须在 [0, 1) 内')
    palette = []
    for color in colors:
        if len(color) != 6 or any(c not in '0123456789ABCDEF' for c in color):
            raise ValueError(f'--colors 中的 {color!r} 须改为六位十六进制 RRGGBB')
        rgb = np.array(list(bytes.fromhex(color)), dtype=np.int16)
        if any(np.max(np.abs(rgb - old)) <= 2 * tolerance for old in palette):
            raise ValueError(f'目标色 {color} 与前面的颜色容差范围重叠，请核对 --colors 和 --tolerance')
        palette.append(rgb)
    with Image.open(path, formats=['PNG']) as image:
        roi = roi or [0, 0, *image.size]
        x, y, right, bottom = roi
        if getattr(image, 'is_animated', False) or not (0 <= x < right <= image.width and 0 <= y < bottom <= image.height):
            raise ValueError(f'需要单帧 PNG，--roi 须为 {image.width}×{image.height} 画面内的非空选区（左、上、右、下，右下不含）')
        pixels = np.asarray(image.crop(roi).convert('RGBA'))
    if np.any(pixels[:, :, 3] != 255):
        raise ValueError('选区含透明或半透明像素，请使用已合成的不透明画面')
    rgb = pixels[:, :, :3].astype(np.int16)
    counts = {name: int(np.count_nonzero(np.all(np.abs(rgb - color) <= tolerance, axis=2)))
              for name, color in zip(colors, palette)}
    total = rgb.shape[0] * rgb.shape[1]
    other = total - sum(counts.values())
    missing = [name for name, count in counts.items() if not count]
    return dict(file=path.name, sha256=sha256(path), roi=roi, tolerance=tolerance, pixels=total,
                counts=counts, other=other, other_fraction=other/total, max_other=max_other,
                missing=missing, flagged=other/total > max_other)


def check_trace(path):
    data = read_record(path)
    rows = data['frames']
    direction = data['direction']
    tolerance = number(data['tolerance'], 'tolerance')
    if direction not in ('increase', 'decrease') or tolerance < 0 or not isinstance(rows, list) or len(rows) < 3:
        raise ValueError('direction 取 increase 或 decrease，tolerance 须为非负数，frames 数组至少含 3 帧')
    sign = 1 if direction == 'increase' else -1
    gaps, issues = [], []
    largest_steps = {}
    for i, row in enumerate(rows):
        frame = row['frame']
        value = number(row['value'], f'frames[{i}].value')
        t = number(row['time'], f'frames[{i}].time')
        if type(frame) is not int or frame < 0 or (i and frame <= prev):
            raise ValueError(f'frames[{i}].frame 须为非负整数，按原始帧号严格递增')
        if i:
            if frame != prev + 1:
                gaps.append([prev, frame])
            else:
                # 仅定位原片复查点。爆发、变速、实采间隔等都可能造成大步长。
                for field, step in (('time', t - last_time), ('value', sign * (value - last_value))):
                    if step > 0 and (field not in largest_steps or step > largest_steps[field]['step']):
                        largest_steps[field] = dict(frames=[prev, frame], step=number(step, field))
            if t < last_time or sign * (value - last_value) < -tolerance:
                issues.append(dict(frames=[prev, frame], time=[last_time, t], value=[last_value, value]))
        prev, last_time, last_value = frame, t, value
    no_progress = sign * (last_value - rows[0]['value']) <= tolerance
    return dict(source=data['source'], sha256=sha256(path), frames=len(rows), direction=direction,
                missing=len(gaps), gaps=gaps[:5], no_progress=no_progress, largest_steps=largest_steps,
                flagged=len(issues)+int(no_progress), examples=issues[:5])


def relation_error(metric, frame):
    """比较同一最终画面的独立标注：位置用同一坐标系的点，方向用有向向量。"""
    expected, actual = frame.get('expected'), frame.get('actual')
    if expected is None or actual is None:
        return None
    if metric == 'delta':
        return number(number(actual, 'actual') - number(expected, 'expected'), 'delta')
    if not all(isinstance(p, list) and len(p) == 2 for p in (expected, actual)):
        raise ValueError(f'metric={metric} 时，expected 和 actual 均须为含两个数值的数组 [x, y]')
    x, y = (number(v, 'expected') for v in expected)
    u, v = (number(v, 'actual') for v in actual)
    if metric == 'offset':
        return number(math.hypot(u-x, v-y), 'offset')
    if not (x or y) or not (u or v):
        return None
    angle = math.degrees(math.atan2(v, u) - math.atan2(y, x))
    return (angle + 180) % 360 - 180


def check_segment(case, frames, gaps):
    mode, metric = case['mode'], case.get('metric')
    if mode not in ('still', 'motion', 'smooth') or metric not in (None, 'delta', 'offset', 'angle'):
        raise ValueError('mode 取 still、motion 或 smooth；metric 可省略或填 delta、offset、angle')
    if not isinstance(frames, list) or not all(isinstance(f, dict) for f in frames):
        raise ValueError('frames 需要原帧记录列表')
    if len(frames) < (1 if mode == 'still' else 3):
        gaps.append('still 至少需要 1 帧' if mode == 'still' else '运动段至少需要 3 帧，请补齐原帧和运动中段')
    limit = number(case['tolerance'], 'tolerance') if metric else 0
    if limit < 0:
        raise ValueError('tolerance 须为非负数，单位与所选 metric 一致')
    summary = {'samples': len(frames)}
    stamps, headings, indices = [], [], []
    for f in frames:
        index = f['index']
        if type(index) is not int or index < 0 or (indices and index <= indices[-1]):
            raise ValueError(f'frames[{len(indices)}].index 须为非负整数，按归档索引严格递增')
        indices.append(index)
        if mode != 'still':
            render = f.get('render')
            if type(render) is int and render >= 0 and f.get('ms') is not None:
                stamps.append((index, render, number(f['ms'], 'ms')))
        if 'turn' in case and f.get('yaw') is not None:
            headings.append(number(f['yaw'], 'yaw'))
        if metric:
            error = relation_error(metric, f)
            if error is None:
                summary.setdefault('unmeasured', index)
                continue
            point = dict(index=index, error=error)
            if metric == 'offset':
                point['vector'] = [a-b for a, b in zip(f['actual'], f['expected'])]
            if 'peak' not in summary or abs(error) > abs(summary['peak']['error']):
                summary['peak'] = point
            if abs(error) > limit:
                summary.setdefault('first_alert', point)
    if indices:
        summary['range'] = [indices[0], indices[-1]]
    if 'unmeasured' in summary:
        gaps.append(f"第 {summary['unmeasured']} 帧缺 expected 或 actual 标注，或方向向量为零")
    if 'turn' in case:
        turn = number(case['turn'], 'turn')
        if not turn or mode == 'still':
            raise ValueError('转向段的 turn 须为非零累计转角（度），mode 取 motion 或 smooth')
        if len(headings) != len(frames) or len(headings) < 3:
            gaps.append('至少需要 3 帧，请逐帧填写连续展开的实测航向 yaw（度）')
        else:
            summary['turn'] = number(headings[-1]-headings[0], '累计转角')
            if any(abs(b-a) >= 180 for a, b in zip(headings, headings[1:])):
                gaps.append('相邻帧 yaw 相差至少 180°，请核对航向展开；缺中间帧时转向待验')
            if (summary['turn'] < turn if turn > 0 else summary['turn'] > turn):
                gaps.append(f"实测累计转角 {summary['turn']}° 未覆盖目标 turn={turn}°")
    if mode == 'still':
        return summary
    if len(stamps) != len(frames):
        gaps.append('逐帧补齐实际渲染帧号 render（非负整数）和同一采集时钟的 ms（毫秒）')
    elif len(stamps) > 1:
        pairs = list(zip(stamps, stamps[1:]))
        if any(b[1] <= a[1] or b[2] <= a[2] for a, b in pairs):
            gaps.append('渲染帧号 render 或采集时间 ms 重复或倒退，请核对原始采集序列后重算帧率')
        else:
            a, b = max(pairs, key=lambda pair: pair[1][2]-pair[0][2])
            summary['longest'] = dict(indices=[a[0], b[0]], ms=number(b[2]-a[2], '间隔'))
            start, end = stamps[0][2], stamps[-1][2]
            elapsed = number(end-start, '时长')
            fps = number(1000 * (len(stamps)-1) / elapsed, 'fps')
            summary['fps'] = fps
            # 以两个时间戳的浮点精度比较时长，避免非零起点放大相减误差。
            if mode == 'smooth' and elapsed - 1000 * (len(stamps)-1) / 24 > math.ulp(start) + math.ulp(end):
                gaps.append(f'流畅性未验证：实采 {fps} FPS 低于 24 FPS；保留已证结果，不重跑功能')
        # 归档索引与渲染帧号不同：抽样时后者本来就可能跳号。
        if any(b[0] != a[0]+1 for a, b in pairs):
            gaps.append('原片区间的 index 跳号；仅核对已有归档，无法覆盖的片段待验')
    return summary


def filled(value):
    return isinstance(value, str) and bool(value.strip())


def check_capture(case, row, source, gaps):
    """比对实际取证条件。作品应有的表现不是采集条件，否则漏绘会被误判为缺证。"""
    required, actual = case.get('requires', {}), row.get('capture', {})
    if not isinstance(required, dict) or not isinstance(actual, dict):
        raise ValueError('requires 与 capture 须为条件名到实际取值的对象')
    if source == 'client':
        for key in ('scene', 'trigger', 'view'):
            if key not in required:
                gaps.append(f'实机计划缺 requires.{key}')
    for key, expected in required.items():
        text(key, 'requires 条件名')
        if actual.get(key) != text(expected, f'requires.{key}'):
            gaps.append(f'capture.{key}：计划 {expected}，实录 {actual.get(key, "缺失")}')
    if (required or source == 'client') and not filled(row.get('trace')):
        gaps.append('缺 trace：请定位实际场景、触发与取景的原始记录')
    if case['track'] == 'game_draw':
        if case['mode'] != 'record' or source != 'client':
            raise ValueError('game_draw 仅用于实机提交记录，须用 client 和 record')
        submission = row.get('submission', {})
        if not isinstance(submission, dict):
            raise ValueError('submission 须为同帧实际提交记录')
        if 'absence' in submission:
            if row.get('verdict') != 'reject' or 'call' in submission:
                raise ValueError('submission.absence 仅用于已证实未提交的 reject，不能与 call 并填')
            fields = ('frame', 'stage', 'absence')
        else:
            fields = ('frame', 'stage', 'program', 'target', 'depth', 'blend', 'call')
        for field in fields:
            if not filled(submission.get(field)):
                gaps.append(f'缺 submission.{field}：请追到触发帧的实际绘制或派发')


def check_audit(case, row, folder, result):
    """按最终报告的原索引做差集。相交候选只要求复核，不能自动判穿模。"""
    gaps = result['gaps']
    inputs, clips = case['inputs'], case['clips']
    if not isinstance(inputs, dict) or not filled(inputs.get('geo')) or not isinstance(clips, list):
        raise ValueError('audit 计划需 inputs（至少含 geo 摘要）和完整 clips 名单，静态模型填 []')
    if not filled(row.get('media')):
        return None
    path = folder / row['media']
    if not path.is_file() or sha256(path) != row.get('audit_sha256'):
        gaps.append('缺原始模型审计报告或 audit_sha256 不符')
        return None
    audit = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(audit, dict) or audit['sha256'] != inputs:
        gaps.append('审计输入与交付资源 inputs 不符')
        return None
    if not isinstance(audit['clips'], dict) or not isinstance(audit['skipped'], dict):
        raise ValueError('模型审计 clips 和 skipped 须为对象')
    if not all(filled(name) for name in clips) or len(set(clips)) != len(clips):
        raise ValueError('clips 须列出不重复的片段名，工程内重名片段用报告中的位置标识')
    if (set(audit['clips']) | set(audit['skipped'])) != set(clips):
        gaps.append('审计片段与完整 clips 名单不符，请检查是否漏扫或只扫了选段')
    resolved = row.get('resolved', {})
    if not isinstance(resolved, dict):
        raise ValueError('resolved 须按原报告索引记录复核依据')
    pending = []

    def reconcile(prefix, items):
        if not isinstance(items, list):
            raise ValueError(f'模型审计 {prefix} 须为数组')
        for i in range(len(items)):
            key = f'{prefix}/{i}'
            if not filled(resolved.get(key)):
                pending.append(key)

    surfaces = []
    reconcile('manual', audit['manual'])
    for i, face in enumerate(audit['faces']):
        if face['kind'] == 'opposed' and not filled(resolved.get(f'faces/{i}')):
            pending.append(f'faces/{i}')
        if face['kind'] in ('near', 'coplanar'):
            surfaces.append(f'faces/{i}')
    for name, clip in audit['clips'].items():
        for field in ('risks', 'opposed'):
            reconcile(f'{field}/{name}', clip[field])
        surfaces.extend(f'faces/{name}/{i}' for i in range(len(clip['faces'])))
    coverage = [f'notes/{i}' for i in range(len(audit['notes']))] + [f'skipped/{n}' for n in audit['skipped']]
    # 不改写扫描器的阻断。只允许逐面举证原组合在实际渲染中不存在共同覆盖。
    for key in coverage + surfaces:
        proof = resolved.get(key)
        if (not isinstance(proof, dict) or not all(filled(proof.get(k)) for k in ('geometry', 'render')) or
                (key.startswith('faces/') and proof.get('exclusion') not in ('mutually_exclusive', 'disjoint_fragments'))):
            pending.append(key)
    if pending:
        gaps.append(f'模型尚有 {len(pending)} 项未核销，含：' + '、'.join(pending[:5]))
    blockers = audit['blockers']
    result.update(blockers=blockers, skipped=list(audit['skipped']), pending=len(pending))
    if (audit['blocked'] != bool(blockers) or bool(coverage) != ('coverage' in blockers) or
            bool(surfaces) != ('surface' in blockers) or set(blockers) - {'surface', 'coverage'}):
        raise ValueError('模型审计阻断与原明细不符，请复扫最终资源')
    if set(surfaces).intersection(pending):
        gaps.append('尚有未排除的重面或近面，须修正复扫；误报须逐面核对真实同绘范围')
        return True
    return False


def motion_windows(cases, rows, results):
    """关键段必须来自对应全段的同一路原帧，不能拼接机位或重写采样时间。"""
    full = {key for key, case in cases.items() if case.get('window') == 'full'}
    parents = {key: case['criticalOf'] for key, case in cases.items() if 'criticalOf' in case}
    if not full and not parents:
        return []
    if full.intersection(parents) or any(p not in full for p in parents.values()):
        raise ValueError('criticalOf 须指向独立的 window=full 计划行')
    ids = []
    for result in results:
        key = result['id']
        if key not in full and key not in parents:
            continue
        ids.append(key)
        row, case, gaps = rows.get(key, {}), cases[key], result['gaps']
        if result['source'] != 'client' or case['mode'] not in ('motion', 'smooth'):
            gaps.append('游戏动作专项需 client 实机 motion 或 smooth 原帧')
        if row.get('original') is not True:
            gaps.append('需确认原速新渲染帧 original=true')
        if case['mode'] == 'smooth' and row.get('coverage') != 'complete':
            gaps.append('流畅性未验证：需确认 coverage=complete')
        if key in full:
            if case['mode'] == 'smooth' and key not in parents.values():
                gaps.append('缺全段对应的关键段 criticalOf')
            if not filled(row.get('blind')):
                gaps.append('缺独立原速盲看记录 blind')
        else:
            if case['mode'] != cases[parents[key]]['mode']:
                raise ValueError('关键段与全段须用相同的运动检查模式')
            parent = rows.get(parents[key], {})
            def stamps(record):
                return [(f['index'], f.get('render'), f.get('ms')) for f in record.get('frames', [])]
            whole, segment = stamps(parent), stamps(row)
            start = segment[0][0] - whole[0][0] if segment and whole else -1
            if (start < 0 or whole[start:start + len(segment)] != segment or
                    any(row.get(k) != parent.get(k) for k in ('media', 'track')) or
                    any(row.get('capture', {}).get(k) != parent.get('capture', {}).get(k)
                        for k in ('scene', 'trigger', 'view'))):
                gaps.append('关键段与全段的原片、机位、采集条件或原帧时间不符')
        if gaps and result['status'] != '退回':
            result['status'] = '缺证'
    return ids


def check_review(plan_path, evidence_path):
    plan, evidence = read_record(plan_path), read_record(evidence_path)
    cases, rows = plan['cases'], evidence['records']
    build = text(plan['build'], 'build')
    if not isinstance(cases, list) or not cases or not isinstance(rows, list):
        raise ValueError('计划 cases 须为非空数组，观测 records 须为数组')

    def keyed(items):
        by_id = {}
        for item in items:
            key = text(item['id'], 'id')
            if key in by_id:
                raise ValueError(f'重复编号 {key}，cases 和 records 中的 id 须各自唯一')
            by_id[key] = item
        return by_id

    cases, rows = keyed(cases), keyed(rows)
    if rows.keys() - cases.keys():
        raise ValueError('计划外记录请先补入验收表：' + ', '.join(sorted(rows.keys()-cases.keys())))
    if plan['source'] == 'client' and all(c.get('source') == 'offline' for c in cases.values()):
        raise ValueError('实机计划缺实机项；只核对离线材料时请用 source=offline')
    digest = sha256(plan_path)
    results = []
    for key, case in cases.items():
        row = rows.get(key, {})
        gaps = []
        source = case.get('source', plan['source'])
        if source != plan['source'] and not (plan['source'] == 'client' and source == 'offline'):
            raise ValueError('仅实机计划可另列 source=offline 的独立检查')
        visual = case['mode'] not in ('record', 'audit')
        result = dict(id=key, relation=text(case['relation'], 'relation'), source=source, gaps=gaps)
        for field in ('track', 'condition'):
            text(case[field], field)
        if case['track'] == 'unverified' or (source == 'client' and case['track'] == 'standalone_opengl'):
            raise ValueError(f'{key} 的 track 须为已核实来源；source=client 需要实机记录，standalone_opengl 仅用于离线检查')
        if not visual and (case['track'] in ('main_screen', 'independent_rig', 'standalone_opengl') or
                           'turn' in case or 'metric' in case):
            raise ValueError(f'{key} 画面及运动关系须用 still、motion 或 smooth 核对原帧')
        if (case['mode'] == 'audit') != (case['track'] == 'model_audit') or (case['mode'] == 'audit' and source == 'client'):
            raise ValueError('模型报告须用离线 audit 模式和 model_audit 轨道')
        if (plan['source'] != evidence['source'] or row.get('source', evidence['source']) != source or
                row.get('build') != build or any(row.get(k) != case[k] for k in ('track', 'condition'))):
            gaps.append('records 缺本项记录' if not row else '请核对与计划不符的 source、build、track 或 condition')
        check_capture(case, row, source, gaps)
        if 'turn' in case and row.get('driver') != text(case['driver'], 'driver'):
            gaps.append('转向主体 driver 缺失或与计划不符')
        matches = not gaps
        if (plan['source'] == 'client' or 'plan_sha256' in evidence) and evidence.get('plan_sha256') != digest:
            gaps.append('plan_sha256 缺失或与冻结计划不符，请核对原始委托和必验项')
        fields = ('media', 'observed', 'bad', 'boundary', 'reviewer') if visual else ('media', 'observed')
        absent = [field for field in fields if not filled(row.get(field))]
        gaps.extend('缺 ' + field for field in absent)
        author = plan.get('author')
        if visual and (plan['source'] == 'client' or 'author' in plan):
            if not filled(author) or author.strip().casefold() == str(row.get('reviewer', '')).strip().casefold():
                gaps.append('画面需记录制作方 author，并由独立 reviewer 复核')
        if row.get('covered') is not True:
            gaps.append('covered：待确认该视角覆盖目标层')
        audit_failure = False
        if visual:
            if case['mode'] != 'still' and row.get('continuous') is not True:
                gaps.append('continuous：待确认原速回放完整且关键动作无漏段')
            result.update(check_segment(case, row.get('frames', []), gaps))
        elif case['mode'] == 'audit' and matches:
            audit_failure = check_audit(case, row, evidence_path.parent, result)
            matches = audit_failure is not None
        verdict = row.get('verdict')
        if verdict not in ('accept', 'reject'):
            gaps.append('待独立复核，并在 verdict 记录 accept 或 reject')
        failure = verdict == 'reject' and 'media' not in absent and 'observed' not in absent
        if visual and verdict == 'reject':
            first = row.get('first')
            if type(first) is not int or not any(f['index'] == first for f in row.get('frames', [])):
                gaps.append('reject 需用 first 标明首次违和原帧，值须对应 frames 中的 index')
                failure = False
            result['first'] = first
        result.update(media=row.get('media'), observed=row.get('observed'), verdict=verdict)
        # 来源匹配且覆盖目标层时，可见反例优先于采样或其他证据缺口。
        if audit_failure or (matches and row.get('covered') is True and failure):
            result['status'] = '退回'
        elif gaps:
            result['status'] = '缺证'
        elif 'first_alert' in result and not (isinstance(row.get('explanation'), str) and row['explanation'].strip()):
            result['status'] = '待复核'
        else:
            if 'first_alert' in result:
                result['explanation'] = row['explanation']
            result['status'] = '复核记录齐全'
        results.append(result)
    motion_ids = motion_windows(cases, rows, results)
    status = next(s for s in ('退回', '缺证', '待复核', '复核记录齐全') if any(r['status'] == s for r in results))
    return dict(source=evidence['source'], build=build, plan_sha256=digest, status=status,
                motion_ids=[k for k in motion_ids if cases[k]['mode'] == 'smooth'],
                force_ids=[k for k in motion_ids if cases[k]['mode'] == 'motion'],
                blocking_ids=[r['id'] for r in results if r['status'] != '复核记录齐全'],
                missing=sum(bool(r['gaps']) for r in results),
                flagged=sum(r['status'] in ('退回', '待复核') for r in results), results=results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    mods = commands.add_parser('mods', help='检查两个独立目录内的顶层 JAR')
    mods.add_argument('folders', type=Path, nargs=2, help='左、右两个独立的模组目录')
    mods.add_argument('--targets', required=True, nargs=2, help='依次指定左、右目录顶层的目标 JAR 文件名')
    textures = commands.add_parser('texture', help='统计非透明 PNG 像素')
    textures.add_argument('images', type=Path, nargs='+', help='一张或多张 PNG，统计 alpha > 0 的像素')
    pair = commands.add_parser('pair', help='比较同镜头四个阶段的 PNG')
    pair.add_argument('records', type=Path, nargs=2, help='左、右实例的 JSON 清单，view 须相同，copy 须独立')
    pair.add_argument('--delta', required=True, type=float, help='屏幕选区亮度均值差绝对值的复查阈值（正数，按 8 位编码值计）')
    pair.add_argument('--full', action='store_true', help='附各图统计、文件摘要和模组清单')
    wave = commands.add_parser('wave', help='核对波前与命中观测矩阵')
    wave.add_argument('record', type=Path, help='波前观测 JSON，含 source、variants、tolerance（格）及 rows')
    palette = commands.add_parser('palette', help='检查最终 PNG 指定区域的目标色和范围外像素')
    palette.add_argument('image', type=Path, help='已合成的单帧 PNG，选区须完全不透明')
    palette.add_argument('--colors', nargs='+', required=True, metavar='RRGGBB', help='选区内必须出现的六位十六进制目标色')
    palette.add_argument('--tolerance', type=int, default=0, help='每个 RGB 通道的允许偏差，整数 0–255，默认 0；各色容差范围须互不重叠')
    palette.add_argument('--max-other', type=float, default=0, help='允许的范围外像素占比上限，取 [0, 1)，默认 0')
    palette.add_argument('--roi', type=int, nargs=4, metavar=('L', 'T', 'R', 'B'), help='选区左、上、右、下像素边界，右下不含；默认整图')
    trace = commands.add_parser('trace', help='检查单向运动段的缺帧、时间回退和反向位移，定位最大顺向步长')
    trace.add_argument('record', type=Path, help='单向段 JSON，含 source、direction、tolerance 和至少 3 帧的 frames（frame、time、value）')
    review = commands.add_parser('review', help='对照冻结计划核对取证条件、原帧、模型审计与独立检查，列出阻断项')
    review.add_argument('plan', type=Path, help='预先固定的验收计划 JSON，含 source、build 和非空 cases')
    review.add_argument('evidence', type=Path, help='原帧观测 JSON，含 source 和按计划 id 对应的 records')
    args = parser.parse_args()
    try:
        if args.command == 'mods':
            result = compare_mods(args.folders, args.targets)
        elif args.command == 'texture':
            result = dict(scope='alpha>0', images=[measure(path) for path in args.images])
        elif args.command == 'pair':
            result = compare_stages(args.records, args.delta)
            if not args.full:
                result.pop('mods')
                result['mean_delta'] = {k: v['mean_delta'] for k, v in result.pop('stages').items()}
        elif args.command == 'palette':
            result = check_palette(args.image, args.colors, args.tolerance, args.max_other, args.roi)
        elif args.command == 'trace':
            result = check_trace(args.record)
        elif args.command == 'review':
            result = check_review(args.plan, args.evidence)
        else:
            result = check_wave(args.record)
        print(json.dumps(result, ensure_ascii=False))
        return int(bool(result.get('missing') or result.get('flagged')))
    except (OSError, ValueError, KeyError, TypeError, OverflowError, BadZipFile, RuntimeError) as exc:
        parser.error(f'{args.command} 缺少必需字段：{exc}' if isinstance(exc, KeyError) else f'{args.command} 未完成校验：{exc}')


if __name__ == '__main__':
    raise SystemExit(main())
