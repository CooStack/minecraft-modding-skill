from pathlib import Path

from PIL import Image, ImageColor


def sprite(pattern, palette):
    colors = {key: (*ImageColor.getrgb('#' + color), 255)
              for key, color in (entry.split(':') for entry in palette.split())}
    colors['.'] = (0, 0, 0, 0)
    rows = pattern.strip().splitlines()
    assert len(rows) <= 16 and all(len(row) <= 16 for row in rows), rows
    image = Image.new('RGBA', (16, 16))
    image.putdata([colors[c] for row in rows + [''] * (16 - len(rows)) for c in row.ljust(16, '.')])
    return image


def dust(palette):
    return sprite('''
.
.
.
.......ss
......sdHds
.....sdLHlds
....sdHLLddds
...sdHHLHdmdss
..smlLldHLdmds
..sdHLldmLmdms
..smdHHLLdmdss
...sdmldmdmds
....ssdmddss
......ssss
''', palette)


def ingot(palette):
    return sprite('''
.
.
..........sss
.......ssslhds
....sssllhhhhds
..sslhhhhhhhHHds
.slhhhhhhHHHHhds
sHhhhhhhHHHhddds
slhllhHHlddddmds
slhlHHldddmmmdss
slmHldddmmmddss
.slmddmmddss
..sldddsss
...sss
''', palette)


def dye(top, palette):
    base = '''sCadmddmddddcaCs
sbbBaddmdmdaCcbs
..sbbBaassCbbs
....sbbBBbbs
......ssss'''
    return sprite(top.strip() + '\n' + base,
                  's:452620 a:56352a b:90775b c:765844 B:ad986e C:9a8265 ' + palette)


