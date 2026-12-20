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
        raise ValueError('resolution 需要正整数宽高')
    return value


def read_record(path):
    record = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(record, dict) or record['source'] not in ('fixture', 'offline', 'client'):
        raise ValueError('source 需要标明 fixture、offline 或 client')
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
        raise ValueError(f'目录内未找到目标模组 {target}')
    ids = [jar['id'] for jar in jars.values() if 'id' in jar]
    if len(ids) != len(set(ids)) or len({jar['sha256'] for jar in jars.values()}) != len(jars):
        raise ValueError('模组 ID 或 JAR 内容重复')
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
                raise ValueError(f'混装目标模组 {name}，只能用作兼容性观察')
        common.append(deps)
    if common[0] != common[1]:
        raise ValueError('前置模组文件名或内容不一致')
    return dict(scope='top-level-jars', targets=dict(left=subjects[0], right=subjects[1]),
                target_files=targets, common=common[0])


def loaded_dependencies(run, target, common):
    loaded = run['loaded']
    if not isinstance(loaded, dict) or not loaded:
        raise ValueError('client 需要 loaded 模组 ID 与版本表')
    for key, version in loaded.items():
        text(key, 'loaded.id')
        text(version, 'loaded.version')
    subject = text(run['target_id'], 'target_id')
    if subject not in loaded or subject != target.get('id', subject):
        raise ValueError('加载记录与目标模组不一致')
    for item in [target, *common.values()]:
        if 'id' in item and loaded.get(item['id']) != item['version']:
            raise ValueError(f"加载记录与 {item['id']} 版本不符")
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
                    raise ValueError(f'{path.name} 实际分辨率与记录不符')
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
        raise ValueError('roi 需要画面内的整数左、上、右、下边界')
    if view['distance'] < 0 or view['tick'] < 0:
        raise ValueError('distance 和 tick 不能为负数')
    return view


