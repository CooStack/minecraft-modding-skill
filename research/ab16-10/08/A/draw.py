from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import ZipFile

from PIL import Image, ImageColor, ImageOps


def draw(rows, definition):
    rows = rows.strip().splitlines()
    assert len(rows) <= 16 and all(len(row) <= 16 for row in rows), rows
    palette = {k: (*ImageColor.getrgb('#' + v), 255)
               for k, v in (entry.split(':') for entry in definition.split())}
    palette['.'] = (0, 0, 0, 0)
    canvas = Image.new('RGBA', (16, 16))
    canvas.putdata([palette[c] for r in rows + [''] * (16 - len(rows))
                    for c in r.ljust(16, '.')])
    return canvas


def sprites():
    # 熟鱼的眼在左下，窄尾柄通向右上。鳕鱼厚头，鲑鱼尾叉更深。
    yield draw('''
.
............xx
...........xhx
..........xhmx
......dx.xhmmdx
.....dmmdmdddxx
....dmhmMmmx
....xhhMMmdd
...dhhMMmddx
..dhMmMMddx
..dlLMmdddx
..dieddmmx
..dLMmmmxx
...dlmxxx
....xxx
''', 'x:63422c d:98603a m:c48a4f M:e0ac70 h:f6d29b l:ddbd87 L:edcc98 e:a78555 i:4b3328')

    yield draw('''
.
............xx
...........xox
..........xorr
.......d.xorodx
......xrdmrrddx
.....xrmmmmrxx
....xrhMmroxx
....xmMmhMrd
...xhhMMrodx
...xmMmordx
..xeimrddx
..xmhrrxx
..drdxx
...xxx
''', 'x:63382b d:92503a r:bb6348 o:d58160 m:df916d M:efa27f h:ffc7a0 e:f2b48a i:482d29')

    # M 和 P 保留成对的薄羊排、厚猪排部件掩码。熟态另外重排肉面亮簇。
    mutton = '''
.
.
...........xx
.........xxFfx
........xFfMmdx
......xxFhmMmdx
.....xFfhmmMddx
....xFhmhMmddx
...xfhMmhmddx
..xFhMdhmddx
..xfhMmmdxx
..xBfMdxx
..xBbxx
..xxBfx
....xxx
'''
    yield draw(mutton, 'x:843f3f d:b55252 m:cb6262 M:de7974 h:ef9590 f:f1b3a7 F:ffcfbd b:c68e81 B:e6c3ab')
    yield draw(mutton.replace('hmhM','hMmM').replace('Mdhm','MdMm'),
               'x:653a29 d:995034 m:b86742 M:d48554 h:e6a571 f:dba57b F:f5c998 b:a37d60 B:d8b594')

    pork = '''
.
.
.........xxxxx
.......xxFFfmmx
......xFfhhmMdx
.....xFhmhMmdx
....xfMhmMhMmdx
...xFhmMffMmddx
..xFhhMmMmdmddx
..xFhmMhmMdddx
..xfhMMmmdddxx
..xbmmdmddxx
...xFfmdxx
....xxxxx
.
'''
    yield draw(pork, 'x:96544f d:c57772 m:e18e87 M:eca19a h:f7b5a7 f:f8c9b5 F:ffdfc5 b:e3a18e')
    yield draw(pork.replace('MffM','MfMM').replace('MhmM','MMmM'),
               'x:61392a d:925934 m:b57449 M:cf8b58 h:e2a76c f:e4ba8b F:f8d6aa b:c19a70')

    # 碗的足和正面共用一种投影。每碗内容前面都由一条连续的近沿承托。
    bowl_side = '''..sLmmmooooms
...sLmmmmmos
....sommoss
......ssss
.
.
.
'''
    wood = ' s:483028 o:73503b m:916340 L:b38357'
    yield draw('''
.
.
.
........ss
.....ssswSss
...srrhwHSWrs
..sRrpWWhHtrrs
..sHhrwgtppHrs
..ssLmmrrmssss
''' + bowl_side, 'r:9a542c R:ba6938 H:e68846 t:bf7239 p:eec585 w:baa474 W:e5cf96 h:ffd5a4 S:eaccab g:637640'+wood)

    yield draw('''
.
.
...........xsx
..........xsLsx
.........xslmsx
........xslmsx
.......xlLmsx
......xlmmsx
.....xglmsx
....xglLmx
...xglLmxx
..xGlglmx
..xGlmmx
..xBxBxx
...x.xx
''', 'x:5d422f s:846041 m:9b7652 g:b48b61 l:d5b58a L:f1d9a9 G:e1c799 B:b38d72')

    yield draw('''
.
......xxxx
..xx.xmclmx.xx
..xmxlLclmmxmx
...xmLllccmmx
...xxLLlclmx
....xLllmcmx
....xLlcmmx
....xLclccx
...xlLLmmcmx
...xLLlcmcmmx
..xlLlcmmccmmx
..xmcmxxmcmmlx
..xxmx..xxmxx
...xx.....xx
''', 'x:684833 m:a67754 c:bc9064 l:d7b187 L:e9c89e')

    yield draw('''
.
.
..........xx
.........xlmx
.......xxlMmxx
......xlMmlgdx
.....xmMlmggx
....xlMggGgddx
....xmMmgmmddx
...xlMlgmgddx
..xMmlggGmdx
..xmlmgmmxx
...xmddxxx
...xxddx
....xxx
''', 'x:684432 d:945736 m:a75e3e M:c17349 l:d89262 g:6e7449 G:92975a')

    # 毒性斑和皮孔附着在同一个块茎上。两张的外形一致。
    potato = '''
.
.
.
.......xxx
.....xxfffx
....xflLlfmx
...xflLgllmxx
...xfLlmplmMmx
..xflLcllmMmmdx
..xflggglmMpmdx
..xmlGlmMmmdmx
...xmmlMMmdmdx
...xdmmmdmdxx
....xddmddx
.....xxxxx
'''
    yield draw(potato, 'x:625437 f:a79860 l:c4be7c L:d7cd89 m:8b9651 M:a3a461 p:5e653f c:ad9f54 d:777246 g:76934c G:93aa61')
    yield draw(potato, 'x:725235 f:b58b4e l:d1a760 L:f1c67b m:b28446 M:c79451 p:8c6539 c:c69a55 d:946739 g:d4a85e G:e2b568')

    yield draw('''
.
.
.
.
......sssss
....ssPgmmsss
...sPPTPgHWrrs
..sHpWPtHTWWrrs
..ssHptHWtHsss
''' + bowl_side, 'r:774535 H:b97544 P:b67755 p:975e45 T:e0bd89 t:ac794f W:ead0a4 g:977858'+wood)

    yield draw('''
.
.
.
.
......sssss
....ssmmrosss
...srrggvhrqrs
..sjjrhhrrqrqqs
..ssjjrrqrqsss
''' + bowl_side, 'r:bc3443 h:ee6366 q:872c39 j:d7454c g:657747 v:91a251'+wood)

    yield draw('''
.
.
......xxxx
....xxffmfxx
...xflLlmfmmx
..xflLllkmlmdx
..xlfkllflmmdx
..xLlkklmkmlmdx
..xflMllfmmmdx
..xfllmklfmddx
...xmkklmkmdx
...xfmmmlmddx
....xmdmdxx
.....xxxxx
''', 'x:815431 d:a16d3a m:bb884d M:d99c51 f:d7a25c l:e7b971 L:f4c980 k:744329')

    yield draw('''
.
.
......xxxxx
....xxFFfFfxx
...xFfhhhhhfFx
..xFhlLlLllhfFx
..xflLlhlHlmhmx
..xFhlHlhhlmhFx
..xFhlhmmhmmmFx
..xFfmhmmmmofFx
..xMFfmmoonfmx
...xndFfFfFddx
....xdddddddxx
.....xxxxxxxx
''', 'x:6a3c24 d:995a2b n:b47437 o:c56b24 m:d77b2b M:d59850 h:e88c2b H:f6a739 l:f1a143 L:ffb54d f:e7ae62 F:f8c983')


