"""预登记题目、随机排版、锁定左右评分后揭盲。"""
import csv
import hashlib
import json
import secrets
import sys
import tempfile
import zipfile
from io import BytesIO
from pathlib import Path
from statistics import mean

from PIL import Image, ImageColor, ImageDraw

root = Path(__file__).resolve().parent
if sys.argv[1] == 'summary':
    tables = []
    for path in sorted(root.glob('??/results.csv')):
        if int(path.parent.name) < 18:
            continue
        with path.open(encoding='utf8') as source:
            header, *rows = csv.reader(source)
        assert len(rows) == 16
        tables.append(rows)
    with (root / 'total.csv').open('w', encoding='utf8', newline='') as out:
        writer = csv.writer(out)
        writer.writerow(header)
        writer.writerows(row for table in tables for row in table)
    print('轮次/区段 题数 A风格 A美观 A辨识 B风格 B美观 B辨识 主分差 胜 平 负 辨识下降')
    series = [(table[0][0], table) for table in tables]
    series.append(('18起（新画师、新题、离线无参照作画）', [row for table in tables for row in table]))
    for label, data in series:
        if not data:
            continue
        values = [list(map(float, r[3:10])) for r in data]
        print(label, len(data), *(f'{mean(c):.3f}' for c in zip(*values)),
              *[sum(k == ((r[6]>.5)-(r[6]<-.5)) for r in values) for k in (1,0,-1)],
              '身份退步', sum(r[2]<r[5] for r in values))
    sys.exit()
folder = root / sys.argv[1]
style_weight = 1.125 if int(folder.name) >= 8 else 1
folder.mkdir(exist_ok=True)
topics = folder / 'topics.txt'
guide = root.parents[1] / 'references/pixel-art.md'
if not topics.exists():
    names = sys.argv[2].split()
    assert len(set(names)) == len(names) == 16
    guide_bytes = guide.read_bytes()
    version_log = root / 'versions.jsonl'
    guide_version = folder.name
    if version_log.is_file():
        current = json.loads(version_log.read_text(encoding='utf8').splitlines()[-1])
        if hashlib.sha256(guide_bytes).hexdigest() != current['guide']:
            raise ValueError('指南与已验证的安装版本不一致')
        guide_version = current['version']
    topics.write_text(' '.join(names), encoding='utf8')
    (folder / 'guide.md').write_bytes(guide_bytes)
    runs = root / 'runs.json'
    records = json.loads(runs.read_text(encoding='utf8'))
    for group in 'AB':
        label = folder.name + group
        if not any(r['id'] == label for r in records):
            records.append(dict(id=label, group=group, protocol='ab16-10', complete=False,
                                skills='无' if group == 'B' else 'minecraft-modding-guide@'+guide_version, calls=[]))
    runs.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding='utf8')
    sys.exit()

names = topics.read_text(encoding='utf8').split()
ids = (folder / 'ids.txt').read_text(encoding='utf8').split()
assert len(ids) == len(names)
digest = '4c2bf9e253762186ec9d85a4583ace96caa2a82e'
jar = Path(tempfile.gettempdir()) / (digest + '.jar')
assert hashlib.sha1(jar.read_bytes()).hexdigest() == digest
key = folder / 'order.json'
lock = folder / 'scores.txt'
images = {}
with zipfile.ZipFile(jar) as archive:
    for i, item in enumerate(ids):
        texture = f'item/{item}'
        if int(folder.name) >= 19:
            definition = json.loads(archive.read(f'assets/minecraft/items/{item}.json'))['model']
            assert definition['type'].split(':')[-1] == 'model' and not definition.get('tints'), item
            model_id = definition['model'].removeprefix('minecraft:')
            model = json.loads(archive.read(f'assets/minecraft/models/{model_id}.json'))
            assert model['parent'].removeprefix('minecraft:') in ('item/generated', 'item/handheld'), item
            assert set(model['textures']) == {'layer0'}, item
            texture = model['textures']['layer0'].removeprefix('minecraft:')
        reference_path = f'assets/minecraft/textures/{texture}.png'
        if int(folder.name) >= 19:
            assert reference_path + '.mcmeta' not in archive.namelist(), item
        data = archive.read(reference_path)
        images['V', i] = Image.open(BytesIO(data)).convert('RGBA')
        assert images['V', i].size == (16,16), item