def compare_stages(paths, delta):
    if number(delta, 'delta') <= 0:
        raise ValueError('delta 需要正数')
    runs = [read_record(path) for path in paths]
    left, right = [check_view(run) for run in runs]
    if runs[0]['source'] != runs[1]['source'] or runs[0]['copy'] == runs[1]['copy']:
        raise ValueError('需同一证据类型和独立的世界副本标识')
    if left != right:
        keys = [key for key in left.keys() | right.keys() if left.get(key) != right.get(key)]
        raise ValueError('取景条件不一致：' + ', '.join(sorted(keys)))
    roots = [path.resolve().parent for path in paths]
    mods = compare_mods([root / 'mods' for root in roots], [run['target'] for run in runs])
    if runs[0]['source'] == 'client':
        loaded = [loaded_dependencies(run, mods['targets'][side], mods['common'])
                  for run, side in zip(runs, ('left', 'right'))]
        if loaded[0] != loaded[1]:
            raise ValueError('实际加载的非目标模组不一致')
    stages = {}
    first = None
    repeated = []
    for stage in ('texture', 'base', 'glow', 'post'):
        images = []
        for root, run in zip(roots, runs):
            file = text(run['stages'][stage], stage)
            path = (root / file).resolve()
            if PureWindowsPath(file).anchor or not path.is_relative_to(root):
                raise ValueError(f'{stage} 需要清单目录内的相对路径')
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
        raise ValueError('需要非负 tolerance 和 rows 数组')
    scenes = ('flat', 'step', 'slope', 'wall', 'near', 'far')
    modes = ('on', 'off', 'reload', 'resize')
    missing = set(product(variants, scenes, modes))
    controls = {}
    problems = []
    for i, row in enumerate(data['rows'], 1):
        key = row['variant'], row['scene'], row['mode']
        if key not in missing:
            raise ValueError(f'第 {i} 行场景组合未知或重复：{key}')
        missing.remove(key)
        text(row['proof'], 'proof')
        size = resolution(row['resolution'])
        if type(row['hit']) is not bool or type(row['expected_hit']) is not bool:
            raise ValueError(f'第 {i} 行需要布尔值 hit 和 expected_hit')
        for field in ('tick', 'distance', 'height', 'server'):
            if number(row[field], field) < 0 and field != 'height':
                raise ValueError(f'{field} 不能为负数')
        state = [row[k] for k in ('tick', 'distance', 'height', 'server', 'expected_hit')]
        baseline, sizes = controls.setdefault(key[:2], (state, {}))
        if baseline != state:
            raise ValueError(f'第 {i} 行与同场景的波前取样条件不一致')
        sizes[key[2]] = size
        if 'on' in sizes and any((s != sizes['on']) != (mode == 'resize') for mode, s in sizes.items()):
            raise ValueError(f'第 {i} 行分辨率与模式不符')
        issues = []
        if row['hit'] != row['expected_hit']:
            issues.append('hit')
        if row['read'] != row['variant']:
            issues.append('read')
        for field in ('center', 'particles'):
            radius = row[field]
            if radius is None or number(radius, field) < 0 or abs(radius - row['server']) > tolerance:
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
        raise ValueError('容差应为 0–255，允许范围外占比应在 [0,1)')
    palette = []
    for color in colors:
        if len(color) != 6 or any(c not in '0123456789ABCDEF' for c in color):
            raise ValueError('颜色使用六位 RRGGBB')
        rgb = np.array(list(bytes.fromhex(color)), dtype=np.int16)
        if any(np.max(np.abs(rgb - old)) <= 2 * tolerance for old in palette):
            raise ValueError('目标色容差范围重叠')
        palette.append(rgb)
    with Image.open(path, formats=['PNG']) as image:
        roi = roi or [0, 0, *image.size]
        x, y, right, bottom = roi
        if getattr(image, 'is_animated', False) or not (0 <= x < right <= image.width and 0 <= y < bottom <= image.height):
            raise ValueError('需要单帧 PNG 和界内非空选区')
        pixels = np.asarray(image.crop(roi).convert('RGBA'))
    if np.any(pixels[:, :, 3] != 255):
        raise ValueError('需使用已合成的不透明画面')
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
        raise ValueError('单向段需给出方向、非负容差和至少三帧')
    sign = 1 if direction == 'increase' else -1
    gaps, issues = [], []
    largest_steps = {}
    for i, row in enumerate(rows):
        frame = row['frame']
        value = number(row['value'], 'value')
        t = number(row['time'], 'time')
        if type(frame) is not int or frame < 0 or (i and frame <= prev):
            raise ValueError('按原始帧号严格递增，不能重排或重复')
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
    """只比较同一最终画面的独立标注；方向输入是有向向量，不是屏幕位置。"""
    expected, actual = frame.get('expected'), frame.get('actual')
    if expected is None or actual is None:
        return None
    if metric == 'delta':
        return number(number(actual, 'actual') - number(expected, 'expected'), 'delta')
    if not all(isinstance(p, list) and len(p) == 2 for p in (expected, actual)):
        raise ValueError('位置或方向需要二维标注')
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
        raise ValueError('未知验收模式或测量类型')
    if not isinstance(frames, list) or not all(isinstance(f, dict) for f in frames):
        raise ValueError('frames 需要原帧记录列表')
    if len(frames) < (1 if mode == 'still' else 3):
        gaps.append('缺原帧或运动中段')
    limit = number(case['tolerance'], 'tolerance') if metric else 0
    if limit < 0:
        raise ValueError('容差不能为负')
    summary = {'samples': len(frames)}
    stamps, headings, indices = [], [], []
    for f in frames:
        index = f['index']
        if type(index) is not int or index < 0 or (indices and index <= indices[-1]):
            raise ValueError('归档索引须为递增的非负整数')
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
        gaps.append('必要标注缺失或方向退化')
    if 'turn' in case:
        turn = number(case['turn'], 'turn')
        if not turn or mode == 'still':
            raise ValueError('转向段需要非零累计目标和运动模式')
        if len(headings) != len(frames) or len(headings) < 3:
            gaps.append('缺实测累计航向')
        else:
            summary['turn'] = number(headings[-1]-headings[0], '累计转角')
            if any(abs(b-a) >= 180 for a, b in zip(headings, headings[1:])):
                gaps.append('转向采样不足或航向未展开')
            if (summary['turn'] < turn if turn > 0 else summary['turn'] > turn):
                gaps.append('转向或累计角度未覆盖')
    if mode == 'still':
        return summary
    if len(stamps) != len(frames):
        gaps.append('缺采集时钟或渲染帧号')
    elif len(stamps) > 1:
        pairs = list(zip(stamps, stamps[1:]))
        if any(b[1] <= a[1] or b[2] <= a[2] for a, b in pairs):
            gaps.append('重复或倒退的渲染帧或采集时间，不能证明新帧率')
        else:
            a, b = max(pairs, key=lambda pair: pair[1][2]-pair[0][2])
            summary['longest'] = dict(indices=[a[0], b[0]], ms=number(b[2]-a[2], '间隔'))
            fps = number(1000 * (len(stamps)-1) / number(stamps[-1][2]-stamps[0][2], '时长'), 'fps')
            summary['fps'] = fps
            if mode == 'smooth' and fps < 24:
                gaps.append('流畅性实采不足 24 FPS')
        # 归档索引与渲染帧号不同：抽样时后者本来就可能跳号。
        if any(b[0] != a[0]+1 for a, b in pairs):
            gaps.append('原片区间不完整')
    return summary


