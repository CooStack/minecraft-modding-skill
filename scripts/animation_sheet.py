#!/usr/bin/env python3
"""把已渲染的 PNG 按时间拼页，记录实际审阅的页码与覆盖范围。"""

import argparse
import hashlib
import json
import math
import os
from pathlib import Path, PureWindowsPath
from time import perf_counter

if __package__:
    from .mc1211_build_kb import sha256
else:
    from mc1211_build_kb import sha256

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    Image = None


def load_clip(path, out):
    raw = path.read_bytes()
    clip = json.loads(raw.decode('utf-8-sig'))
    for key in ('model', 'revision', 'clip'):
        if not isinstance(clip.get(key), str) or not clip[key].strip():
            raise ValueError(f'缺少 {key}')
    fps = clip['fps']
    if type(fps) not in (float, int) or not math.isfinite(fps) or fps <= 0 or not isinstance(clip['loop'], bool):
        raise ValueError('需要正数 fps 和布尔值 loop')
    frames, cameras = clip['frames'], clip['cameras']
    if not frames or not isinstance(frames, list) or not cameras or not isinstance(cameras, dict):
        raise ValueError('需要非空 frames 数组和 cameras 字典')
    root = path.resolve().parent
    previous = None
    frames.sort(key=lambda frame: frame['time'])
    for i, frame in enumerate(frames):
        t = frame['time']
        if type(t) not in (float, int) or not math.isfinite(t) or t < 0 or t == previous:
            raise ValueError(f'第 {i} 帧时间无效或重复')
        if previous is not None and (t - previous) * fps < 1 - 0.0001:
            frame['dense'] = True
        previous = t
        risks = frame.get('risks', [])
        if not isinstance(risks, list) or not all(isinstance(r, str) for r in risks):
            raise ValueError(f'第 {i} 帧 risks 应为字符串数组')
        if any(not isinstance(frame.get(flag, False), bool) for flag in ('key', 'hit', 'dense')):
            raise ValueError(f'第 {i} 帧标记应为布尔值')
        if frame['images'].keys() != cameras.keys():
            raise ValueError(f'第 {i} 帧视角与 cameras 不一致')
        for view, name in frame['images'].items():
            file = Path(name)
            if (file.suffix.lower() != '.png' or PureWindowsPath(name).anchor or '..' in file.parts
                    or not (root / file).resolve().is_relative_to(root) or not (root / file).is_file()):
                raise ValueError(f'第 {i} 帧 {view} 缺少清单目录内的相对 PNG 路径')
            if 'digests' in frame and sha256(root / file) != frame['digests'][view]:
                raise ValueError(f'第 {i} 帧 {view} PNG 与清单摘要不符')
            frame['images'][view] = file.as_posix()
    try:
        reference = Path(os.path.relpath(path.resolve(), out.resolve())).as_posix()
    except ValueError:
        reference = path.name  # 跨盘时用清单摘要定位，不泄露本机路径。
    clip.update(manifest=reference, sha256=hashlib.sha256(raw).hexdigest())
    return clip


def plan(clip, args):
    views, frames = list(clip['cameras']), clip['frames']
    n = len(frames)
    for start in range(0, n, 40):
        for view in views:
            yield dict(kind='sequence', views=[view], frames=list(range(start, min(start + 40, n))), cols=8)
    if args.blind:
        return
    centers = [i for i, f in enumerate(frames) if f.get('risks')]
    if args.focus:
        times = {f['time']: i for i, f in enumerate(frames)}
        missing = set(args.focus) - times.keys()
        if missing:
            raise ValueError(f'未采样 --focus 指定的时刻 {sorted(missing)}，请补帧')
        centers = sorted({times[t] for t in args.focus})
    for start in range(0, len(views), 3):
        group = views[start:start + 3]
        for i in centers:
            window = [j % n for j in range(i - 2, i + 3) if clip['loop'] or 0 <= j < n]
            yield dict(kind='zoom', views=group, frames=window, cols=len(window) + 1, focus=i)
            if args.after:
                yield dict(kind='compare', views=group, frames=window, cols=len(window) + 1, focus=i)
        if args.after and not centers:
            for i in range(0, n, 5):
                yield dict(kind='compare', views=group, frames=list(range(i, min(i + 5, n))), cols=5)
        if clip['loop']:
            seam = list(range(max(0, n - 3), n)) + list(range(min(3, n)))
            yield dict(kind='seam', views=group, frames=seam, cols=len(seam))


