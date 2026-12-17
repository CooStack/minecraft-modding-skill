from collections import Counter
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import ZipFile

from PIL import Image, ImageColor, ImageOps


def draw(shape, palette):
    palette = {k: (*ImageColor.getrgb('#' + v), 255)
               for k, v in (entry.split(':') for entry in palette.split())}
    palette['.'] = (0, 0, 0, 0)
    rows = shape.strip().splitlines()
    assert len(rows) <= 16 and all(len(row) <= 16 for row in rows), rows
    rows += [''] * (16 - len(rows))
    im = Image.new('RGBA', (16, 16))
    im.putdata([palette[c] for row in rows for c in row.ljust(16, '.')])
    return im


def template_face():
    return '''
......aaa
.....ahhha
.....ahllhaa
....ahlllhhhca
....ahhllmmmmcca
...ahlllllmmmcca
...ahllllmmmcca
..ahhllllmmmcca
..ahllllmmmmcca
.ahhlllmmmmcca
.ahllllmmmccca
.ahlllmmmmcca
.acllmmmccca
..acmmmcccaa
....accccca
......aaaa
'''


def templates():
    return (
        ('海岸', '''
........
....LL..
...LCCL.
..LCBBL.
.LCBBL..
.LCCLL..
.BBCCL..
..BBBB..
''', 'a:395a61 c:658c8b m:86a9a4 l:a4c2b3 h:c0d5bc B:33899d C:58b0bf L:a3e8d8'),
        ('哨兵', '''
.L....L.
.LL..LL.
.BBBLLB.
.LCBBCL.
.LCBBCL.
.BLCCLB.
..BBBB..
........
''', 'a:3b4044 c:536068 m:69747b l:869095 h:a2a6a5 B:407491 C:6ea6c9 L:bde0e8'),
        ('下界合金升级', '''
...LL...
..LCCL..
.LCCCCL.
.LCCCCL.
.BBCCBB.
...CC...
...CC...
...BB...
''', 'a:3e252c c:62333a m:7c4144 l:9a504d h:af6259 B:257d89 C:54c3c4 L:aaefdb'),
    )


def paint_symbol(face, motif):
    rows = [list(row.ljust(16, '.')) for row in face.strip().splitlines()]
    for y, row in enumerate(motif.strip().splitlines(), start=4):
        for x, c in enumerate(row, start=4):
            if c != '.':
                assert rows[y][x] in 'lmh', (x, y, c)
                rows[y][x] = c
    return '\n'.join(''.join(row) for row in rows)


