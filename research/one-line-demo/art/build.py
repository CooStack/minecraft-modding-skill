"""用 Pillow、NumPy 和支持 libvorbis 的 FFmpeg 重绘雨铃并合成声音。"""
import os
from pathlib import Path
import subprocess

import numpy as np

from PIL import Image

assets = Path(__file__).resolve().parents[1] / 'src/main/resources/assets/rainbell'
colors = dict(zip('kbcgwhstam', ['#172134', '#713b36', '#cd7141', '#ffb957', '#fff1b9',
                                '#123e49', '#196668', '#29aaa0', '#6bf5d5', '#dbfff3']))
sprite = Image.new('RGBA', (32, 32))
# 每行从左侧偏移量起逐格着色，句点为透明孔。
rows = [
    (20,'kkkkk'),
    (19,'kgwgcck'),
    (18,'kgckkkbk'),
    (18,'kck..kck'),
    (16,'kkbbkkck'),
    (14,'kkgwwgcbk'),
    (12,'kkcggccbbkk'),
    (11,'kgwwwgggcccbk'),
    (10,'kgwgcccccggcbk'),
    (9,'kgwgcbbssbcgcbk'),
    (9,'kwgcbstaatsbcbk'),
    (8,'kgwgcstamatsbbbk'),
    (8,'kgccbbstaatshhbk'),
    (7,'kccggcbssshhsscbk'),
    (6,'kgwwggccbbhhssscbk'),
    (5,'kgwccbbcgccbbhsscbk'),
    (5,'kcbkkkbbccggccbhsbk'),
    (6,'kkshhhkkbbccggcccbk'),
    (8,'kkhhkgckkkbbcgccbk'),
    (10,'kkkwgcbhhkkbbcbbk'),
    (12,'kgcbhhhhskkbbk'),
    (11,'kgckkkkkkkkkk'),
    (10,'kgck'),
    (8,'kkcbkk'),
    (7,'kmattsk'),
    (6,'kmatttssk'),
    (5,'kmatmatshk'),
    (4,'kattmashk'),
    (3,'kattathk'),
    (4,'ktatshk'),
    (5,'ksshk'),
    (6,'kkk'),
]
for y, (left, row) in enumerate(rows):
    for x, char in enumerate(row, left):
        if char != '.':
            sprite.putpixel((x, y), (*bytes.fromhex(colors[char][1:]), 255))
texture = assets / 'textures/item/rainbell.png'
texture.parent.mkdir(parents=True, exist_ok=True)
sprite.save(texture)
sprite.resize((256, 256), Image.Resampling.NEAREST).save(Path(__file__).with_name('preview.png'))

# 同一五声音阶的三种问答句。稍微失谐的两条基频产生拍音，高频先衰减。
ffmpeg = os.environ.get('FFMPEG', 'ffmpeg')
rate = 44100
clock = np.arange(round(2.35 * rate)) / rate
for index, notes in enumerate([(74, 81, 83), (86, 81, 76), (78, 83, 81, 86)], 1):
    mix = np.zeros_like(clock)
    for note, start, gain in zip(notes, (0, .159, .418, .543), (1, .68, .8, .44)):
        t = np.maximum(0, clock - start)
        phase = 2 * np.pi * 440 * 2 ** ((note - 69) / 12) * t
        for partial, level, decay in [(1, .74, .48), (1.002, .26, .42), (2.013, .27, .26),
                                      (2.71, .18, .16), (4.18, .09, .09), (6.33, .05, .018)]:
            mix += gain * level * np.sin(partial * phase) * np.exp(-t / decay) * (1 - np.exp(-550 * t))
    mix *= .55 / np.max(np.abs(mix)) * np.clip((clock[-1] - clock) / .24, 0, 1)
    output = assets / f'sounds/chime_{index}.ogg'
    output.parent.mkdir(exist_ok=True)
    subprocess.run([ffmpeg, '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(rate), '-ac', '1',
                    '-i', '-', '-c:a', 'libvorbis', '-q:a', '6', str(output)],
                   input=mix.astype('<f4').tobytes(), check=True)
