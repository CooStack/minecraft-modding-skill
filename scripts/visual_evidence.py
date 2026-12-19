#!/usr/bin/env python3
"""只读核对模组清单、图像、限色范围、连续轨迹或波前观测记录。"""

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
    for i, row in enumerate(rows):
        frame = row['frame']
        value = number(row['value'], 'value')
        t = number(row['time'], 'time')
        if type(frame) is not int or frame < 0 or (i and frame <= prev):
            raise ValueError('按原始帧号严格递增，不能重排或重复')
        if i:
            if frame != prev + 1:
                gaps.append([prev, frame])
            if t < last_time or sign * (value - last_value) < -tolerance:
                issues.append(dict(frames=[prev, frame], time=[last_time, t], value=[last_value, value]))
        prev, last_time, last_value = frame, t, value
    no_progress = sign * (last_value - rows[0]['value']) <= tolerance
    return dict(source=data['source'], sha256=sha256(path), frames=len(rows), direction=direction,
                missing=len(gaps), gaps=gaps[:5], no_progress=no_progress,
                flagged=len(issues)+int(no_progress), examples=issues[:5])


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
    trace = commands.add_parser('trace', help='检查单向运动段的缺帧、时间回退和反向位移')
    trace.add_argument('record', type=Path)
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
        else:
            result = check_wave(args.record)
        print(json.dumps(result, ensure_ascii=False))
        return int(bool(result.get('missing') or result.get('flagged')))
    except (OSError, ValueError, KeyError, TypeError, OverflowError, BadZipFile, RuntimeError) as exc:
        parser.error(f'未完成校验：{exc}')


if __name__ == '__main__':
    raise SystemExit(main())
