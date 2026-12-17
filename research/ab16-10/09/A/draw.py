from collections import Counter
from colorsys import rgb_to_hsv
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from statistics import median
import sys
from zipfile import ZipFile

from PIL import Image, ImageColor, ImageOps


def pixels(grid, palette):
    lines = grid.strip().splitlines()
    assert len(lines) <= 16 and all(len(line) <= 16 for line in lines), lines
    colors = {key: (*ImageColor.getrgb('#' + value), 255)
              for key, value in (pair.split(':') for pair in palette.split())}
    colors['.'] = (0, 0, 0, 0)
    im = Image.new('RGBA', (16, 16))
    im.putdata([colors[key] for line in lines + [''] * (16 - len(lines))
                for key in line.ljust(16, '.')])
    return im


def artwork():
    # 碗的前壁与足在三个版本共用。开口内外分开，碗沿托住内容。
    wood = 'a:221605 b:362407 c:47300d d:593818 e:754720 f:73491e g:895a2b'
    side = '''..cfdcbbbbcbaa
...cfeeeedcdba
....bdeedddba
.....aabcbba
.......aaa
'''
    yield pixels('''
.
.
.
.
.
......abrrba
....accRrrGcca
...aCrRkFstCrba
..brrRsFkTtCrba
..cggdrkkTcbba
''' + side, wood+' r:864428 R:a45d36 C:995136 k:dcb482 F:ecd4a3 G:c68256 s:a96c43 t:ba855a T:efc88e')
    yield pixels('''
.
.
.........Gg
.......abGba
.....aabHhhmlb
....amHhGhllmba
...amHHgglmlmba
..bmhGGgGmlmdba
..bmhgGgllmdgca
..bmhlgllmdlcca
...bmllmmdlmccb
...bmmdlmccmba
....bmccccbba
.....abbbaa
.
''', 'a:54420f b:73571e c:90702d d:78512a g:7b8025 G:959733 l:b8a454 m:a38637 h:d8bc62 H:e9cd75')
    yield pixels('''
.
.
.
.
.
......aabbba
....abQvQQbcba
...acQqPqPvcba
..bvQPjPQPqvvba
..cggdvQPQvbba
''' + side, wood+' v:7f5d28 Q:ac863d q:c69651 P:d3b374 j:819050')
    yield pixels('''
.
.
.
.
.
......aabbba
....abcddcccba
...acdccbbcccba
..bdcbbaabbddba
..cggdcbcbcbba
''' + side, wood)

    # 金胡萝卜沿尖端与叶根同向设暗边，在受光侧留两道窄金带。
    yield pixels('''
.
.........GG
.......g..GG..g
.......gG.Gg.gg
........gGGggGg
.......aaggGgg
......abkKggaG
.....abKKmhda
.....akKHKKda
....akKKHmhda
...akKHKKmda
...aKHKmhda
..akHKmdda
..aKKmda
..addaa
...aa
''', 'a:794717 b:a86715 d:c47e15 h:ffe69c H:fff3aa k:e6a427 K:f5c242 m:d5981e g:376338 G:639a4c')
    yield pixels('''
.
.........u
.........uv
....u...uv..u
....vuv.uv.uv
.....uvuvuvv
......xvxv
....xxLLqxx
...xLCcCqqsx
...xLCqCcsx
..xCCqccssx
..xLCccssx
...xsCssx
...xxxx
....sx
....x
''', 'x:622629 s:81373c c:a94949 C:c75852 L:e17260 q:8f3b43 u:46622c v:719b4b')
    yield pixels('''
.
...........gg
..........gLg
.........gLLgg
........gLggGgg
.......ggGGGg
......gxggGGg
.....gGgpprg
....gHhgyrpx
...xHYhgggg
...xHyygrp
....xyyxHp
...gxrpxHYp
..ggxpxyyrx
...g..xryx
.......xx
''', 'g:485a2b G:71933e L:94b454 r:c16326 p:a74a22 y:f19636 Y:ffb848 h:ffe079 H:fff29e x:714322')
    yield pixels('''
.
.
..........d
.........dE
....dd.dde
...dLhdmLmd
..dLhmmLhmmdd
..dLhmLhhmmdsd
..dhrmhmhmsssd
...drmmmdsddsd
...dKmmdsdmsd
....dmrmsmmd
.....ddssdd
.......dd
''', 'd:513052 s:673865 m:935286 h:b371a8 L:dca0bf r:84476e K:9f669b e:8c667e E:b98dab')
    yield pixels('''
.
.
.........dd
........dPmdd
......ddPmkhmd
.....dPmhhKmmd
...ddPmhhkKkmdd
..dPmPhhHhpkmpd
..dmhPhKKkpprrd
...dmhKkpHhrrd
...drmkkpKhdd
....dmmrhrd
.....ddrrd
.......dd
''', 'd:583748 r:774954 m:9d5a75 k:c4779c K:e58db1 p:af6386 P:fbc9d7 h:f3aed0 H:ffe0e8')

    # 共享船板投影：凹舱、低矮前舷、两个错开的桨。暖亮面与舱内背光分级。
    hull = '''
.
.....aaa
....abeaaaaa
...abededdeda
..abddacaaadeda
.abddaaabbacdda
abdeacbbbaeccda
addeacbbcbedcda
aedebccdaebcdea
aedddeddebebcda
adddeeddcdaebcda
.addedeedaaeddca
..adeeddba.abeda
...acdbba...adda
....aaaa....aaaa
'''
    acacia = 'a:64331c b:7f4023 c:91441f d:b56132 e:d88245'
    dark_oak = 'a:291d13 b:432e18 c:55371e d:684524 e:855b30'
    mangrove = 'a:4d211e b:682721 c:7c2c25 d:9b3b30 e:b84d3c'
    cherry = 'a:67414d b:8d5667 c:b3717c d:d88f96 e:f7bbb6'
    pale_oak = 'a:595650 b:7f7870 c:a39a8e d:c5beb4 e:e8dfd5'
    for paint in (acacia, dark_oak, mangrove, cherry, pale_oak):
        yield pixels(hull, paint)

    # 箱子投影共用舱内固定位置，但竹筏支撑来自平面竹杆与绑定横木。
    chest = pixels('''
.......xx
.....xxQQx
...xxQQQLQx
..xQQQQLLQx
..xLQLQLLQx
..xmmmsmmmx
..xmOtYOmx
...xmOYmOx
....xmmmOx
.....xxxx
''', 'x:3b270e Q:b77d34 L:ce9246 m:99652c s:62401b t:b1a081 Y:d3c3a1 O:805122')
    birch = pixels(hull, 'a:50452f b:79693d c:a58b50 d:c8b574 e:e5d198')
    birch.alpha_composite(chest)
    yield birch

    raft = pixels('''
.
....xx
...xlx..xxx
..xlmxxlmmlx
.xlmxllgmmmmx
.xmmgdmmglmmmx
xlmgllgmlgmmgmx
xmgmlgmlmgmgmmlx
xgllgmlmggmmlgx
xlgglmlgmgllgmx
xmldlgmglmmgxgmx
.xmblgmllbxxdlmx
..xblldbbxx.xgmx
...xgmgxx...xlmx
....xxx.....xmxx
.............xx
''', 'x:555627 b:474b26 g:787936 d:8e7133 m:b59c48 l:d8c369')
    raft.alpha_composite(chest, (1, 1))
    yield raft


