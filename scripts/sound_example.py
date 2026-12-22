"""生成可拆听的原创音效示例：冰纹向内收紧、扣合一次、余屑落下。参数针对这一镜头。"""
import argparse
from pathlib import Path

from sound_review import np, peak, write_wav


RATE = 48000
LOCK = .46


def render():
    rng = np.random.default_rng(123)
    t = np.arange(round(RATE * 1.65)) / RATE

    def air(center, width, size):
        # 将噪声集中在材料摩擦的频带内。
        f = np.fft.rfftfreq(size, 1/RATE)
        spectrum = np.fft.rfft(rng.standard_normal(size)) * np.exp(-.5*((f-center)/width)**2)
        x = np.fft.irfft(spectrum, n=size)
        return x / np.std(x)

    def ring(start, freq, decay, rise=.0015):
        x = np.maximum(0., t - start)
        envelope = -np.expm1(-x/rise) * np.exp(-x/decay)
        return np.sin(2*np.pi*freq*x) * envelope

    # 收紧时细裂逐渐密集，窄带上移，锁止前快速抽掉底噪，留出短暂空隙。
    sweep = np.clip(t / (LOCK-.036), 0, 1)
    pressure = np.sin(np.pi*sweep**2)**1.6
    pull = pressure * (.026*air(1450, 750, len(t)) + .045*np.sin(2*np.pi*(302*t+970*t**3)))
    for u in np.linspace(.02, 1, 16):
        at = .028 + .36*(1-(1-u)**1.55) + rng.uniform(-.003, .003)
        f = rng.uniform(1280, 2030)*(1+.75*u)
        pull += (.02+.065*u)*(ring(at, f, .009, .0003) + .35*ring(at, f*1.57, .006))

    # 接触与落座共享一个重音，低部的瞬时频率从 291 Hz 沉到 116 Hz。
    x = np.maximum(0., t-LOCK)
    attack = -np.expm1(-x/.00036)
    click = .23*air(2700, 1850, len(t))*attack*np.exp(-x/.0045)
    body = .39*np.sin(2*np.pi*(116*x - 175*.018*np.expm1(-x/.018)))*attack*np.exp(-x/.052)
    body += .15*ring(LOCK+.002, 362, .036) + .09*ring(LOCK, 725, .016)
    # 非整数模态各自衰减；同一材料的小碎片比主体更快失去能量。
    ice = sum(a*ring(LOCK+.001, f, decay) for a, f, decay in
              [(.17, 1168, .21), (.075, 1171.5, .125), (.103, 1928, .13), (.06, 3542, .075)])
    for at, energy in [(.515, .06), (.592, .041), (.71, .032), (.784, .02), (.937, .013)]:
        f = rng.uniform(1950, 3960)
        ice += energy*(ring(at, f, .042) + .43*ring(at, f*1.48, .026))
    ice *= np.clip((t[-1]-t)/.16, 0, 1)

    # 对照只去掉冰质余振，保留拍点和增益。背景单独供复听，不进入成品。
    plain = pull + click + body
    full = plain + ice
    gain = .68 / peak(full)
    bed = .03*air(430, 280, 4*RATE) + .016*air(2400, 1480, 4*RATE)
    # 独立参照：同一扣合时点，试用颗粒逐片受压碎裂，避开原来的扫频与降调振铃。
    stress = np.interp(t, [0, .08, .38, .443, LOCK, .525, .8], [0, 0, .039, 0, 0, .051, 0])
    fracture = stress * air(1750, 1150, len(t))
    fracture += .25*air(310, 240, len(t))*attack*np.exp(-x/.047)
    for delay in np.r_[0., rng.exponential(.038, 52)]:
        n = round((LOCK+delay)*RATE)
        width = round(rng.uniform(.001, .011)*RATE)
        grain = air(rng.uniform(2100, 8600), 1600, width)
        fracture[n:n+width] += grain * np.hanning(width) * (.12*np.exp(-delay/.052))
    return {'seal': full*gain, 'without-ice': plain*gain, 'pull': pull*gain,
            'contact': (body+click)*gain, 'ice': ice*gain, 'bed': bed,
            'fracture': fracture*(.68/peak(fracture))}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path, help='新目录，写入成品、去层对照、独立参照、三条分轨和背景（48 kHz 单声道 WAV）')
    args = parser.parse_args()
    sounds = render()
    args.out.mkdir(parents=True, exist_ok=False)
    for name, audio in sounds.items():
        write_wav(args.out / f'{name}.wav', RATE, audio[:, None], 1.)
