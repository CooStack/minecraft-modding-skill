from collections import Counter
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import ZipFile

from PIL import Image, ImageColor, ImageOps


def sprite(matrix, palette):
    colors = {key: (*ImageColor.getrgb('#' + code), 255)
              for key, code in (entry.split(':') for entry in palette.split())}
    colors['.'] = (0, 0, 0, 0)
    rows = matrix.strip('\n').splitlines()
    assert len(rows) <= 16 and all(len(row) <= 16 for row in rows), rows
    image = Image.new('RGBA', (16, 16))
    image.putdata([colors[c] for row in rows + [''] * (16 - len(rows)) for c in row.ljust(16, '.')])
    return image


def carriers():
    intact = '''
.
.
.
.....sssss
...ssklllkkss
..sllllkllkllks
.sllkkkfffkklls
sklkllfQQQfllks
skllkkfQPQfllks
.sklkkkfffllks
..sskklllkkss
...sskkkkkss
.....sssss
'''
    damaged = '''
.
.
.
.....ssss
..ssskllks..s
.sllllkldsssk
skllkkfffdmks
sklkllfQQQdls
skllkkfQPQflks
.sklkkkfffllks
..sskkllkkss
...sskkkkss
.....ssss
'''
    return intact, damaged


def record(shape, label):
    return sprite(shape, 's:211f25 k:333137 l:444048 d:27262c m:514c52 f:'+label[0]+' Q:'+label[1]+' P:252028')


def inspect_carriers(near):
    intact, damaged = carriers()
    neutral = ('6b6864', '6b6864')
    draft = [record(intact, neutral), record(damaged, neutral)]
    refs = [near[name] for name in ('music_disc_cat', 'music_disc_blocks', 'music_disc_5', 'music_disc_pigstep')]
    lines = ['空白底与四张唱片近邻保留原始画布。以下为色值、明度和剪影。']
    for title, image in zip(('完好空白底','破损空白底','猫','方块','5','猪灵舞步'), draft+refs, strict=True):
        lines.extend((title, matrix(image)))
    return '\n\n'.join(lines)+'\n'


def read_refs(bundle_path, exclusion):
    names = ('music_disc_cat music_disc_blocks music_disc_5 music_disc_pigstep compass_16 iron_horse_armor '
             'diamond_horse_armor golden_helmet iron_boots iron_chestplate brown_bundle lead stick spectral_arrow '
             'fire_charge green_dye magenta_dye armadillo_scute amethyst_shard ward_armor_trim_smithing_template '
             'rib_armor_trim_smithing_template blaze_powder golden_apple').split()
    assert set(names).isdisjoint(exclusion)
    refs = {}
    with ZipFile(bundle_path) as archive:
        assert json.loads(archive.read('version.json'))['id'] == '26.4'
        for name in names:
            with Image.open(BytesIO(archive.read(f'assets/minecraft/textures/item/{name}.png'))) as image:
                assert image.size == (16, 16)
                refs[name] = image.convert('RGBA')
    return refs