def montage(images, columns):
    rows = (len(images) + columns - 1) // columns
    sheet = Image.new('RGB', (columns*86, 5*rows*68))
    for mode, ground in enumerate(('#8b8b8b', '#c8c8c8', '#353942', '#8b8b8b', '#8b8b8b')):
        top = mode*rows*68
        sheet.paste(ground, (0, top, sheet.width, top+rows*68))
        for i, source in enumerate(images):
            im = source
            if mode >= 3:
                im = (ImageOps.grayscale(source).convert('RGBA') if mode == 3
                      else Image.new('RGBA', (16, 16), '#25262a'))
                im.putalpha(source.getchannel('A'))
            x, y = (i % columns)*86, top+(i // columns)*68
            sheet.paste(im, (x+2, y+24), im)
            zoom = im.resize((64,64), Image.Resampling.NEAREST)
            sheet.paste(zoom, (x+20,y+2), zoom)
    return sheet


def grid(im):
    rows = [[im.getpixel((x,y)) for x in range(16)] for y in range(16)]
    gray = ImageOps.grayscale(im)
    freq = Counter(c for r in rows for c in r if c[3])
    colors = sorted(freq, key=lambda c:(299*c[0]+587*c[1]+114*c[2], c))
    mapping = dict(zip(colors, '123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'))
    evidence = [f'{im.mode} {im.size} bbox={im.getbbox()} 可见={sum(freq.values())}',
                ' '.join(f'{mapping[c]}=#{c[0]:02X}{c[1]:02X}{c[2]:02X}/{c[3]}×{freq[c]}' for c in colors)]
    for y, r in enumerate(rows):
        rgb = ''.join(mapping.get(c, '.') for c in r)
        lit = ''.join(str(min(9,gray.getpixel((x,y))//26)) if c[3] else '.' for x,c in enumerate(r))
        form = ''.join('#' if c[3] else '.' for c in r)
        evidence.append(f'{rgb}  {lit}  {form}')
    return '\n'.join(evidence)


def sample(image, spans, threshold):
    # 跨行坐标按各自同朝向的面选取。暗格阈值只在同类区域内使用。
    gray = ImageOps.grayscale(image)
    data = [(image.getpixel((x,y)),gray.getpixel((x,y)))
            for y, x0, x1 in spans for x in range(x0,x1+1) if image.getpixel((x,y))[3] == 255]
    lum = [l for _,l in data]
    hs = [rgb_to_hsv(r/255,g/255,b/255)[:2] for (r,g,b,_),_ in data]
    votes = sorted(Counter(l//26 for l in lum).items())
    return (f'采样{spans}；L 中位{median(lum):g}，范围{min(lum)}–{max(lum)}，十分位计数{votes}；'
            f'H 中位{median(h for h,_ in hs)*360:.1f}°，S 中位{median(s for _,s in hs)*100:.1f}%；'
            f'L ≤ {threshold} 暗格 {sum(l<=threshold for l in lum)}/{len(lum)}')


def main(jar=None):
    here = Path(__file__).resolve().parent
    topics = (here.parent/'topics.txt').read_text(encoding='utf-8').split()
    images = list(artwork())
    assert len(images) == len(topics) == 16
    assert len({im.tobytes() for im in images}) == 16
    assert len({im.getchannel('A').tobytes() for im in images[9:14]}) == 1
    report = ['每行依次为逐格色值代号、明度十分位及剪影。']
    final = []
    for i,(topic,im) in enumerate(zip(topics,images,strict=True),1):
        p = here/f'{i:02}.png'
        im.save(p)
        with Image.open(p) as saved:
            assert (saved.format, saved.mode, saved.size) == ('PNG', 'RGBA', (16,16))
            assert set(saved.getchannel('A').getdata()) == {0,255}
            final.append(saved.copy())
        report.append(f'{i:02} {topic}\nSHA256 {sha256(p.read_bytes()).hexdigest()}\n{grid(final[-1])}')
    montage(final,4).save(here/'self-check.png')
    if jar is not None:
        names = ('oak_boat spruce_boat birch_boat jungle_boat oak_chest_boat spruce_chest_boat bamboo_raft '
                 'rabbit_stew beetroot_soup potato baked_potato carrot sweet_berries apple spider_eye '
                 'ghast_tear amethyst_shard').split()
        excludes = (here.parent/'ids.txt').read_text(encoding='utf-8').split()
        assert set(names).isdisjoint(excludes)
        refs = {}
        with ZipFile(jar) as bundle:
            assert json.loads(bundle.read('version.json'))['id'] == '26.4'
            for n in names:
                with Image.open(BytesIO(bundle.read(f'assets/minecraft/textures/item/{n}.png'))) as im:
                    refs[n] = im.convert('RGBA')
                report.append(f'近邻 {n}\n{grid(refs[n])}')
        montage(list(refs.values()),6).save(here/'neighbors.png')
        ours_bowl = [(10,2,11),(11,3,10),(12,4,10),(13,5,10),(14,7,9)]
        near_bowl = [(9,2,13),(10,3,12),(11,4,11),(12,6,9)]
        ours_hull = [(10,0,8),(11,1,8),(12,2,8),(13,3,8),(14,4,7)]
        near_hull = [(10,0,8),(11,1,8),(12,2,8),(13,3,8),(14,4,6)]
        values = ['比较同朝向的前下侧，不把载物、远舷或桨端计入。坐标零起点，横向右端含入。']
        for idx in (0,2,3,9,10,11,12,13,14):
            values.append(f'{idx+1:02} {topics[idx]} '+sample(final[idx], ours_bowl if idx<9 else ours_hull, 65 if idx<9 else 70))
        values.append('浅色船补看转面 L≤100（不改同一采样区）：')
        for idx in (12,13,14):
            values.append(f'{idx+1:02} {topics[idx]} '+sample(final[idx], ours_hull, 100))
        for n in ('rabbit_stew','beetroot_soup','oak_boat','spruce_boat','birch_boat','jungle_boat','oak_chest_boat','bamboo_raft'):
            is_bowl = n in ('rabbit_stew','beetroot_soup')
            spans = [(y+1,x0,x1) for y,x0,x1 in near_bowl] if n=='rabbit_stew' else near_bowl
            values.append(n+' '+sample(refs[n], spans if is_bowl else near_hull, 65 if is_bowl else 70))
        values.append('16 竹运输筏 '+sample(final[15], ours_hull, 70))
        (here/'materials.txt').write_text('\n'.join(values)+'\n',encoding='utf-8')
    (here/'self-check.txt').write_text('\n\n'.join(report)+'\n',encoding='utf-8')


if __name__ == '__main__':
    main(*sys.argv[1:])