def draw_page(page, clips, roots, crops, blind, side, out):
    clip = clips[0]
    frames, views, kind = page['frames'], page['views'], page['kind']
    times = [clip['frames'][i]['time'] for i in frames]
    page['seconds'] = [times[0], times[-1]]
    focus = page.get('focus')
    sequence = kind == 'sequence'
    versions = 2 if kind == 'compare' else 1
    cols = page['cols'] = min(page['cols'], len(frames) + int(focus is not None))
    rows = math.ceil(len(frames) / cols) if sequence else len(views) * versions
    size, gap, header, caption = 256, 6, 70, 28
    width = max(760, cols * (size + gap) + gap)
    image = Image.new('RGB', (width, header + rows * (size + caption + gap)), '#131b26')
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default(size=16)

    def label(x, y, text, color, span):
        text = text.replace('→', '->').encode('ascii', 'backslashreplace').decode()
        if draw.textlength(text, font=font) > span:
            text = text[:max(1, span // 10)] + '...'
        draw.text((x, y), text, font=font, fill=color)

    name = 'BLIND' if blind else clip['clip'] + '   ' + ' -> '.join(c['revision'][:10] for c in clips[:versions])
    names = [f'V{list(clip["cameras"]).index(v) + 1}' if blind else v for v in views]
    time_range = f'{times[0]:.4f} - {times[-1]:.4f}s'
    title = f'P{page["id"]:03}   {kind.upper()}   {time_range}   {clip["fps"]} fps   {" / ".join(names)}   {name}'
    label(12, 7, title, '#f3f7ff', width - 24)
    info = 'Left to right, top to bottom' if sequence else 'Left to right, aligned by time'
    if not blind:
        info += '   |   K key   H hit   R risk   D dense'
    if focus is not None:
        info = f'Focus #{focus}   |   {info}'
        if versions == 1:
            info += '   |   ' + ', '.join(clip['frames'][focus].get('risks', []))
        if len(frames) < 5:
            info = 'Partial window   |   ' + info
    label(12, 28 if versions == 2 else 35, info, '#95c8dc', width - 24)
    if focus is not None and versions == 2:
        span = width // versions
        for source, prefix in enumerate(('BEFORE risk', 'AFTER risk')):
            risks = ', '.join(clips[source]['frames'][focus].get('risks', []))
            label(12 + source * span, 48, f'{prefix}: {risks or "none listed"}', '#95c8dc', span - 24)
    for row, view in enumerate(views):
        for source in range(versions):
            indices = ([focus] if focus is not None else []) + frames
            for k, i in enumerate(indices):
                r, c = divmod(k, cols) if sequence else (row * versions + source, k)
                x, y = gap + c * (size + gap), header + r * (size + caption + gap)
                frame = clips[source]['frames'][i]
                file = roots[source] / frame['images'][view]
                with Image.open(file, formats=['PNG']) as png:
                    if png.size != (side, side) or png.is_animated:
                        raise ValueError(f'第 {i} 帧 {view} 需要同尺寸的单帧正方形 PNG')
                    box = crops[view] if focus is not None else None
                    locator = box is not None and c == 0
                    tile = png.convert('RGBA').resize((size, size), Image.Resampling.LANCZOS,
                                                      box=None if locator else box)
                image.paste('#454c55', (x, y, x + size, y + size))
                image.paste(tile, (x, y), tile)
                if locator:
                    draw.rectangle([offset + round(v * (size - 1) / side)
                                    for v, offset in zip(box, (x, y, x, y))], outline='#ffd275', width=2)
                flags = '' if blind else ''.join(mark for field, mark in zip(('key', 'hit', 'risks', 'dense'), 'KHRD')
                                                 if frame.get(field))
                prefix = '' if sequence or c else names[row] + ' '
                if versions == 2 and c == 0:
                    prefix += ('BEFORE ', 'AFTER ')[source]
                text = f'#{i}   {frame["time"]:.4f}s   {flags}'
                label(x + 3, y + size + 3, prefix + text, '#ffd275' if 'R' in flags else '#cfdae9', size - 6)
    page['size'] = list(image.size)
    file = out / page['file']
    image.save(file)
    page['sha256'] = sha256(file)


def build(args):
    start = perf_counter()
    if Image is None:
        raise ValueError('拼图需要 Pillow >= 10.1')
    if args.blind and (args.after or args.focus):
        raise ValueError('盲看只输出无标记序列，不接受 --after 或 --focus')
    paths = [args.input] + ([args.after] if args.after else [])
    roots = [path.resolve().parent for path in paths]
    clips = [load_clip(path, args.out) for path in paths]
    clip = clips[0]
    if args.before is not None:
        if not args.blind or not math.isfinite(args.before):
            raise ValueError('--before 仅用于盲审，需传入有限秒数')
        frames = clip['frames']
        if not frames[0]['time'] < args.before <= frames[-1]['time']:
            raise ValueError('截断点须晚于首帧且不超过末帧')
        clip['source_frames'] = len(frames)
        clip['before'] = args.before
        clip['frames'] = [frame for frame in frames if frame['time'] < args.before]
    if args.after:
        if clip.get('playback') != clips[1].get('playback'):
            raise ValueError('前后回放方式不一致')
        for field in ('model', 'clip', 'fps', 'loop', 'cameras'):
            if clip[field] != clips[1][field]:
                raise ValueError(f'前后 {field} 不一致')
        if [f['time'] for f in clip['frames']] != [f['time'] for f in clips[1]['frames']]:
            raise ValueError('前后采样时间不一致，按相同时间表重渲染')
    with Image.open(roots[0] / next(iter(clip['frames'][0]['images'].values())), formats=['PNG']) as png:
        side = png.width
    crops = dict(clip.get('crops', {}))
    for view, *coords in args.crop:
        crops[view] = list(map(int, coords))
    if crops.keys() - clip['cameras'].keys():
        raise ValueError('裁剪框引用了未知视角')
    for view in clip['cameras']:
        margin = side // 4
        x, y, right, bottom = crops.setdefault(view, [margin, margin, side - margin, side - margin])
        if (not all(type(v) == int for v in crops[view]) or not (0 <= x < right <= side and 0 <= y < bottom <= side)
                or right - x != bottom - y):
            raise ValueError(f'{view} 裁剪框须为原图内的正方形整数像素框')
    pages = list(plan(clip, args))
    args.out.mkdir(parents=True, exist_ok=False)
    for i, page in enumerate(pages, 1):
        page.update(id=i, file=f'p{i:04}.png')
        draw_page(page, clips, roots, crops, args.blind, side, args.out)
    return dict(format='animation_sheet/1', blind=args.blind, sources=clips, crops=crops, pages=pages,
                rounds=[], build_seconds=round(perf_counter() - start, 3))


def report(index, args):
    pages, rounds = index['pages'], index['rounds']
    if args.reviewed:
        numbers = args.reviewed
        if (len(set(numbers)) != len(numbers) or len(numbers) > args.limit
                or min(numbers) < 1 or max(numbers) > len(pages)):
            raise ValueError('每轮仅记录限额内的有效且不重复的页码')
        if args.visual_tokens is not None and args.visual_tokens < 0:
            raise ValueError('视觉 Token 数不可为负')
        if args.seconds is not None and (not math.isfinite(args.seconds) or args.seconds < 0):
            raise ValueError('审阅耗时必须为非负有限值')
        for number in numbers:
            file = args.input.parent / f'p{number:04}.png'
            if not file.is_file() or sha256(file) != pages[number - 1]['sha256']:
                raise ValueError(f'第 {number} 页缺失或内容已变')
        rounds.append(dict(pages=numbers, visual_tokens=args.visual_tokens, seconds=args.seconds, note=args.note))
    seen = {number for entry in rounds for number in entry['pages']}
    pending = [p for p in pages if p['id'] not in seen]
    clip = index['sources'][0]
    total = len(clip['frames']) * len(clip['cameras'])
    gaps = [dict(page=p['id'], view=p['views'][0], frames=[p['frames'][0], p['frames'][-1]], seconds=p['seconds'])
            for p in pending if p['kind'] == 'sequence']
    done = total - sum(b - a + 1 for a, b in (g['frames'] for g in gaps))
    index['coverage'] = dict(reviewed=done, total=total, percent=round(100 * done / total, 2),
                             pending_ranges=gaps, reviewed_pages=sorted(seen))
    if args.out or args.reviewed:
        target = args.out / 'index.json' if args.out else args.input
        staging = target.with_suffix('.tmp')
        with staging.open('x', encoding='utf-8') as handle:
            json.dump(index, handle, ensure_ascii=False, allow_nan=False)
        staging.replace(target)
    print(f'{len(seen)}/{len(pages)} pages | {done}/{total} sequence cells | {index["build_seconds"]}s build')
    for p in pending[:args.limit]:
        print(f'{p["file"]} {p["kind"]} {p["size"][0]}x{p["size"][1]} {p["seconds"][0]}..{p["seconds"][1]}s')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='渲染清单，或已生成的 index.json')
    parser.add_argument('--out', type=Path, help='新建拼图目录，仅生成时传入')
    parser.add_argument('--blind', action='store_true', help='匿名无标记序列')
    parser.add_argument('--before', type=float, help='仅盲审：只展示严格早于此时刻的帧（秒）')
    parser.add_argument('--after', type=Path, help='修正后的同镜头渲染清单')
    parser.add_argument('--focus', type=float, action='append', help='指定放大时刻（秒），可重复')
    parser.add_argument('--crop', nargs=5, action='append', default=[], metavar=('VIEW', 'L', 'T', 'R', 'B'))
    parser.add_argument('--limit', type=int, choices=range(1, 6), default=5)
    parser.add_argument('--reviewed', nargs='+', type=int, help='本轮实际读过的页码')
    parser.add_argument('--visual-tokens', type=int)
    parser.add_argument('--seconds', type=float)
    parser.add_argument('--note')
    args = parser.parse_args()
    try:
        if not args.reviewed and any(v is not None for v in (args.note, args.seconds, args.visual_tokens)):
            parser.error('记录观察与用量时需要 --reviewed')
        if args.out:
            if args.reviewed:
                parser.error('请先生成页面，看图后再回填')
            index = build(args)
        else:
            if args.input.name != 'index.json' or args.after or args.blind or args.focus or args.crop or args.before is not None:
                parser.error('生成时请指定 --out 新目录，查询时仅传入 index.json 和审阅参数')
            index = json.loads(args.input.read_text(encoding='utf-8'))
            if index.get('format') != 'animation_sheet/1':
                parser.error('不是本工具的审阅索引')
        report(index, args)
    except (OSError, ValueError, TypeError, AttributeError, KeyError, IndexError, OverflowError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
