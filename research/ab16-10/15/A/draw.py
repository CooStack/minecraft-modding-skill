from pathlib import Path

from PIL import Image, ImageColor


def draw(rows, palette):
    rows = rows.strip().splitlines()
    assert len(rows) <= 16 and all(len(row) <= 16 for row in rows), rows
    colors = {key: (*ImageColor.getrgb('#' + hex_color), 255)
              for key, hex_color in (pair.split(':') for pair in palette.split())}
    colors['.'] = (0, 0, 0, 0)
    rows += [''] * (16 - len(rows))
    image = Image.new('RGBA', (16, 16))
    image.putdata([colors[pixel] for row in rows for pixel in row.ljust(16, '.')])
    return image


def ingot(palette, variant):
    # 长斜顶面通向前部倒角。每种材料单独确定反光中断。
    form = '''
.
.
..........sss
.......sssHmds
....sssHhhHmdss
..ssHHhhhhHhmmss
.sHHhhhhHHHhmmms
sHHhhhHHhhmmddds
shHhhhHhmmddmmds
shhhhHmmddmmmdss
shmHHmmddmmddss
.shhmmddmmssss
..shmddssss
...ssss
'''
    for old, new in variant:
        form = form.replace(old, new)
    return draw(form, palette)


def sprites():
    yield draw('''
.
.......ssss
.....ssddmdss
....sdmllmddds
...sddLhmdmdds
...smmLHmmlddds
..sddmlLLlmmdds
..sddmldmmdddds
..sddddmddmddds
..sddmdddddddds
..sdddddmdmddds
..sddddddddds
...ssdddddds
....ssdddsss
......ssss
''', 's:17140f d:29241c m:353025 l:514535 L:64543e h:77684d H:897559')

    yield ingot('s:555759 d:737679 m:a4a9a8 h:d4d9d6 H:dfe4e0',
                (('HHhhhhHHHh', 'hHHhhhhHHh'),))

    # 粉堆宽度随材料变化，最下方托底采用共用暖褐色。
    base = '''sTTmdddddmddddTs
.sUTTdddddmTTTs
..ssUTTssTTss
....ssUTTss
......ssss'''
    yield draw('''
.
.
.
...........ss
.........ssLHs
.......sLLHLds
.....ssLHLLds
....sLHLddmdds
..ssLmddmddddds
.sLmddddddmddds
.sdmddmddddmdds
''' + base, 's:1e151a d:1c1b28 m:292738 L:414052 H:5a5461 T:55372f U:896451')

    yield draw('''
.
.
...........sss
.........ssHHms
........sHHLmLs
......ssHHHLLds
....ssHLHHLLHLs
...sHHLHHLLHlds
..sHHLLHHLLmlds
..sLHHLHHLLlmds
.smHLLHHLLlmdds
''' + base, 's:382626 d:9696a2 m:b3b2bd l:c3c3cb L:e8e9eb H:fffefa T:563932 U:91695a')

    yield draw('''
.
.
....ss
...sYLs
..sYHmds
..sLhmdds
..sYHdmmcs
..sLmmhmdds
..sLmdmhcdms
..sYHdmmhmdms
...sYHhmmhmHds
...sLhhLhHHmHds
....sLHHYYHLmHs
.....ssLLmmHdds
.......ssssss
''', 's:73572a d:9d281f m:bc3828 h:cf5032 c:7c2a22 L:d39729 Y:ffe065 H:ebb843')

    # 剑面双侧转折。亮刃在护手前结束，由暗色连接到握柄。
    yield draw('''
.............sss
............sHHs
...........sHLms
..........sHLms
.........sHLms
........sHLms
..ss...sHLms
..sas.sHLms
...sBsHLms
...sBHLms
....sBms
...sasass
..sbs.ssas
ssas....ss
sBs
sss
''', 's:103f39 m:228b79 L:3bccb0 H:95f2da a:258373 B:66cdb6 b:80652e')

    # 斧和镐共用一根受力轴。工具头分别遮住杆的顶端。
    shaft = draw('''
.
.
.
.
.
.
.........aba
........aBa
.......aba
......aBa
.....aba
....aBa
...aba
..aBa
..aa
''', 'a:302511 b:765923 B:9d7532')

    for head, palette in (
        ('''
.
.........ss
........sHYs
.......sHYHs
......sHHmlss
......sYYmlHds
.......ssmLhHs
..........smHs
...........ss
''', 's:705019 H:ffe574 Y:fffaab m:daa329 l:bc851c L:edbe41 h:f8cc4a d:9e6b1e'),
        ('''
.
.
......sssss
.....sHLLmmds
......sssmmmdss
..........sHmds
..........ssmds
............sLs
............sds
............sLs
............sHs
.............s
''', 's:202124 H:989c9b L:828887 m:656867 d:464a4b'),
    ):
        im = shaft.copy()
        im.alpha_composite(draw(head, palette))
        yield im

    yield ingot('s:71381f d:985132 m:b16140 h:cd7955 H:ed9b70',
                (('HHhhhhHHHh','HhmhHHHhhm'), ('HHhhhHHhh', 'HhmdHHHhm'), ('hHhhhHhmm', 'hHHhmHhmm')))

    yield ingot('s:21191e d:2e2429 m:3d333a h:483e46 H:746b74',
                (('HHhhhhHHHh', 'HhhmmHHHhh'), ('HHhhhHHhh', 'HhhmHHHhh'), ('hHhhhHhmm', 'hhmHHhmmm'), ('hhhhHmm', 'hmmHHmm')))

    # 粗金先画宽结晶面，再用暗围岩隔开下缘的小簇。
    yield draw('''
.
.
......sssssss
....ssmHYLmddss
...sHLHYHHHlmdds
..sLHHYHHLHLmdds
.sLHYYYYYHHHlmms
.sHHYYYYHHYHHlms
.sHLHHLHlmlmmdss
.smLHHHLlmHLHmds
.smYHHHldmYHHlms
..sLHlLmdlmHLlms
..smLlldsmlLLmds
...smmss.smmdss
....sss...ssss
''', 's:70461a d:a86a12 m:ca8614 l:e1a321 L:f3bf37 H:ffd85a Y:ffed80')

    yield draw('''
.
.
.
.......ss
......sdHss
.....smLmdss
....smLLldds
...smLLlldmss
..sdmLdmddmdds
..sLLlddmdmdds
..sdmdLLdmmdds
...sddmdmdddss
....ssddddss
......ssss
''','s:370a0c d:570c0f m:7c1115 l:98191d L:bb2626 H:d33c31')

    yield draw('''
.
.
......ssss
....ssmllmss
...smLLhLllds
...sLHHhLLlmss
..sLLHhLLlmm ds
..sLhLhLLllmds
..sLllLLllmdds
..smllLlmlddds
...smllmlddds
...ssmddddds
....ssddddss
......ssss
'''.replace(' ', ''),'s:375830 d:54854a m:6da660 l:7abd6b L:8ed07e h:a2e490 H:c9f4ae')

    # 面包的受光暖带分为几段，顺着斜向面包脊延续。
    yield draw('''
.
.........sssss
.......ssllHHls
......slHHHhlms
.....slHlhHHls
....slHHHllhHms
...slHHHlHHhms
..slHlllHHHlms
..shHHllHHhms
.slHHHlHHlms
.shHHHHhlms
.slHHhlmms
.slhllmms
.sllmmms
..smmms
...ssss
''','s:674925 m:986820 l:b57b2a h:c28b35 H:d3a145')

    yield draw('''
.
.
.....ssssss
...sshhbhhhs s
..shhHHhHHlhhs
.shhHbHbHHhLhhs
.shhHhHLhHbhhhs
.shbHHhHbhHHhms
.shlHhHHhHHLhms
.smhHHbHhLbhhms
.smmhhHhHhhhms
..smmmhhbhmmss
...ssmmmmsss
.....ssssss
'''.replace(' ', ''),'s:83502c m:b57542 h:db8a4c L:d19454 H:eaa058 l:e39655 b:73462b')

    # 短梗压入两侧肩之间。最亮的金面在上腹，下面早些断开。
    yield draw('''
.
.........s
........sbs
........sd
.....sssds sss
...ssHlmdmHLs
..sLHYYYYYHLms
..sLHHHHHHLmds
..sLHHLHHLmmds
..slHHlmHLmlds
..smlHlmmldds
...smlHmmmldds
...smllmlldds
....sdmlldds
.....ssssss
'''.replace(' ', ''),'s:824919 d:a36316 m:bc821c l:d69b21 L:edb936 H:f5cc45 Y:fff388 b:9a6332')


if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    images = list(sprites())
    assert len(images) == len({image.tobytes() for image in images}) == 16
    for index, image in enumerate(images, 1):
        image.save(output / f'{index:02}.png')