def matrix(image):
    rows = [[image.getpixel((x, y)) for x in range(16)] for y in range(16)]
    gray = ImageOps.grayscale(image)
    counts = Counter(c for row in rows for c in row if c[3])
    palette = sorted(counts, key=lambda c: (299*c[0]+587*c[1]+114*c[2], c))
    code = dict(zip(palette, '123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'))
    lines = [f'{image.size} 边界 {image.getbbox()} 可见 {sum(counts.values())} 行宽 {[sum(p[3] > 0 for p in r) for r in rows]}',
             ' '.join(f'{code[c]}=#{c[0]:02X}{c[1]:02X}{c[2]:02X}/{c[3]}×{counts[c]}' for c in palette)]
    for y, row in enumerate(rows):
        colors = ''.join(code.get(c, '.') for c in row)
        light = ''.join(str(min(gray.getpixel((x,y))//26, 9)) if c[3] else '.' for x,c in enumerate(row))
        form = ''.join('#' if c[3] else '.' for c in row)
        lines.append(f'{colors}  {light}  {form}')
    return '\n'.join(lines)


def artwork():
    # 两个高枝汇入较厚的根部。暗侧会隔开邻枝的亮面。
    yield sprite('''
.
.
..........ss
.........sHHs
........sLLmds
...ss...sLLmds
..sHLs.sHLmds
..sLLmsHLmddss
...sLmLHLmdsLds
...sLLHLmdsHLds
....sLLMmdHLds
.....sLmMHLds
.....sdLLmds
......smdss
.......ss
''','s:192c3b d:254955 m:2d6270 L:3c8995 H:72c9c0 M:328094')

    # 模板的箭纹位于正面，暗右折边贯通到窄底。
    yield sprite('''
......sss
.....smmms
.....smhmmss
....smhhmmdsds
....shmmmCCddds
...shmmmCBBCddds
...shmmCBBBBCds
..shmmChBBBBhCds
..smmmhCCBBCCds
.smmhhmmmBBmdds
.smhmmmmmBBdds
.smmmmmddCCdds
.sdmmmmdddddss
..sdmmmdddss
....sdmddds
......ssss
''','s:44292b d:743e3c m:96504b h:b86859 C:8adbd0 B:55aab0')

    # 完好盘的标签留在环槽内，破损盘的缺口另起稿。
    intact, damaged = carriers()
    yield record(intact, ('b98939', 'e4bd5c'))
    yield record(damaged, ('48464b', '666367'))
    yield sprite(intact.replace('fQQQf','fGGQf').replace('fQPQf','fGPQf').replace('kfffll','kfGTll'),
                 's:211f25 k:333137 l:444048 f:3f6268 Q:5494ce G:71bd92 T:4c9197 P:252028')

    # 指南针的下缘比盘面更厚。指向线位于内盘并穿过轴心。
    yield sprite('''
.
.
.....ssssss
...ssHLHLLss
..sHHlmmmlLdds
.sLldddddddlLs
.sLdcccccccdds
.sLdccbAcccdds
.sLdcbbADccdds
.sldcccBcccdds
.sHLlddddmllms
..sHLHLLlmmms
...ssLLmmsss
.....ssssss
''','s:243139 H:9dafb6 L:758e95 l:66818b m:506874 d:344956 c:2d3a4b b:417f86 A:8af1ed B:4da4be D:6bc5dc')

    # 马铠保留右上的马首与左下躯干，颈脊与鞍下腹板相接。
    horse = '''
.
.
.
...........s
..........sHs
..........sHds
.........sHLHds
.........sLCmms
..ssHLldmLhmss
.sHLllmddddms
.sLhmlddmmlHds
.shllmddddmLds
.slmmdddddmlds
..sssssssssss
'''
    yield sprite(horse, 's:815322 H:ffef9a L:f8d166 C:675126 l:e9ae34 h:f2be47 m:c28d25 d:a06a20')
    yield sprite(horse.replace('HLld','hLld').replace('mldd','hldd'), 's:543327 H:c6935e L:b98353 C:442c28 l:a26a45 h:ac7850 m:825035 d:703d2c')

    # 头盔保留开口及朝下的两侧护片。两靴的鞋尖向外。
    yield sprite('''
.
.
.
.....ssssss
....sHHHllms
...sHHHHllmms
...sHHLLllmms
...sHLsdddms
...sHLs...lms
...slms...mms
...sdds...mds
....ss.....ss
''','s:525b63 d:6c777f H:f4f6f2 L:dce3e4 l:b5bec1 m:939da3')

    yield sprite('''
.
.
.
....sss..sss
...sLHs..sHLs
...sLLs..sLLs
...sLLs..sLLs
...sLms..smLs
...sLms..smLs
..sHLms..smLHs
.sHLmms..smmHLs
.sLmmss..ssmmLs
..ssss.....sss
''','s:246078 m:339293 L:62d5cb H:b6f6eb')

    # 锁链用成串稀疏链眼区别实心板甲，保留肩和躯干连续。
    yield sprite('''
.
.
..ssss....ssss
.sHlLds..sdLlHs
.slmlms..smlmls
.sHlLlssssLlLls
.smLmLHlmHLmLms
.smlmlLmLmlmlms
..ssLmlHlmlss
...slLlmlLls
...smLmLmLms
...slmlHlmls
...smLmlmLms
....slLmLls
.....sssss
''','s:424b52 d:656973 H:dce0dd L:b1b8b8 l:949fa2 m:707c82')

    # 袋口的束线压住软袋褶，立起来的口部在肩部前方。
    yield sprite('''
.
......sss
.....sHfsss
.....sfddldss
......sHlmdms
.....slmmdds
....ssmddds
...sLHhHhlss
..sLHhlHhdhms
..sHhLhhdhmms
..slHhhHldmms
..sfllhhlmmms
...sflmldmds
....ssmmmss
......sss
''','s:69442e H:d6ab73 L:c39360 h:b78051 l:a7724a m:986139 d:724929 f:daa66e')

    yield sprite('''
.
.
............sss
..........ssHHs
..........sLLms
..........sdsms
.........sbd.s
........sbd
.......sbd
......sbd
.....sbd
...sFbs
..sFFbs
..sFbs
...ss
''','s:4f4334 H:e1e3dc L:b6bec0 m:89959a d:715128 b:b19059 F:dedbcc')

    # 烟火之星为静态灰质底纹，圈内留出回绕的颗粒及缺口。
    yield sprite('''
.
.
......ssss
....ssmddmss
...smLmmmdmss
..smmdmLmmmds
..sLmmddmLmdds
..smdmLLmdmdds
..smLmdmmdmdds
...smmmdmLmds
..ssmdddmddsss
...ssmdmdmss
....ssdmsss
......ssss
''','s:33343a m:72757c d:565c65 L:a0a3a7')

    # 图腾以横伸双臂、较宽头和收细下身成形，眼部保留两小块绿。
    yield sprite('''
.
.
......ssss
.....sHLhds
....sHLhhmds
....sHglhgds
....sHLhhmds
.ssssLHlhmdssss
.sHHHLHLhmdhLds
..slLHmdhdmLds
...ssmLHhmdss
.....sHLhds
.....slhmms
......sHds
......ssss
''','s:70512a H:ffe4a1 L:f2c875 h:d5a355 m:be863d d:996b32 g:559963 l:e5ad55')

    yield sprite('''
.
.
.........sss
........sLHfs
.....ss.sLhLmss
....sLhsLhHLmls
....sLhhLhHLmls
...ssLhhLhlhmls
..sLhLHhLhlhmds
..sLhhLlmhLhmds
.sLlmhLmdhlmmds
.sflmddmddmdmss
.sfHfdldfHfdds
..ssffddffss
....ssssss
''','s:4f2b55 d:783581 m:8f3b9a l:a04ab0 h:b555c2 L:cd70d6 H:e39ee3 f:ab879b')


def panel(images, columns):
    rows = (len(images) + columns - 1) // columns
    page = Image.new('RGB', (columns * 86, rows * 68 * 5))
    for phase, back in enumerate(('#8b8b8b', '#c7c7c7', '#373942', '#8b8b8b', '#8b8b8b')):
        top = phase * rows * 68
        page.paste(back, (0, top, page.width, top + rows * 68))
        for i, source in enumerate(images):
            image = source
            if phase >= 3:
                image = (ImageOps.grayscale(source).convert('RGBA') if phase == 3
                         else Image.new('RGBA', source.size, '#262932'))
                image.putalpha(source.getchannel('A'))
            x, y = i % columns * 86, top + i // columns * 68
            page.paste(image, (x + 2, y + 25), image)
            large = image.resize((64, 64), Image.Resampling.NEAREST)
            page.paste(large, (x + 20, y + 2), large)
    return page


if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    excluded = (output.parent/'ids.txt').read_text(encoding='utf-8').split()
    refs = read_refs(sys.argv[1], excluded)
    (output/'carrier-check.txt').write_text(inspect_carriers(refs), encoding='utf-8')
    topics = (output.parent/'topics.txt').read_text(encoding='utf-8').split()
    images = list(artwork())
    assert len(images) == len(topics) == len({image.tobytes() for image in images}) == 16
    assert images[2].getchannel('A').tobytes() == images[4].getchannel('A').tobytes()
    assert images[3].getchannel('A').tobytes() != images[2].getchannel('A').tobytes()
    entries = ['色值、明度十分位与剪影来自实际 PNG。']
    final = []
    for i, (topic, image) in enumerate(zip(topics, images, strict=True), 1):
        path = output/f'{i:02}.png'
        image.save(path)
        with Image.open(path) as png:
            assert (png.format, png.mode, png.size) == ('PNG', 'RGBA', (16, 16))
            assert set(png.getchannel('A').getdata()) == {0, 255}
            final.append(png.copy())
        entries.append(f'{i:02} {topic}\nSHA256 {sha256(path.read_bytes()).hexdigest()}\n{matrix(final[-1])}')
    for name, ref in refs.items():
        entries.append(f'近邻 {name}\n{matrix(ref)}')
    (output/'self-check.txt').write_text('\n\n'.join(entries) + '\n', encoding='utf-8')
    panel(final, 4).save(output/'self-check.png')
    panel(list(refs.values()), 6).save(output/'neighbors.png')
