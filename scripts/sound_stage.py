"""本地排演音效，按同一时钟匿名导出各版原速 WAV。只读原件，不联网、不自动播放。"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import random
import struct
import subprocess
import wave

from sound_review import LISTENING, MAX_SAMPLES, check_size, db, decode, finite, levels, np, peak, rms, write_wav


def events(path):
    if path.suffix.lower() != '.json':
        yield path, {'file': path.name}
        return
    rows = json.loads(path.read_text(encoding='utf8'))
    if not isinstance(rows, list) or not rows:
        raise ValueError(f'{path.name} 需要非空事件数组')
    root = path.parent.resolve()
    for i, row in enumerate(rows, 1):
        prefix = f'{path.name} 第 {i} 项'
        if not isinstance(row, dict) or not isinstance(row.get('file'), str) or not row['file']:
            raise ValueError(f'{prefix} 需要 file 相对文件名')
        file = Path(row['file'])
        if file.anchor or '..' in file.parts or not (root/file).resolve().is_relative_to(root):
            raise ValueError(f'{prefix} 须指向清单目录内的音频')
        for key, value in row.items():
            if key == 'file':
                continue
            if key == 'loop':
                if type(value) is not bool or (value and 'stop_ms' not in row):
                    raise ValueError(f'{prefix} 的 loop 须为布尔值，循环时须明确 stop_ms')
                continue
            if key not in ('at_ms', 'offset_ms', 'stop_ms', 'fade_ms', 'fade_in_ms', 'gain'):
                raise ValueError(f'{prefix} 未知字段 {key}，请核对时点和增益字段')
            if type(value) not in (float, int) or not math.isfinite(value) or value < 0:
                raise ValueError(f'{prefix} 的 {key} 须为非负有限数值')
        yield root/file, row


def render(path, rate, ffmpeg):
    clips, log = [], []
    size = rendered = frames = channels = 0
    for file, row in events(path):
        hz, data, codec, _, granule = decode(file, ffmpeg)
        if rate is not None and rate != hz:
            raise ValueError(f'{file.name} 为 {hz} Hz，请先统一到 {rate} Hz')
        rate = hz
        size += data.size
        if size > MAX_SAMPLES:
            raise ValueError('单版事件解码总量超过 800 万采样值，请分段或改用工作站')
        start, offset, fade = (round(row.get(k, 0)*hz/1000) for k in ('at_ms', 'offset_ms', 'fade_ms'))
        attack = round(row.get('fade_in_ms', 0)*hz/1000)
        loop = row.get('loop', False)
        end = start + len(data) - offset
        stop = round(row['stop_ms']*hz/1000) if 'stop_ms' in row else end
        duration = stop-start
        if offset >= len(data) or duration <= 0 or (not loop and stop > end) or max(attack, fade) > duration:
            raise ValueError(f'{file.name} 区间无效：起点 {start}、停止 {stop}、偏移 {offset}、源长 {len(data)}、淡入 {attack}、淡出 {fade} 帧')
        rendered += duration * data.shape[1]
        if rendered > MAX_SAMPLES:
            raise ValueError('单版展开事件超过 800 万采样值，请分段或改用工作站')
        # 偏移只改变首次进入的相位；跨缝回到文件第零帧，不重复淡入或首发事件。
        if loop and stop > end:
            clip = np.empty((duration, data.shape[1]))
            clip[:len(data)-offset] = data[offset:]
            rest = clip[len(data)-offset:]
            cycles, last = divmod(len(rest), len(data))
            rest[:cycles*len(data)].reshape(cycles, *data.shape)[:] = data
            if last:
                rest[-last:] = data[:last]
        else:
            clip = data[offset:offset+duration].copy()
        clip *= row.get('gain', 1)
        if attack:
            clip[:attack] *= np.arange(attack)[:, None] / attack
        if fade:
            clip[-fade:] *= np.arange(fade-1, -1, -1)[:, None] / fade
        clips.append((start, stop, clip))
        frames, channels = max(frames, stop), max(channels, clip.shape[1])
        log.append(dict(event=row, sha256=hashlib.sha256(file.read_bytes()).hexdigest(), codec=codec,
                        decoded_frames=len(data), end_granule=granule, start=start, stop=stop,
                        offset=offset, fade=fade, fade_in=attack, wraps=(offset+duration-1)//len(data)))
    check_size(frames, channels)
    track = np.zeros((frames, channels))
    for start, stop, clip in clips:
        track[start:stop] += clip
    return rate, track, dict(version=path.name, events=log, frames=frames, **levels(track, rate))


def window(bounds, frames, rate, flag):
    if bounds is None:
        return slice(0, frames)
    a, b = (round(ms*rate/1000) for ms in bounds)
    if not 0 <= a < b <= frames:
        raise ValueError(f'{flag} 的 [{a}, {b}) 帧须在 [0, {frames}) 内（{rate} Hz）')
    return slice(a, b)


def run(args):
    rate = None
    tracks, reports = [], []
    frames = channels = 0
    bed = None
    report = dict(versions=reports, match_ms=args.match_ms, focus_ms=args.focus_ms,
                  listening=LISTENING + '离线排演，非游戏输出。记录首次判断后再揭晓版本。')
    if args.bed:
        rate, bed, *_ = decode(args.bed, args.ffmpeg)
        channels = bed.shape[1]
        report['bed'] = dict(file=args.bed.name, sha256=hashlib.sha256(args.bed.read_bytes()).hexdigest())
    for path in args.versions:
        rate, track, info = render(path, rate, args.ffmpeg)
        frames, channels = max(frames, len(track)), max(channels, track.shape[1])
        check_size(frames * len(args.versions), channels)
        tracks.append(track)
        reports.append(info)
    if bed is not None and len(bed) < frames:
        raise ValueError(f'--bed 至少须覆盖 {frames} 帧，当前为 {len(bed)} 帧')
    focus = window(args.focus_ms, frames, rate, '--focus-ms')
    report.update(rate=rate, frames=frames, channels=channels, focus_frames=[focus.start, focus.stop])
    gains = [1.] * len(tracks)
    if args.match_ms:
        match = window(args.match_ms, min(map(len, tracks)), rate, '--match-ms')
        powers = [rms(track[match]) for track in tracks]
        if not min(powers):
            raise ValueError('--match-ms 内有静音版本，请选各版均有信号的窗口或取消匹配')
        gains = [min(powers)/p for p in powers]

    # 所有试听件等长、同声道数、同一保护增益；背景和音色匹配分开处理。
    order = list(range(len(tracks)))
    random.SystemRandom().shuffle(order)
    previews = {}
    if bed is not None:
        previews['bed'] = np.broadcast_to(bed[:frames], (frames, channels))
    for number, i in enumerate(order, 1):
        label = f'{number:02}'
        solo = np.zeros((frames, channels))
        solo[:len(tracks[i])] = tracks[i]
        if bed is not None:
            reports[i]['mix'] = levels(solo + previews['bed'], rate)
        solo *= gains[i]
        reports[i].update(label=label, match_gain_db=db(gains[i]))
        previews[label+'-solo'] = solo
        if bed is not None:
            previews[label+'-mix'] = solo + previews['bed']
    gain = .95/max(.95, *(peak(data) for data in previews.values()))
    report['preview_gain_db'] = db(gain)
    text = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
    args.out.mkdir(parents=True, exist_ok=False)
    dest = args.out/'listen'
    dest.mkdir()
    for name, data in sorted(previews.items()):
        write_wav(dest/f'{name}.wav', rate, data, gain)
        if args.focus_ms:
            write_wav(dest/f'{name}-focus.wav', rate, data[focus], gain)
    (args.out/'report.json').write_text(text, encoding='utf8')
    print(f'已生成 {len(tracks)} 版离线排演。仅分享 listen；对应关系见 report.json。')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, epilog='同采样率；单版解码、单版展开事件和全部补齐后的目标轨各限 800 万采样值。')
    parser.add_argument('versions', nargs='+', type=Path, help='每版给一段整数 PCM WAV、单流 Vorbis 或 JSON 事件数组（file 必填，at_ms、offset_ms、stop_ms、fade_in_ms、fade_ms、线性 gain 可选，loop=true 整文件循环至指定 stop_ms）')
    parser.add_argument('--ffmpeg', help='解码 Vorbis 的可信本机 FFmpeg，默认查 PATH')
    parser.add_argument('--out', type=Path, required=True, help='新目录，写入匿名试听 WAV 与私有报告')
    parser.add_argument('--bed', type=Path, help='共同背景，从时间零开始，覆盖最长版本')
    parser.add_argument('--focus-ms', nargs=2, type=finite, help='另导出所有版本在同一时间窗的片段（起止毫秒）')
    parser.add_argument('--match-ms', nargs=2, type=finite, help='按共同窗口 RMS 衰减较强的目标，听感音量另核（起止毫秒）')
    args = parser.parse_args()
    try:
        with np.errstate(over='raise', invalid='raise'):
            run(args)
    except FileExistsError:
        parser.error('--out 须指定新目录，不覆盖旧版本')
    except (OSError, EOFError, ValueError, ArithmeticError, struct.error, wave.Error, subprocess.TimeoutExpired) as exc:
        parser.error(f'未完成排演：{exc or "音频数据提前结束"}')
