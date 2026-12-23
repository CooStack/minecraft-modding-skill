"""只读测量最终音效，按触发条件生成复听材料。音色与听感由听者评估。"""
import argparse
import hashlib
import json
import math
import random
import shutil
import struct
import subprocess
import sys
import wave
from pathlib import Path

try:
    import numpy as np
except ImportError:
    print('音效测量需要 NumPy，请选用含 NumPy 的 Python 环境或在音频工作站做等效检查。', file=sys.stderr)
    raise SystemExit(2)


# 只在内存中处理短片段；长录音用工作站按场景分段，另验原始接缝。
MAX_SAMPLES = 8_000_000
LISTENING = ('未试听。先匿名原速听完并记录第一印象，再逐条实听橡皮筋弹响；'
             '仅目标确需的片段例外，否则听到必须退回重做，记录时点并同条件复听。')


def check_size(frames, channels):
    if channels not in (1, 2) or not 0 < frames * channels <= MAX_SAMPLES:
        raise ValueError(f'音轨或序列须为非空单/双声道，帧数 × 声道数上限为 {MAX_SAMPLES}，当前为 {frames} × {channels}；可分段或用工作站核对')


def decode(path, ffmpeg):
    with path.open('rb') as stream:
        head = stream.read(64)
    if head.startswith(b'OggS'):
        # 只接收单一 Vorbis 逻辑流。拒绝截尾、串接及换轨，避免用首包参数解释其他流。
        if head[26:28] != b'\x01\x1e' or head[28:35] != b'\x01vorbis' or len(head) < 58:
            raise ValueError(f'{path.name} 的 Ogg 文件头与单流 Vorbis 格式不符，请核对实际编码')
        channels, rate = struct.unpack_from('<BI', head, 39)
        check_size(1, channels)
        if not rate or path.stat().st_size > MAX_SAMPLES * 4:
            raise ValueError(f'{path.name} 的采样率须大于 0 Hz，Ogg 文件大小上限为 {MAX_SAMPLES * 4} 字节')
        raw = path.read_bytes()
        pos = 0
        while pos < len(raw):
            page = raw[pos:pos+27]
            if len(page) < 27 or page[:5] != b'OggS\0' or page[14:18] != head[14:18]:
                raise ValueError(f'{path.name} 在字节偏移 {pos} 处的 Ogg 页缺损或流编号变化，请核对单流 Vorbis 导出')
            pos += 27
            pos += page[26] + sum(raw[pos:pos+page[26]])
            if pos > len(raw) or bool(page[5] & 4) != (pos == len(raw)):
                raise ValueError(f'{path.name} 的 Ogg 页截断、结束标记缺失或末页后有额外数据，请核对文件完整性')
        decoder = ffmpeg or shutil.which('ffmpeg')
        if not decoder:
            raise ValueError('Vorbis 需已有 FFmpeg，传 --ffmpeg 可执行文件；或用可信解码器转 PCM WAV 复核')
        cmd = [decoder, '-hide_banner', '-v', 'error', '-xerror', '-f', 'ogg', '-i', 'pipe:0',
               '-map', '0:a:0', '-t', str((MAX_SAMPLES // channels + 1) / rate), '-f', 'f32le', 'pipe:1']
        result = subprocess.run(cmd, input=raw, capture_output=True, timeout=30)
        if result.returncode or result.stderr:
            raise ValueError(f'{path.name} 的 Vorbis 解码失败（FFmpeg 退出码 {result.returncode}）：' + result.stderr.decode('utf8', 'replace')[:300])
        data = np.frombuffer(result.stdout, dtype='<f4').reshape(-1, channels)
        check_size(len(data), channels)
        if not np.isfinite(data).all():
            raise ValueError(f'{path.name} 解码后出现 NaN 或无穷采样值，请核对源音频和解码器')
        return rate, data.astype(float), 'Vorbis', 1.0, struct.unpack_from('<q', page, 6)[0]
    with wave.open(str(path), 'rb') as f:
        channels, width, rate, frames, *_ = f.getparams()
        check_size(frames, channels)
        if not rate or width not in (1, 2, 3, 4):
            raise ValueError(f'{path.name} 需要 8/16/24/32 位整数 PCM WAV，采样率须大于 0 Hz')
        raw = f.readframes(frames + 1)
        if len(raw) != frames * width * channels:
            raise ValueError(f'{path.name} 的 WAV 数据截断或采样不完整，预期 {frames * width * channels} 字节，实读 {len(raw)} 字节')
    if width == 3:
        b = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 3).astype(np.int32)
        samples = (b[:, 0] | b[:, 1] << 8 | b[:, 2] << 16) << 8 >> 8
    elif width == 1:
        samples = np.frombuffer(raw, dtype=np.uint8).astype(float) - 128
    else:
        samples = np.frombuffer(raw, dtype=f'<i{width}')
    scale = 2 ** (8 * width - 1)
    return rate, samples.reshape(-1, channels) / scale, f'PCM{8 * width}', 1 - 1 / scale, None


def db(x):
    return round(20 * math.log10(x), 4) if x > 0 else None


def rms(data):
    return float(np.sqrt(np.mean(data * data)))


def peak(data):
    return float(np.max(np.abs(data)))


def region(data, rate, bounds):
    left, right = (round(v * rate / 1000) for v in bounds)
    if not 0 <= left < right <= len(data):
        raise ValueError(f'--cue-ms 或 --match-ms 的时间窗 {bounds} 毫秒对应 [{left}, {right}) 帧，须满足 0 ≤ 起点 < 终点 ≤ {len(data)} 帧（{rate} Hz）')
    return data[left:right]


def levels(data, rate, offset=0):
    p = np.max(np.abs(data), axis=1)
    i = int(p.argmax())
    return dict(peak_dbfs=db(p[i]), rms_dbfs=db(rms(data)),
                peak_ms=round((i + offset) * 1000 / rate, 3) if p[i] else None)


def band_levels(data, rate, bands):
    """按指定时间窗和频带比较信号能量，取各声道功率的平均值。"""
    if not bands:
        return []
    if len(data) < 4:
        raise ValueError(f'--band-hz 需要 --cue-ms 窗口至少含 4 个采样帧，当前为 {len(data)} 帧（{rate} Hz）')
    window = np.hanning(len(data))
    power = np.mean(np.abs(np.fft.rfft(data * window[:, None], axis=0)) ** 2, axis=1)
    power[1:(-1 if len(data) % 2 == 0 else None)] *= 2
    power /= len(data) * np.sum(window**2)
    freq = np.fft.rfftfreq(len(data), 1/rate)
    result = []
    for low, high in bands:
        select = (low <= freq) & (freq < high)
        if not 0 <= low < high <= rate/2 or not select.any():
            raise ValueError(f'--band-hz 须满足 0 ≤ 下限 < 上限 ≤ {rate/2:g} Hz，且 [{low}, {high}) 内须有频点；当前频点间隔 {rate/len(data):g} Hz')
        result.append(dict(hz=[low, high], rms_dbfs=db(math.sqrt(power[select].sum()))))
    return result


def inspect(data, rate, rail, args):
    result = levels(data, rate)
    risks, violations = [], []
    p = np.max(np.abs(data), axis=1)
    if p.max():
        active = np.flatnonzero(p >= p.max() * .05)
        result['span_5pct_ms'] = [round(1000 * int(i) / rate, 3) for i in (active[0], active[-1])]
    else:
        risks.append('全静音：核对导出选区和路由，确认是否有意留白')
    at_rail = np.flatnonzero(np.any((data >= rail) | (data <= -1), axis=1))
    result['rail_frames'] = len(at_rail)
    if len(at_rail):
        result['first_rail_ms'] = round(1000 * int(at_rail[0]) / rate, 3)
        risks.append('触及数字满幅：回查源轨平顶、转码过冲和实际失真')
    if args.peak_limit is not None and p.max() > 0 and 20 * math.log10(p.max()) > args.peak_limit:
        violations.append(f'源文件采样峰值超过 --peak-limit 指定的 {args.peak_limit} dBFS')
    if data.shape[1] == 2 and p.max():
        summed = rms(data.mean(axis=1)) / rms(data)
        result['mono_relative_db'] = db(summed)
        if summed < .5:
            risks.append('折单声道能量大幅下降：查极性、延时和关键层是否消失')
    result['windows'] = []
    for bounds in args.cue_ms:
        clip = region(data, rate, bounds)
        window = levels(clip, rate, round(bounds[0]*rate/1000))
        if window['peak_ms'] is None:
            violations.append(f'--cue-ms 指定的 {bounds} 毫秒窗口内全静音')
        if args.band_hz:
            window['bands'] = band_levels(clip, rate, args.band_hz)
        if data.shape[1] == 2:
            window['mono_rms_dbfs'] = db(rms(clip.mean(axis=1)))
        result['windows'].append(dict(ms=bounds, **window))
    # 用边缘相邻采样的自然跳幅作参照，标出需复听的首尾和接缝。
    if len(data) > 1:
        n = max(2, round(.01 * rate))
        steps = np.concatenate([np.diff(data[:n], axis=0), np.diff(data[-n:], axis=0)])
        baseline = np.quantile(np.abs(steps), .99, axis=0)
        gaps = [data[0] - data[-1]] if args.loop else [data[0], data[-1]]
        result['edge_step'] = [round(peak(g), 6) for g in gaps]
        result['local_step_p99'] = baseline.round(6).tolist()
        if any(np.any(np.abs(g) > np.maximum(.005, baseline * 3)) for g in gaps):
            risks.append('接缝跳变：复听多轮拼接' if args.loop else '边界跳变：复听首尾点击或硬切')
    result.update(review=risks, violations=violations)
    return result


def sequence(data, rate, args):
    if not args.loop and args.repeat_ms is None:
        return data, None
    step = len(data) if args.loop else round(rate * args.repeat_ms / 1000)
    if step <= 0:
        raise ValueError(f'--repeat-ms 以毫秒计，按 {rate} Hz 取整后的触发间隔须至少为 1 帧')
    frames = len(data) + step * (args.count - 1)
    check_size(frames, data.shape[1])
    # 先求无限脉冲列的前缀和，再减去第 count 次以后的重复项，避免密集叠播的二次开销。
    out = np.zeros((frames, data.shape[1]))
    out[:len(data)] = data
    end = frames - frames % step
    blocks = out[:end].reshape(-1, step, data.shape[1])
    np.cumsum(blocks, axis=0, out=blocks)
    if end < frames:
        out[end:] += out[end-step:frames-step]
    limit = args.count * step
    if limit < frames:
        out[limit:] -= out[:-limit].copy()
    return out, step


def write_wav(path, rate, data, gain):
    with wave.open(str(path), 'wb') as out:
        out.setparams((data.shape[1], 2, rate, 0, 'NONE', ''))
        out.writeframes(np.rint(data * gain * 32767).astype('<i2').tobytes())


def run(args):
    inputs = [args.input] + ([args.compare] if args.compare else [])
    tracks, reports = {}, []
    rate, bed = None, None
    if args.bed:
        rate, bed, *_ = decode(args.bed, args.ffmpeg)
    sources = []
    for path in inputs:
        hz, data, codec, rail, granule = decode(path, args.ffmpeg)
        if rate is not None and rate != hz:
            raise ValueError(f'{path.name} 为 {hz} Hz，其他输入为 {rate} Hz；请先高质量重采样到同一采样率')
        rate = hz
        info = inspect(data, rate, rail, args)
        info.update(file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest(), codec=codec,
                    channels=data.shape[1], frames=len(data), duration_ms=round(len(data)*1000/rate, 3))
        if granule is not None:
            info['end_granule'] = granule
            if granule != len(data):
                info['review'].append('末页位置与解码帧数不同：复核解码器首尾处理，循环以目标端为准')
        reports.append(info)
        sources.append(data)
    gains = [1.] * len(sources)
    if args.match_ms:
        powers = [rms(region(data, rate, args.match_ms)) for data in sources]
        if not min(powers):
            raise ValueError('--match-ms 窗口内至少一轨全静音，请选两轨都有信号的区间匹配 RMS')
        gains = [min(powers) / power for power in powers]
    order = list(range(len(sources)))
    random.SystemRandom().shuffle(order)
    for label, idx in zip('AB', order):
        data, info = sources[idx], reports[idx]
        info.update(label=label, match_gain_db=db(gains[idx]))
        tracks[label + '-solo'] = data * gains[idx]
        if data.shape[1] == 2:
            tracks[label + '-mono'] = tracks[label + '-solo'].mean(axis=1, keepdims=True)
        seq, step = sequence(data, rate, args)
        if step is not None:
            info['sequence'] = dict(count=args.count, step_frames=step, **levels(seq, rate))
            if peak(seq) >= 1:
                info['review'].append('原电平叠播达到满幅：复核并发、尾长和总线余量')
            tracks[label + '-sequence'] = seq * gains[idx]
        if bed is not None:
            if len(bed) < len(seq):
                raise ValueError(f'--bed 从首触发起须覆盖完整序列，至少 {len(seq)} 帧（{rate} Hz），当前 {len(bed)} 帧；工具不自动循环或补静音')
            # 单声道与立体声相加时复制到左右声道。测原电平，试听另用明确选择的匹配增益。
            backing = bed[:len(seq)]
            mix = seq + backing
            info['mix'] = levels(mix, rate)
            if peak(mix) >= 1:
                info['review'].append('原电平混合达到满幅：查目标与背景的峰值叠加')
            for window in info['windows']:
                bed_clip = region(backing, rate, window['ms'])
                window['bed_rms_dbfs'] = db(rms(bed_clip))
                if args.band_hz:
                    window['bed_bands'] = band_levels(bed_clip, rate, args.band_hz)
            tracks[label + '-mix'] = seq * gains[idx] + backing
            tracks['bed'] = bed[:max(len(seq), len(tracks.get('bed', ())))]
    report = dict(rate=rate, mode='loop' if args.loop else 'repeat' if args.repeat_ms else 'single',
                  match_ms=args.match_ms, peak_limit=args.peak_limit, clips=reports,
                  listening=LISTENING + '参考 review 的提示复听音色、同步和遮蔽，另核对实机表现。')
    if args.compare:
        report['input_minus_compare_ms'] = round(1000*(len(sources[0])-len(sources[1]))/rate, 3)
    if bed is not None:
        report['bed'] = dict(file=args.bed.name, sha256=hashlib.sha256(args.bed.read_bytes()).hexdigest())
    if args.out:
        # 全组试听件统一保护衰减，保留叠加或相消造成的电平差异。
        gain = .95 / max(.95, *(peak(t) for t in tracks.values()))
        report['preview_gain_db'] = db(gain)
        report['preview'] = sorted(tracks)
        dest = args.out / 'listen'
        args.out.mkdir(parents=True, exist_ok=False)
        dest.mkdir()
        for name in sorted(tracks):
            write_wav(dest / f'{name}.wav', rate, tracks[name], gain)
        (args.out / 'report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(report, ensure_ascii=False, allow_nan=False))
    return int(any(clip['violations'] for clip in reports))


def finite(text):
    value = float(text)
    if not math.isfinite(value):
        raise argparse.ArgumentTypeError('参数必须为有限数值')
    return value


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path, help='单/双声道整数 PCM WAV 或单流 Ogg Vorbis；每轨或序列最多 800 万采样值（含全部声道）')
    p.add_argument('--ffmpeg', help='本机可信 FFmpeg 路径，解码 Vorbis 时默认查 PATH')
    p.add_argument('--cue-ms', type=finite, nargs=2, action='append', default=[], metavar=('START', 'END'),
                   help='应有信号的时间窗（起止毫秒，左闭右开），可重复')
    p.add_argument('--band-hz', type=finite, nargs=2, action='append', default=[], metavar=('LOW', 'HIGH'),
                   help='统计每个 --cue-ms 窗内的频带能量（下限、上限，Hz，左闭右开），可重复')
    p.add_argument('--peak-limit', type=finite, help='约定的源文件采样峰值上限 dBFS')
    mode = p.add_mutually_exclusive_group()
    mode.add_argument('--loop', action='store_true', help='整段首尾直接拼接，复查循环接缝')
    mode.add_argument('--repeat-ms', type=finite, help='相邻触发起点间隔（毫秒），取整后至少 1 个采样帧，保留重叠尾音')
    p.add_argument('--count', type=int, help='--loop 或 --repeat-ms 的模拟次数，至少 2 次，默认 4 次')
    p.add_argument('--bed', type=Path, help='同采样率背景轨，按原电平从首触发起覆盖整个序列')
    p.add_argument('--compare', type=Path, help='同采样率的对照音效，试听件随机标 A/B')
    p.add_argument('--match-ms', type=finite, nargs=2, metavar=('START', 'END'),
                   help='配合 --compare 和 --out，按该窗 RMS 衰减较强的试听件（起止毫秒，左闭右开），听感音量另行核对')
    p.add_argument('--out', type=Path, help='新建目录写入 JSON 报告和匿名试听 WAV；默认仅打印 JSON')
    args = p.parse_args()
    if args.band_hz and not args.cue_ms:
        p.error('--band-hz 需指定 --cue-ms')
    if args.count is not None and (args.count < 2 or not args.loop and args.repeat_ms is None):
        p.error('--count 至少 2，需与 --loop 或 --repeat-ms 同用')
    args.count = args.count or 4
    if args.match_ms and not (args.compare and args.out):
        p.error('--match-ms 需要 --compare 和 --out')
    try:
        return run(args)
    except (OSError, EOFError, ValueError, OverflowError, struct.error, wave.Error, subprocess.TimeoutExpired) as exc:
        if isinstance(exc, FileExistsError):
            p.error(f'{exc.filename} 已存在，请用 --out 指定新目录')
        if isinstance(exc, (EOFError, wave.Error)):
            p.error(f'音频读取失败，请核对 WAV 或 Ogg Vorbis 文件完整性：{str(exc) or "数据提前结束"}')
        p.error(f'未完成测量：{exc}')


if __name__ == '__main__':
    sys.exit(main())