def artworks():
    yield dust('s:330609 d:500b06 m:710b07 l:a00e08 L:b9150a H:fa170c')

    # 碎片集中在烤面中央，并给亮面留下连续区域。
    yield sprite('''
.
.
.....mmmmmm
...ssmmhmmmms
..smhhHhhHhmms
.smHhKKHHHhHhms
.smhHKKhhbHHhhs
.smhHhHKhHHbhms
.sHhbHHhHhhhHms
.smHHhhHKKhHmms
.smmhhhHKKhbhms
..smmbhhhmmmss
...ssmmmmsss
.....ssssss
''', 's:58341f m:bb7237 h:db8944 H:ec9b53 K:58301d b:744224')

    yield ingot('s:515156 d:747578 m:a2a4a4 l:b6b8b9 h:dadcda H:f9f9f3')

    yield dye('''
.
.
.
.......ss
...sssLHss.ss
..sHHmHHldHHLs
..sHHHmlHLHHHs
...sLmmmmLmls
..sHLHHmLHHLds
..sHlmHHllHmds
.sLmmHmmlHmdss
''', 'd:8a2836 m:bf3034 l:d64642 L:e75d52 H:f88373')

    yield dye('''
.
.
.
....sss
...sHHls.ss
..sHHHmlsLms
..sLHmHLHHHls
..sLLmHLLHLLds
..sLlLLLmLLmds
..smLlLLLmLLds
.ssdlmmmLmlmds
''', 'd:315988 m:5389c7 l:649bda L:99bff4 H:ceeaff')

    yield dye('''
.
..........ss
.........sLHs
.......ssmHHls
......sLHHLLHs
.....sLLHLHHls
....sLHHLLHLds
...sLHmlLHLLds
..sLHLLHLmLds
..sLlLHLlLmls
.ssmLLmLLmLmds
''', 'd:806321 m:b59923 l:d5b728 L:eae23f H:f9f6ac')

    yield ingot('s:7a370e d:b66822 m:d8921c l:eab72b h:ffe45c H:fff9d3')

    # 晶体亮面由右上断面转入斜轴，侧面保留深蓝紫。
    yield sprite('''
.
.
........ssssss
.......shHHhhs
......shHlLHmds
.....shLHLhmds
.....sLHLmmds
....sLhhmdds
...sHLHmlds
...sLhmmds
..smLhmds
..smmdds
..sdddss
...smds
....sss
''', 's:563e89 d:6f4aa3 m:9066c6 l:ab7edb L:c29cf0 h:d9b0f0 H:ffdbef')

    yield sprite('''
.
.
.......ssssss
......sdLlmds
.....smLHmldds
....smLHmlmmds
...smLlldLmdss
...slmHmlmLmds
...sLHmldLmds
..smHldmLlmdds
..smlmmdmlmds
..sLdmmmdlds
...smmldss
....ssss
''', 's:163777 d:21498e m:345eb3 l:4e74ca L:5d85dc H:7898e9')

    # 红瓤指向右上，黄白过渡带沿右侧转到下沿。
    yield sprite('''
.
.
..........gs
.........mYgs
........mlYYgs
.......mKllYds
......mmlKlYds
.....mlllmlYgs
....mKlmlKlYgs
...mlmKlmlhYgs
..mlmKlmhhYgs
.gYmlmmlhhYds
.sgYYYYYYYdds
..sgggddgdds
...sssssss
''', 's:4b521c d:677326 g:8c942a Y:d6bda0 h:d27761 l:c74836 m:b72a21 K:661b12')

    yield sprite('''
.
.......ss
......sHls..ss
.....sHlmdssmds
....sHLmddmLmdds
...sHLmdmLLmldds
..sHLmmLlmLHmdds
.sHLmmLHldLHmdds
sdLHmLlmdLlmdds
sdLmdmLldLlmds
smdmddmdmmdds
s.sdmmddmdds
.sHmdmddds
..ssddmdds
....sssss
......ss
''', 's:161510 d:2e2a20 m:3a3426 l:524c3d L:5d5645 H:6d6453')

    # 藤从右后绕出。两个果体靠相互遮挡区分，橙色主面向左上受光。
    yield sprite('''
.
........ggg
.......gLgLg
.......g.mdLg
......gm..dgLg
.....gm...dgLg
...sssm....gLg
..sHYLlss...gg
.sHYhhHldsm.gg
.sHhHlmlldsm.g
.sHhlmhlldssg
.sLhlhHLdsHls
..sLHHldssYHls
...ssss.sHhhls
........sssss
''', 'g:426d2c m:7e511c d:9e4c1f L:c8a843 H:f29842 Y:ffe878 h:e7792d l:c36322 s:784319')

    yield sprite('''
.
.
.
.
.......ssss
......smmmdss
.....smHLhlmds
.....smLHlmdss
....smlhlmldds
...sdmlhhmldds
...sddmmlmdds
....ssmmddds
.......smds
........sds
.........s
''', 's:370920 d:620c31 m:8a263f l:aa3647 h:c27173 L:d08783 H:e5b098')

    yield dust('s:633c22 d:82512a m:a06936 l:d99145 L:f4b354 H:ffdb9d')

    yield sprite('''
.
.
...........sss
..........sHHms
.........sHLHLs
........sHLLHms
.........smHms
........abams
.......abams
......aBa
.....aba
....aBa
..aaba
..aBa
...aa
''', 's:143c34 m:298982 L:46bfa8 H:83eed6 a:382710 b:735524 B:9e7536')

    # 汤面在木碗近沿后，亮红只属于液体。
    yield sprite('''
.
.
.
.
.
.....ssssss
...ssmlmlddss
..sdhHHHHddmds
..sfgdddldcfbs
..sLfbbbbbcfbs
...sLfffffbbs
....sbbfbbs
......ssss
''', 's:271b08 b:4f390e c:654715 f:79531d L:8b6126 g:684211 m:741519 d:8a1f1b l:991f24 h:b32d30 H:c93c3e')


if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    items = list(artworks())
    assert len(items) == len({item.tobytes() for item in items}) == 16
    for number, image in enumerate(items, 1):
        image.save(output / f'{number:02}.png')