def panel(images, columns):
    # 每组依次排列原色中灰、原色浅底、原色深底、灰阶和剪影。
    lines = (len(images) + columns - 1) // columns
    line_height = 68
    cell_width = 88
    backgrounds = ['#898989', '#c6c6c6', '#353942', '#898989', '#898989']
    contact = Image.new('RGB', (columns * cell_width, len(backgrounds) * lines * line_height))
    for section, background in enumerate(backgrounds):
        top = section * lines * line_height
        contact.paste(background, (0, top, contact.width, top + lines * line_height))
        for i, image in enumerate(images):
            if section >= 3:
                alpha = image.getchannel('A')
                image = (ImageOps.grayscale(image).convert('RGBA') if section == 3
                         else Image.new('RGBA', image.size, '#27282c'))
                image.putalpha(alpha)
            x, y = (i % columns) * cell_width, top + (i // columns) * line_height
            contact.paste(image, (x + 2, y + 26), image)
            zoom = image.resize((64, 64), Image.Resampling.NEAREST)
            contact.paste(zoom, (x + 21, y + 2), zoom)
    return contact


def matrix(name, image):
    colors = sorted({image.getpixel((x, y)) for x in range(16) for y in range(16)
                     if image.getpixel((x, y))[3]},
                    key=lambda c: (299*c[0] + 587*c[1] + 114*c[2], c))
    keys = '123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
    mapping = dict(zip(colors, keys, strict=False))
    light = ImageOps.grayscale(image)
    rows = [name, f'{image.mode} {image.size} bbox={image.getbbox()}']
    rows.append(' '.join(f'{mapping[c]}=#{c[0]:02X}{c[1]:02X}{c[2]:02X}/{c[3]}' for c in colors))
    for y in range(16):
        row = [image.getpixel((x, y)) for x in range(16)]
        codes = ''.join(mapping.get(c, '.') for c in row)
        gray = ''.join(str(min(light.getpixel((x, y)) // 26, 9)) if c[3] else '.'
                       for x, c in enumerate(row))
        silhouette = ''.join('#' if c[3] else '.' for c in row)
        rows.append(f'{codes}  {gray}  {silhouette}')
    return '\n'.join(rows)


def main(jar=None):
    here = Path(__file__).resolve().parent
    topics = (here.parent / 'topics.txt').read_text(encoding='utf-8').split()
    images = list(sprites())
    assert len(topics) == len(images) == 16
    assert len({im.tobytes() for im in images}) == 16
    report = ['色值代号、明度十分位、剪影，均从最终 PNG 回读。']
    saved = []
    for i, (name, image) in enumerate(zip(topics, images, strict=True), 1):
        path = here / f'{i:02}.png'
        image.save(path)
        with Image.open(path) as png:
            png.load()
            assert (png.format, png.mode, png.size) == ('PNG', 'RGBA', (16, 16))
            assert set(png.getchannel('A').getdata()) == {0, 255}
            saved.append(png.copy())
        report.append(matrix(f'{i:02} {name} SHA256={sha256(path.read_bytes()).hexdigest()}', saved[-1]))
    for first, second in [(3, 4), (5, 6), (11, 12)]:
        assert saved[first-1].getchannel('A').tobytes() == saved[second-1].getchannel('A').tobytes()
    panel(saved, 4).save(here / 'self-check.png')

    if jar:
        near = ('cod salmon beef cooked_beef chicken cooked_chicken rabbit cooked_rabbit '
                'bowl suspicious_stew baked_potato carrot beetroot bread cake leather feather spider_eye').split()
        excluded = (here.parent / 'ids.txt').read_text(encoding='utf-8').split()
        assert set(near).isdisjoint(excluded)
        refs = []
        with ZipFile(jar) as bundle:
            assert json.loads(bundle.read('version.json'))['id'] == '26.4'
            for name in near:
                with Image.open(BytesIO(bundle.read(f'assets/minecraft/textures/item/{name}.png'))) as png:
                    refs.append(png.convert('RGBA'))
                report.append(matrix(f'近邻 {name}', refs[-1]))
        panel(refs, 6).save(here / 'neighbors.png')
        fish = [refs[0], saved[0], refs[1], saved[1]]
        pairs = [*fish, *saved[2:6], saved[10], saved[11], saved[6], saved[12], saved[13], saved[14], saved[15], refs[8]]
        panel(pairs, 4).save(here / 'paired-check.png')
    (here / 'self-check.txt').write_text('\n\n'.join(report) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main(*sys.argv[1:])