def check_review(plan_path, evidence_path):
    plan, evidence = read_record(plan_path), read_record(evidence_path)
    cases, rows = plan['cases'], evidence['records']
    build = text(plan['build'], 'build')
    if not isinstance(cases, list) or not cases or not isinstance(rows, list):
        raise ValueError('需要非空验收计划和观测列表')

    def keyed(items):
        by_id = {}
        for item in items:
            key = text(item['id'], 'id')
            if key in by_id:
                raise ValueError('重复编号不能相互覆盖：' + key)
            by_id[key] = item
        return by_id

    cases, rows = keyed(cases), keyed(rows)
    if rows.keys() - cases.keys():
        raise ValueError('计划外记录请先补入验收表：' + ', '.join(sorted(rows.keys()-cases.keys())))
    results = []
    for key, case in cases.items():
        row = rows.get(key, {})
        gaps = []
        result = dict(id=key, relation=text(case['relation'], 'relation'), gaps=gaps)
        for field in ('track', 'condition'):
            text(case[field], field)
        if case['track'] == 'unverified' or (plan['source'] == 'client' and case['track'] == 'standalone_opengl'):
            raise ValueError('不能用未知来源或独立 OpenGL 计划证明实机')
        matches = (plan['source'] == evidence['source'] and row.get('build') == build and
                   all(row.get(k) == case[k] for k in ('track', 'condition')))
        if not matches:
            gaps.append('缺本项记录' if not row else '来源、构建、机位类型或条件不符')
        if 'turn' in case and row.get('driver') != text(case['driver'], 'driver'):
            matches = False
            gaps.append('转向主体不符或未知')
        absent = [field for field in ('media', 'observed', 'bad', 'boundary', 'reviewer')
                  if not isinstance(row.get(field), str) or not row[field].strip()]
        gaps.extend('缺 ' + field for field in absent)
        if row.get('covered') is not True:
            gaps.append('未确认目标层和视角覆盖')
        if case['mode'] != 'still' and row.get('continuous') is not True:
            gaps.append('未确认原速完整和关键动作无漏段')
        result.update(check_segment(case, row.get('frames', []), gaps))
        verdict = row.get('verdict')
        if verdict not in ('accept', 'reject'):
            gaps.append('待独立复核')
        visible_failure = False
        if verdict == 'reject':
            first = row.get('first')
            if type(first) is not int or not any(f['index'] == first for f in row.get('frames', [])):
                gaps.append('缺首次违和原帧')
            elif 'media' not in absent and 'observed' not in absent:
                visible_failure = True
            result['first'] = first
        result.update(media=row.get('media'), observed=row.get('observed'), verdict=verdict)
        # 能看到的反例不因低采样或另一项缺证被冲销；错路、缺层则不能归罪于作品。
        if matches and row.get('covered') is True and visible_failure:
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
    status = next(s for s in ('退回', '缺证', '待复核', '复核记录齐全') if any(r['status'] == s for r in results))
    return dict(source=evidence['source'], build=build, plan_sha256=sha256(plan_path), status=status,
                missing=sum(bool(r['gaps']) for r in results),
                flagged=sum(r['status'] in ('退回', '待复核') for r in results), results=results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    mods = commands.add_parser('mods', help='检查两个独立目录内的顶层 JAR')
    mods.add_argument('folders', type=Path, nargs=2)
    mods.add_argument('--targets', required=True, nargs=2)
    textures = commands.add_parser('texture', help='统计非透明 PNG 像素')
    textures.add_argument('images', type=Path, nargs='+')
    pair = commands.add_parser('pair', help='比较同镜头四个阶段的 PNG')
    pair.add_argument('records', type=Path, nargs=2)
    pair.add_argument('--delta', required=True, type=float, help='屏幕区域均值差的复查阈值')
    pair.add_argument('--full', action='store_true', help='附各图统计、文件摘要和模组清单')
    wave = commands.add_parser('wave', help='核对波前与命中观测矩阵')
    wave.add_argument('record', type=Path)
    palette = commands.add_parser('palette', help='检查最终 PNG 指定区域的目标色和范围外像素')
    palette.add_argument('image', type=Path)
    palette.add_argument('--colors', nargs='+', required=True, metavar='RRGGBB')
    palette.add_argument('--tolerance', type=int, default=0)
    palette.add_argument('--max-other', type=float, default=0)
    palette.add_argument('--roi', type=int, nargs=4)
    trace = commands.add_parser('trace', help='检查单向运动段的缺帧、时间回退和反向位移，定位最大顺向步长')
    trace.add_argument('record', type=Path)
    review = commands.add_parser('review', help='对照预先列出的关系逐项核对原帧、偏差与人工复核缺口')
    review.add_argument('plan', type=Path)
    review.add_argument('evidence', type=Path)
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
        parser.error(f'未完成校验：{exc}')


if __name__ == '__main__':
    raise SystemExit(main())
