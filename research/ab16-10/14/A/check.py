from collections import Counter
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import ZipFile

from PIL import Image, ImageOps


def inspect(image):
    gray = ImageOps.grayscale(image)
    pixels = [image.getpixel((x, y)) for y in range(16) for x in range(16)]
    counts = Counter(p for p in pixels if p[3])
    colors = sorted(counts, key=lambda color: (299*color[0]+587*color[1]+114*color[2], color))
    keys = dict(zip(colors, '123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'))
    yield f'{image.size} 边界 {image.getbbox()}，可见 {sum(counts.values())} 格'
    yield ' '.join(f'{keys[p]}=#{p[0]:02x}{p[1]:02x}{p[2]:02x}/{p[3]}×{counts[p]}' for p in colors)
    for y in range(16):
        row = pixels[y*16:(y+1)*16]
        exact = ''.join(keys.get(p, '.') for p in row)
        light = ''.join(str(min(gray.getpixel((x, y))//26, 9)) if p[3] else '.' for x, p in enumerate(row))
        alpha = ''.join('#' if p[3] else '.' for p in row)
        yield f'{exact}  {light}  {alpha}'


def complete_reference(bundle, name):
    item = json.loads(bundle.read(f'assets/minecraft/items/{name}.json'))['model']
    assert item['type'] == 'minecraft:model' and set(item) == {'type', 'model'}
    path = item['model'].removeprefix('minecraft:')
    model = json.loads(bundle.read(f'assets/minecraft/models/{path}.json'))
    assert model['parent'] in ('minecraft:item/generated', 'minecraft:item/handheld')
    assert set(model['textures']) == {'layer0'}
    texture = model['textures']['layer0'].removeprefix('minecraft:')
    path = f'assets/minecraft/textures/{texture}.png'
    assert path+'.mcmeta' not in bundle.namelist()
    with Image.open(BytesIO(bundle.read(path))) as image:
        assert image.size == (16, 16)
        return image.convert('RGBA')


def panel(images):
    contact = Image.new('RGB', (4*172, 4*68*5))
    for mode, color in enumerate(('#8b8b8b','#c7c7c7','#353942','#8b8b8b','#8b8b8b')):
        origin = mode*4*68
        contact.paste(color, (0, origin, contact.width, origin+4*68))
        for index, source in enumerate(images):
            image = source
            if mode >= 3:
                image = (ImageOps.grayscale(source).convert('RGBA') if mode == 3
                         else Image.new('RGBA', (16, 16), '#282831'))
                image.putalpha(source.getchannel('A'))
            x, y = index%8*86, origin+index//8*68
            contact.paste(image, (x+2, y+25), image)
            zoom = image.resize((64, 64), Image.Resampling.NEAREST)
            contact.paste(zoom, (x+20, y+2), zoom)
    return contact


def check(jar):
    root = Path(__file__).resolve().parent
    names = (root.parent/'ids.txt').read_text(encoding='utf-8').split()
    topics = (root.parent/'topics.txt').read_text(encoding='utf-8').split()
    assert len(names) == len(topics) == 16
    report = ['每题先列自绘 PNG，再列原版参照。矩阵三列为色值、明度十分位、剪影。']
    frames = []
    with ZipFile(jar) as bundle:
        assert json.loads(bundle.read('version.json'))['id'] == '26.4'
        for i, (topic, name) in enumerate(zip(topics, names, strict=True), 1):
            path = root/f'{i:02}.png'
            with Image.open(path) as image:
                assert (image.format, image.size, image.mode) == ('PNG', (16, 16), 'RGBA')
                assert set(alpha for *_, alpha in image.getdata()) == {0, 255}
                reference = complete_reference(bundle, name)
                assert image.tobytes() != reference.tobytes()
                frames.extend((image.copy(), reference))
            report.extend(('',f'{i:02} {topic} {name}',f'原创 SHA256 {sha256(path.read_bytes()).hexdigest()}',
                           *inspect(frames[-2]), '原版', *inspect(frames[-1])))
    assert len({image.tobytes() for image in frames[::2]}) == 16
    assert frames[12].getchannel('A').tobytes() == frames[14].getchannel('A').tobytes()
    panel(frames).save(root/'self-check.png')
    (root/'self-check.txt').write_text('\n'.join(report)+'\n', encoding='utf-8')


if __name__ == '__main__':
    check(sys.argv[1])
