from collections import Counter
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import json
import sys
from zipfile import ZipFile

from PIL import Image, ImageOps


def matrix(image):
    gray = ImageOps.grayscale(image)
    counts = Counter(pixel for pixel in image.getdata() if pixel[3])
    colors = sorted(counts, key=lambda c: (299*c[0]+587*c[1]+114*c[2], c))
    keys = dict(zip(colors, '123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'))
    yield f'{image.size} 边界 {image.getbbox()}，可见 {sum(counts.values())} 格'
    yield ' '.join(f'{keys[p]}=#{p[0]:02x}{p[1]:02x}{p[2]:02x}/{p[3]}×{counts[p]}' for p in colors)
    for y in range(16):
        pixels = [image.getpixel((x, y)) for x in range(16)]
        exact = ''.join(keys.get(p, '.') for p in pixels)
        light = ''.join(str(min(gray.getpixel((x, y))//26, 9)) if p[3] else '.' for x, p in enumerate(pixels))
        shape = ''.join('#' if p[3] else '.' for p in pixels)
        yield f'{exact}  {light}  {shape}'


def reference(archive, name):
    item = json.loads(archive.read(f'assets/minecraft/items/{name}.json'))['model']
    assert item['type'] == 'minecraft:model' and set(item) == {'type', 'model'}
    path = item['model'].removeprefix('minecraft:')
    model = json.loads(archive.read(f'assets/minecraft/models/{path}.json'))
    assert model['parent'] in ('minecraft:item/generated', 'minecraft:item/handheld')
    assert set(model['textures']) == {'layer0'}
    texture = model['textures']['layer0'].removeprefix('minecraft:')
    path = f'assets/minecraft/textures/{texture}.png'
    assert path + '.mcmeta' not in archive.namelist()
    with Image.open(BytesIO(archive.read(path))) as image:
        assert image.size == (16, 16)
        return image.convert('RGBA')


def contact_sheet(frames):
    # 同题先自绘再参照，每份均有原尺寸和整数倍放大。
    page = Image.new('RGB', (8*86, 5*4*68))
    for mode, color in enumerate(('#8b8b8b', '#c7c7c7', '#353942', '#8b8b8b', '#8b8b8b')):
        top = mode * 4 * 68
        page.paste(color, (0, top, page.width, top+4*68))
        for i, source in enumerate(frames):
            image = source
            if mode >= 3:
                image = (ImageOps.grayscale(source).convert('RGBA') if mode == 3
                         else Image.new('RGBA', (16, 16), '#282831'))
                image.putalpha(source.getchannel('A'))
            x, y = i%8*86, top+i//8*68
            page.paste(image, (x+2, y+25), image)
            zoom = image.resize((64, 64), Image.Resampling.NEAREST)
            page.paste(zoom, (x+20, y+2), zoom)
    return page


def check(jar):
    directory = Path(__file__).resolve().parent
    ids = (directory.parent/'ids.txt').read_text(encoding='utf-8').split()
    topics = (directory.parent/'topics.txt').read_text(encoding='utf-8').split()
    assert len(ids) == len(topics) == 16
    log = ['每题先列自绘，再列参照。三列为原色代号、明度十分位、剪影。']
    frames = []
    with ZipFile(jar) as archive:
        assert json.loads(archive.read('version.json'))['id'] == '26.4'
        for i, (topic, name) in enumerate(zip(topics, ids, strict=True), 1):
            path = directory/f'{i:02}.png'
            target = reference(archive, name)
            with Image.open(path) as png:
                assert (png.format, png.size, png.mode) == ('PNG', (16, 16), 'RGBA')
                assert set(png.getchannel('A').getdata()) == {0, 255}
                assert png.tobytes() != target.tobytes()
                image = png.copy()
            frames.extend((image, target))
            log.extend(('', f'{i:02} {topic} {name}', f'SHA256 {sha256(path.read_bytes()).hexdigest()}',
                        *matrix(image), '原版', *matrix(target)))
    assert len({f.tobytes() for f in frames[::2]}) == 16
    assert len({frames[i*2].getchannel('A').tobytes() for i in (1, 8, 9)}) == 1
    (directory/'self-check.txt').write_text('\n'.join(log)+'\n', encoding='utf-8')
    contact_sheet(frames).save(directory/'self-check.png')


if __name__ == '__main__':
    check(sys.argv[1])
