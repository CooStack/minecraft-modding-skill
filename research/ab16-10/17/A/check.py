from collections import Counter
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import ZipFile

from PIL import Image, ImageOps


def reference(jar, name):
    binding = json.loads(jar.read(f'assets/minecraft/items/{name}.json'))['model']
    assert binding['type'] == 'minecraft:model' and set(binding) == {'type', 'model'}
    model_id = binding['model'].removeprefix('minecraft:')
    model = json.loads(jar.read(f'assets/minecraft/models/{model_id}.json'))
    assert model['parent'] in ('minecraft:item/generated', 'minecraft:item/handheld')
    assert set(model['textures']) == {'layer0'}
    path = 'assets/minecraft/textures/' + model['textures']['layer0'].removeprefix('minecraft:') + '.png'
    assert path + '.mcmeta' not in jar.namelist()
    with Image.open(BytesIO(jar.read(path))) as image:
        assert image.size == (16, 16)
        return image.convert('RGBA')


def matrix(image):
    light = ImageOps.grayscale(image)
    pixels = {(x, y): image.getpixel((x, y)) for y in range(16) for x in range(16)}
    ink = {point for point, color in pixels.items() if color[3]}
    outer = {(x,y) for x,y in ink if not {(x-1,y),(x+1,y),(x,y-1),(x,y+1)} <= ink}
    usage = Counter(pixels[point] for point in ink)
    colors = sorted(usage, key=lambda c:(299*c[0]+587*c[1]+114*c[2],c))
    keys = dict(zip(colors,'123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'))
    outer_usage = Counter(pixels[point] for point in outer)
    yield f'{image.mode} {image.size} 边界 {image.getbbox()} 可见 {len(ink)} 外缘 {len(outer)}'
    yield ' '.join(f'{keys[c]}=#{c[0]:02X}{c[1]:02X}{c[2]:02X}×{usage[c]}' for c in colors)
    yield '外缘色格数 '+ ' '.join(f'{keys[c]}×{outer_usage[c]}' for c in colors if outer_usage[c])
    for y in range(16):
        row = [(x,y) for x in range(16)]
        exact = ''.join(keys[pixels[point]] if point in ink else '.' for point in row)
        gray = ''.join(str(light.getpixel(point)//26) if point in ink else '.' for point in row)
        boundary = ''.join(keys[pixels[point]] if point in outer else ('+' if point in ink else '.') for point in row)
        yield f'{exact}  {gray}  {boundary}'


def contact(images):
    panel = Image.new('RGB', (8*84, 5*4*68))
    for phase, color in enumerate(('#8c8c8c','#c6c6c6','#353842','#8c8c8c','#8c8c8c')):
        top = phase*4*68
        panel.paste(color, (0,top,panel.width,top+4*68))
        for i, source in enumerate(images):
            image = source
            if phase >= 3:
                image = (ImageOps.grayscale(source).convert('RGBA') if phase == 3
                         else Image.new('RGBA', (16,16), '#25272e'))
                image.putalpha(source.getchannel('A'))
            x,y = i%8*84, top+i//8*68
            panel.paste(image, (x+2,y+25), image)
            large = image.resize((64,64),Image.Resampling.NEAREST)
            panel.paste(large, (x+18,y+2), large)
    return panel


def main(bundle):
    out = Path(__file__).resolve().parent
    ids = (out.parent/'ids.txt').read_text(encoding='utf-8').split()
    topics = (out.parent/'topics.txt').read_text(encoding='utf-8').split()
    assert len(ids) == len(topics) == 16
    lines = ['同题先自绘再参照。三列为原色代号、明度十分位、外缘颜色（+ 为内部）。']
    frames = []
    with ZipFile(bundle) as jar:
        assert json.loads(jar.read('version.json'))['id'] == '26.4'
        for i, (name, topic) in enumerate(zip(ids, topics, strict=True), 1):
            path = out/f'{i:02}.png'
            with Image.open(path) as png:
                assert (png.format,png.mode,png.size) == ('PNG','RGBA',(16,16))
                assert set(png.getchannel('A').getdata()) == {0,255}
                artwork = png.copy()
            target = reference(jar,name)
            assert artwork.tobytes() != target.tobytes()
            frames.extend((artwork,target))
            lines.extend(('', f'{i:02} {topic} {name}', f'SHA256 {sha256(path.read_bytes()).hexdigest()}',
                          *matrix(artwork), '原版', *matrix(target)))
    assert len({frame.tobytes() for frame in frames[::2]}) == 16
    (out/'self-check.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    contact(frames).save(out/'self-check.png')


if __name__ == '__main__':
    main(sys.argv[1])