hashes = {}
for group in 'AB':
    for i in range(16):
        path = folder / group / f'{i+1:02}.png'
        image = Image.open(path)
        assert image.format == 'PNG' and image.n_frames == 1 and image.size == (16, 16) and image.mode == 'RGBA', path
        assert image.getextrema()[3][1] > 0, path
        images[group, i] = image
        hashes[group + path.stem] = hashlib.sha256(path.read_bytes()).hexdigest()
assert len(set(hashes.values())) == 32
if not key.exists():
    key.write_text(json.dumps(dict(left=''.join(secrets.choice('AB') for _ in names), hashes=hashes)))
record = json.loads(key.read_text())
assert record['hashes'] == hashes
left = record['left']
dual_background = int(folder.name) >= 28
if len(sys.argv) > 2:
    assert (folder / 'blind.png').exists()
    if dual_background:
        assert (folder / 'blind-dark.png').exists()
    rows = sys.argv[2].split('|')
    assert len(rows) == 16
    for row in rows:
        pair, note = row.split(maxsplit=1)
        assert len(pair) == 6 and all(0 <= int(c, 11) <= 10 for c in pair)
    with lock.open('x', encoding='utf8') as out:
        print(*rows, sep='\n', file=out)

backgrounds = {'': ('#999999', 'black')}
if dual_background:
    backgrounds = {'': ('#ededed', 'black'), '-dark': ('#353535', 'white')}
sheets = {suffix: Image.new('RGB', (1488, 576), '#252932') for suffix in backgrounds}
draws = {suffix: ImageDraw.Draw(sheet) for suffix, sheet in sheets.items()}
background_rgb = {suffix: ImageColor.getrgb(background) for suffix, (background, _) in backgrounds.items()}
results = []
if lock.exists():
    rows = lock.read_text(encoding='utf8').splitlines()
for i, name in enumerate(names):
    x, y = i % 4 * 372, i // 4 * 144
    for suffix, (background, foreground) in backgrounds.items():
        draws[suffix].rectangle((x+2,y+2,x+369,y+141), fill=background)
        draws[suffix].text((x+4,y+117), f'{i+1:02}', fill=foreground, font_size=16)
    order = 'AB' if left[i] == 'A' else 'BA'
    if lock.exists():
        pair, note = rows[i].split(maxsplit=1)
        scores = {g: [int(c,11) for c in pair[j*3:j*3+3]] for j,g in enumerate(order)}
        style_delta = scores['A'][0] - scores['B'][0]
        beauty_delta = scores['A'][1] - scores['B'][1]
        delta = (style_weight * style_delta + beauty_delta) / (style_weight + 1)
        results.append([folder.name, name, left[i], *scores['A'], *scores['B'], delta, note])
        print(name, left[i], delta, '身份差',scores['A'][2]-scores['B'][2])
        order = 'AB'
    for j, g in enumerate(order[0]+'V'+order[1]):
        image = images[g,i]
        px = x+8+j*122
        enlarged = image.resize((112,112), Image.Resampling.NEAREST)
        visible = False
        for suffix, (_, foreground) in backgrounds.items():
            sheet = sheets[suffix]
            sheet.paste(enlarged, (px,y+5), enlarged)
            sample = (px+48,y+120,px+64,y+136)
            sheet.paste(image, sample[:2], image)
            visible |= any(pixel != background_rgb[suffix] for pixel in sheet.crop(sample).getdata())
            if g == 'V':
                draws[suffix].text((px+6,y+118), '26.4', fill=foreground, font_size=15)
            elif lock.exists():
                draws[suffix].text((px+24,y+118), g, fill=foreground, font_size=16)
        if dual_background:
            assert visible, (name, g)
stem = 'AVB' if results else 'blind'
for suffix, sheet in sheets.items():
    sheet.save(folder / f'{stem}{suffix}.png')
if results:
    with (folder / 'results.csv').open('w',encoding='utf8',newline='') as out:
        writer = csv.writer(out)
        writer.writerow('轮次 题目 左侧组别 A风格 A美观 A身份 B风格 B美观 B身份 主分差 盲评左右观察'.split())
        writer.writerows(results)
    print('六项均值与主分差',*[mean(col) for col in list(zip(*results))[3:10]])
    print('胜平负',*[sum(k == ((r[9]>.5)-(r[9]<-.5)) for r in results) for k in (1,0,-1)])
