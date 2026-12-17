from collections import Counter
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import ZipFile

from PIL import Image, ImageOps


def reference(archive, name):
    definition = json.loads(archive.read(f'assets/minecraft/items/{name}.json'))['model']
    assert definition['type'] == 'minecraft:model' and set(definition) == {'type', 'model'}
    model_id = definition['model'].removeprefix('minecraft:')
    model = json.loads(archive.read(f'assets/minecraft/models/{model_id}.json'))
    assert model['parent'] in ('minecraft:item/generated', 'minecraft:item/handheld')
    assert set(model['textures']) == {'layer0'}
    texture = model['textures']['layer0'].removeprefix('minecraft:')
    png_path = f'assets/minecraft/textures/{texture}.png'
    assert png_path + '.mcmeta' not in archive.namelist()
    with Image.open(BytesIO(archive.read(png_path))) as image:
        assert image.size == (16, 16)
        return image.convert('RGBA')


def matrix(image):
    gray = ImageOps.grayscale(image)
    usage = Counter(c for c in image.getdata() if c[3])
    colors = sorted(usage, key=lambda c: (299*c[0]+587*c[1]+114*c[2], c))
    char = dict(zip(colors, '123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'))
    yield f'{image.size} 边界 {image.getbbox()}，可见 {sum(usage.values())} 格'
    yield ' '.join(f'{char[c]}=#{c[0]:02x}{c[1]:02x}{c[2]:02x}/{c[3]}×{usage[c]}' for c in colors)
    for y in range(16):
        row = [image.getpixel((x, y)) for x in range(16)]
        exact = ''.join(char.get(c, '.') for c in row)
        light = ''.join(str(gray.getpixel((x, y))//26) if c[3] else '.' for x, c in enumerate(row))
        form = ''.join('#' if p[3] else '.' for p in row)
        yield f'{exact}  {light}  {form}'


def contact(images):
    sheet = Image.new('RGB', (8*85, 5*4*68))
    for phase, color in enumerate(('#8b8b8b', '#c6c6c6', '#363942', '#8b8b8b', '#8b8b8b')):
        top = phase*4*68
        sheet.paste(color, (0, top, sheet.width, top+4*68))
        for i, original in enumerate(images):
            image = original
            if phase >= 3:
                image = (ImageOps.grayscale(original).convert('RGBA') if phase == 3
                         else Image.new('RGBA', (16, 16), '#252830'))
                image.putalpha(original.getchannel('A'))
            x, y = i%8*85, top+i//8*68
            sheet.paste(image, (x+2, y+25), image)
            enlarged = image.resize((64, 64), Image.Resampling.NEAREST)
            sheet.paste(enlarged, (x+19, y+2), enlarged)
    return sheet


def main(bundle):
    folder = Path(__file__).resolve().parent
    ids = (folder.parent/'ids.txt').read_text(encoding='utf-8').split()
    topics = (folder.parent/'topics.txt').read_text(encoding='utf-8').split()
    assert len(ids) == len(topics) == 16
    entries = ['每题先列自绘，再列原版。三列为颜色代号、明度十分位及剪影。']
    frames = []
    with ZipFile(bundle) as archive:
        assert json.loads(archive.read('version.json'))['id'] == '26.4'
        for index, (name, topic) in enumerate(zip(ids, topics, strict=True), 1):
            path = folder/f'{index:02}.png'
            target = reference(archive, name)
            with Image.open(path) as png:
                assert (png.format, png.mode, png.size) == ('PNG', 'RGBA', (16, 16))
                assert set(png.getchannel('A').getdata()) == {0, 255}
                assert png.tobytes() != target.tobytes()
                artwork = png.copy()
            frames.extend((artwork, target))
            entries.extend(('', f'{index:02} {topic} {name}', f'SHA256 {sha256(path.read_bytes()).hexdigest()}',
                            *matrix(artwork), '原版', *matrix(target)))
    assert len({image.tobytes() for image in frames[::2]}) == 16
    (folder/'self-check.txt').write_text('\n'.join(entries)+'\n', encoding='utf-8')
    contact(frames).save(folder/'self-check.png')


if __name__ == '__main__':
    main(sys.argv[1])