def artwork():
    # 陶片的折断口与较厚的底缘留在纹样之外。镐柄的终点悬在断口上方。
    yield draw('''
.
........ddddd
......ddlllmmd
..ddddlllllmmd
..dlhrrPrrlmmd
..dlhrPPPrlmmd
..dlhPrrrPlmmd
..dlhrrkrrmmmd
..dlhrkrrrmmmd
..ddhkrhhmmmmdd
....lhhhhhmmmmd
...dlhhhmmmmmdd
..dhhhmmmmmdd
.dhmmmmmmdd
.dddddddd
''', 'd:6b4532 m:965d41 l:c0845b h:ae7450 r:b67b52 P:744e37 k:774d35')

    # 毛根、箍面和木轴沿同一斜线接合。刷毛的端部有两处短齿。
    yield draw('''
.
...........s
.........sHss
........sHhHLs
.......sHhhLLs
......sHhhLLs
......sLLLcs
.....ssTtcs
.....sTtcs
....sbBds
...sbBds
..sbBds
..sBds
..sss
.''', 's:67482e H:f0dfb3 h:ddc698 L:c1a575 T:f1a46e t:d77b46 c:a15431 b:bb8250 B:a16a3c d:81512e')

    for _, motif, palette in templates():
        yield draw(paint_symbol(template_face(), motif), palette)

    # 回响碎片为共根的纵向分枝，唱片碎片保留圆弧与薄平面。
    yield draw('''
.
.
...........ss
..........sHLs
.........sHHms
...ss...sLLmds
..sHLs.sHLLds
..sLHmsHLmds
...sLLmHLddss
...sHHLmdsLmss
....sLLmdLHds
.....smmLHds
......sLmds
......sdds
.......ss
''', 's:203744 d:254859 m:2b6a77 L:3d8b93 H:69b9b7')

    yield draw('''
.
.
.........sss
......sssddss
....ssdcdmLdss
...sdcmLmcddss
..sdcLmcddcds
..scLmcddcmds
..sLmcdddcdds
...smcddcdss
...sddmLcds
....sBmmcs
.....smds
......ss
''', 's:282b2a d:383837 c:494d4b m:56615d L:76796d B:987a4e')

    # 骨头两端膨起，细骨干贯通；粉堆通过接触边和颗粒亮点区分。
    yield draw('''
.
...........ss
..........sHfs
..........sHHss
.........sHHfhs
.........sHHhLs
........sHhLsss
.......sHhLs
......sHhLs
.....sHhLs
..sssHhLs
.sHhfhhLs
.sHHhLfss
..ssHhfs
...sss
''', 's:8e7a62 f:ccbda3 h:e5d5b8 H:fff0d5 L:d2c0a2')

    yield draw('''
.
.
.
.......sss
......sHHfs
....ssHLHffs
...sHFLLhhffs
...sLHlhFlHffs
..sLLhLHhfhLfs
..sFhlhFhlhLlds
..sfLhLhLhLhds
...sfflLhlfds
....sdfffdds
.....ssssss
''', 's:827c6d d:aba99b f:c8c4b1 l:d7d5c2 h:e0ddc6 L:eeead3 H:f7f3dc F:fffdea')

    yield draw('''
.
.
.......sss
.....ssHHfss
....sHLdHLfs
...sHLddLHfs
..sHHLHLddHfss
..sHddLHdddHfs
..sHdDLHHdhHfs
..sLHfHdLHHLfs
...sHLddLHffdss
...sHLHHLfdfds
....sffdfddds
.....ssddsss
.......ss
''', 's:835222 d:be7424 D:a8621e f:d69b38 h:e6a948 L:f5c552 H:ffe387')

    # 火焰弹仍是闭合物体，热色簇和暗壳在同一轮廓内。
    yield draw('''
.
.
......ssss
....ssddmdss
...sdmFFmldds
..sdmFHLmmlmds
..sdmHLdmlddds
..sdlmrdlHLdds
..sdlmFlFmlmds
..sdmFHLmlddds
...sddmlmddds
...ssddddmss
....ssddsss
......ssss
''', 's:352625 d:50302b m:774331 l:ac4e2f r:a23826 F:ce662a L:ed9131 H:ffae49')

    yield draw('''
.
.
.
.......ssss
.....ssMmls
....smLLmllss
...smLHLllmlds
..smLHLLlmlddds
..smLHLmlmlddds
..smlmLmmlddds
..sdlmmlmlddds
...sdmlmlddds
....ssdddsss
......ssss
''', 's:696d79 d:8e8b97 l:aba7b6 m:b3b4c0 M:bebfc9 L:c5c7d1 H:d4d6df')

    # 海晶砂粒是粒簇，从较小的后簇到较宽的共同底面。
    yield draw('''
.
.
......ss
.....sLHs
.....shds.ss
...ssddsssHLs
..sHLsLHsshds
..sLddHHdsdds
..sddHLdsLHhds
...sLHhdsHLds
..sLdsdHhddds
..sddHLdsLLs
...sddddddds
.....ssssss
''', 's:507a7d d:77afb1 h:9ed2cc L:b5e2d9 H:d6f0dd')

    yield draw('''
.
.
.
........sss
......ssmRLs
.....smRLlmss
...ssmRmlLddss
..srRFhRglmds
..srHzhRdMdss
..sRFhRmlmds
...smRrmmss
.....sds
......sds
......sdmss
.......sss
''', 's:482a26 r:883a34 R:a14a42 m:895744 d:684031 M:99654e l:ad7d5d L:b88d6e g:746447 F:e88969 h:c56a56 H:f2ac85 z:754139')

    # 泪滴的尖尾、最宽腹和回收的底边同轴。
    yield draw('''
.
.
.
.........s
........sLs
.......sLHLs
......sLHHLs
.....sLHHHls
....sLHhHLls
....sLHHLlms
....sLHhLlms
.....sLlms
......sss
''', 's:4b7374 m:82a4a5 l:aac9c6 L:cbe7df h:ddf4e8 H:f4fdf2')

    # 末影之眼以虹膜环、窄瞳与横跨瞳缘的短反光为焦点。
    yield draw('''
.
.
......ssss
....ssLLllss
...sLhhLLlmmss
..sLHHLlmmdmds
..sHLlmLpzLmdds
..sLlmmLipHldds
..sLlmLipiLmdds
..sLlmLpiiLmds
...sllLlpmLmdds
...smllLLmmdss
....smmmmddss
......ssssss
''', 's:304c37 d:55743b m:708e43 l:92ad55 L:b4c972 h:d2de8b H:e4efab p:264c31 i:193a29 z:587c42')


def matrix(image):
    rows = [[image.getpixel((x, y)) for x in range(16)] for y in range(16)]
    light = ImageOps.grayscale(image)
    usage = Counter(color for row in rows for color in row if color[3])
    colors = sorted(usage, key=lambda c: (299*c[0]+587*c[1]+114*c[2], c))
    keys = dict(zip(colors, '123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'))
    widths = [sum(c[3] > 0 for c in row) for row in rows]
    lines = [f'{image.size} 边界 {image.getbbox()} 可见 {sum(usage.values())} 行宽 {widths}',
             ' '.join(f'{keys[c]}=#{c[0]:02X}{c[1]:02X}{c[2]:02X}/{c[3]}×{usage[c]}' for c in colors)]
    for y, row in enumerate(rows):
        rgb = ''.join(keys.get(c, '.') for c in row)
        gray = ''.join(str(min(light.getpixel((x, y))//26, 9)) if c[3] else '.' for x, c in enumerate(row))
        form = ''.join('#' if c[3] else '.' for c in row)
        lines.append(f'{rgb}  {gray}  {form}')
    return '\n'.join(lines)


def panel(images, columns):
    rows = (len(images)+columns-1)//columns
    contact = Image.new('RGB', (columns*86, 5*rows*68))
    for phase, shade in enumerate(('#8b8b8b', '#c6c6c6', '#373942', '#8b8b8b', '#8b8b8b')):
        y0 = phase*rows*68
        contact.paste(shade, (0, y0, contact.width, y0+rows*68))
        for i, source in enumerate(images):
            image = source
            if phase >= 3:
                image = (ImageOps.grayscale(source).convert('RGBA') if phase == 3
                         else Image.new('RGBA', (16, 16), '#24252b'))
                image.putalpha(source.getchannel('A'))
            x, y = (i%columns)*86, y0+(i//columns)*68
            contact.paste(image, (x+2, y+25), image)
            zoom = image.resize((64, 64), Image.Resampling.NEAREST)
            contact.paste(zoom, (x+20, y+2), zoom)
    return contact


def verify_templates(images, directory):
    baseline = template_face()
    report = ['共用正面与暗折边的原格稿。', baseline.strip()]
    for (label, motif, palette), image in zip(templates(), images, strict=True):
        plain = draw(baseline, palette)
        changed = {(x, y) for y in range(16) for x in range(16)
                   if plain.getpixel((x, y)) != image.getpixel((x, y))}
        expected = {(x, y) for y, row in enumerate(motif.strip().splitlines(), 4)
                    for x, paint in enumerate(row, 4) if paint != '.'}
        assert changed == expected and plain.getchannel('A').tobytes() == image.getchannel('A').tobytes()
        report.append(f'{label}改动 {len(changed)} 格。以下点阵从最终 PNG 与无纹样底稿差分。')
        report.extend(''.join('#' if (x, y) in changed else '.' for x in range(16)) for y in range(16))
    (directory/'pattern-check.txt').write_text('\n'.join(report)+'\n', encoding='utf-8')


def main(jar=None):
    output = Path(__file__).resolve().parent
    topics = (output.parent/'topics.txt').read_text(encoding='utf-8').split()
    art = list(artwork())
    assert len(art) == len(topics) == len({im.tobytes() for im in art}) == 16
    assert len({im.getchannel('A').tobytes() for im in art[2:5]}) == 1
    reports = ['色值代号、明度十分位和剪影均来自位图回读。']
    final = []
    for i, (name, image) in enumerate(zip(topics, art, strict=True), 1):
        path = output/f'{i:02}.png'
        image.save(path)
        with Image.open(path) as png:
            assert (png.format, png.mode, png.size) == ('PNG', 'RGBA', (16, 16))
            assert set(png.getchannel('A').getdata()) == {0, 255}
            final.append(png.copy())
        reports.append(f'{i:02} {name}\nSHA256 {sha256(path.read_bytes()).hexdigest()}\n{matrix(final[-1])}')
    verify_templates(final[2:5], output)
    panel(final, 4).save(output/'self-check.png')
    if jar:
        near = ('dune_armor_trim_smithing_template ward_armor_trim_smithing_template rib_armor_trim_smithing_template '
                'tide_armor_trim_smithing_template vex_armor_trim_smithing_template angler_pottery_sherd '
                'arms_up_pottery_sherd explorer_pottery_sherd feather copper_ingot stick amethyst_shard '
                'prismarine_shard flint charcoal sugar glowstone_dust slime_ball sugar_cane melon_slice '
                'spider_eye ender_pearl heart_of_the_sea snowball').split()
        assert set(near).isdisjoint((output.parent/'ids.txt').read_text(encoding='utf-8').split())
        refs = []
        with ZipFile(jar) as archive:
            assert json.loads(archive.read('version.json'))['id'] == '26.4'
            for name in near:
                with Image.open(BytesIO(archive.read(f'assets/minecraft/textures/item/{name}.png'))) as source:
                    refs.append(source.convert('RGBA'))
                reports.append(f'近邻 {name}\n{matrix(refs[-1])}')
        panel(refs, 6).save(output/'neighbors.png')
    (output/'self-check.txt').write_text('\n\n'.join(reports)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main(*sys.argv[1:])
