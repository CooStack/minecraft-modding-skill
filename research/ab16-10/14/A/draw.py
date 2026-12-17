from pathlib import Path

from PIL import Image, ImageColor


def draw(rows, palette):
    colors = {key: (*ImageColor.getrgb('#' + value), 255)
              for key, value in (item.split(':') for item in palette.split())}
    colors['.'] = (0, 0, 0, 0)
    rows = rows.strip().splitlines()
    assert len(rows) <= 16 and all(len(row) <= 16 for row in rows), rows
    rows += [''] * (16 - len(rows))
    image = Image.new('RGBA', (16, 16))
    image.putdata([colors[c] for row in rows for c in row.ljust(16, '.')])
    return image


def sprites():
    # 裂片的厚端在左上，主脊向右下收窄。
    yield draw('''
.
..sss
.sbbds
.sbLmds
.sHmLbds
.sdbLmbss
..sdmbLmdds
...sdmbbmds
....sdbLmbds
....sddsbbmds
.....sddsbLdds
......sddbsmds
.......ssdbLdds
.........smbdds
..........ssss
''', 's:101923 d:192832 b:203946 m:23515d L:246475 H:488a97')

    # 升级符号压在直立模板正面，避开偏右的折侧。
    yield draw('''
.
.....ssssssss
....shhmmhmmcs
...shhhmmmmmcs
...shmmmmmmdcs
...shmmmDLmdcs
...smmmDCCLccs
...smmDCCCCDcs
...smdDCCCDDcs
...smmmdCDmdcs
...smdmmCDmdcs
...smdmmDdmccs
...scmmmmdcccs
....scddmccss
.....sssssss
''','s:421b22 c:5e3032 d:6a3438 m:793b3d h:934d4a D:457a84 C:6ca8b4 L:a4d6d5')

    # 染料从暖色托底向上堆起。顶面保持相接的紫色簇。
    yield draw('''
.
.
......sss
....ssLHHss
....sLHHmLms
.....sHLmhLHs
....smHLhLHms
...sLHHmhhmmds
...sHhLLdmhhmds
..sLhhmHhlmmdds
.smlhLmdmldmdds
smmhldmddmldmmss
sbfmdddmdddddbbs
.sbbfddmdddffbs
...sbbffbfbs
......sssss
''','s:482735 b:67453f f:9f7582 d:693181 m:88419d l:9b55ac h:ac58c9 L:c176dd H:dc9be4')

    # 树脂团的黏合凸簇和砖的平面截线采用同色系。
    resin = 's:7e2e1b d:a83f12 m:cd4e0b l:e66313 H:f88828 Y:ffb646'
    yield draw('''
.
.
........sssss
......ssHYYHms
.....smYHllHms
....sHYYHmllHms
...sHYYHllHlmdds
..sHllHlllmllmds
..slmlHlHmlmmds
.sHmllHmlmmdms
.slmmllmmdmlms
.sHllmlmmlHHllds
..ssssssssYHHmds
..........slmmds
...........ssss
''', resin)

    yield draw('''
.
.
..........sss
........ssHmls
.....sssHHmHmls
..sssHHmHllmHHls
.sYYYHHllmHYmlds
.sHYHHlmHYHmdds
smYYHmlHYHHmldds
smHmlHYHHmldmds
.slmHHHmlddddsss
..slmldddssss
...slmdss
....sss
''', resin)

    # 四臂向交心收敛。淡黄色限于交心，外缘保留冷灰青。
    yield draw('''
.
.
........s
.......sbs
......sblbs
......slhbs
....sslhHlbss
...sblhHYHhlbbs
..sblHYyyyHhbs
...sblhHYHhlbss
.....ssHYlbss
......slhbs
......sblbs
.......sbs
........s
''','s:526b6c b:7f9a9a l:a7beb8 h:cedbd0 H:e8edc7 Y:f6f2ab y:fff6c7')

    # 生熟共用肢块和腹下留空，调节脂面和受热边缘。
    rabbit = '''
.
..........sss
...ssss..sshmhs
..shhHhsslhHHhs
.shlHHhllHHHHlms
.shHhhHhHHHhhlms
.shlmmhlhhHlhhms
..sHlmslhhmlHhms
..shlmslhHhHhms
..smls.slHhhms
...sms..smlHhms
....ss...smlhms
..........smlms
...........ssss
'''
    yield draw(rabbit, 's:875b4e m:ab7968 l:d9a692 h:f5cebb H:ffead5')
    yield draw(rabbit, 's:61341d m:854627 l:ac6538 h:d8925f H:f0c29a')

    # 三件工具的受力轴共用木柄。头像的三种外缘各自取形。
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
''', 'a:30230e b:775622 B:98712e')
    heads = (
        (''' 
.
.........dd
........dHhd
.......dHghd
......dHgggddd
......dgglgHmd
.......ddlmHmd
..........dmMd
...........dd
''', 'd:164d4a g:249f90 m:1a837d M:32b9a3 l:54cbbb h:5ed2c0 H:96f0d5'),
        ('''
.
.......ddd
......dhlHd
.......ddhhLdd
.........dLlmd
.........dhlmd
..........ddd
''', 'd:262729 m:4d4e50 l:616368 h:87898a L:a2a6a5 H:babbb6'),
        ('''
.
.
......ddddd
.....dYHhHHdd
......ddddhHdd
..........dLHhd
..........ddYhd
............dHd
............dYd
............dYd
............dhd
.............d
''', 'd:513816 h:b48320 l:dcab2b L:eeb637 H:ffd84b Y:fff28b'),
    )
    for design, palette in heads:
        tool = shaft.copy()
        tool.alpha_composite(draw(design.strip(), palette))
        yield tool

    # 木炭用少量暖灰断面提亮，背光处连成块。
    yield draw('''
.
.......ssss
.....ssmmdds
....sdmLMmlds
...sdmMLhldmds
..sdmodMLldddds
..sdddlmmddmdds
..smdldddmdmds
..sdddlmddddds
..sdmdddddmdds
..sddddddmddds
...sdddddddds
....sdddddds
.....ssddsss
......ssss
''', 's:15120f d:29241d m:36302a o:1e1b17 l:422f22 M:554a3b L:655749 h:786c5a')

    yield draw('''
.
.
.
.
.
........ss
......ssLHs
.....sLHHLs
.....sLmlds
....smddmms
....sdmmss
.....sss
''', 's:653322 d:924831 m:ac6041 l:c17149 L:e28d61 H:f1b286')

    # 锭的左端截面与近侧连起来，顶部保留较宽的银灰亮面。
    yield draw('''
.
.
...........ss
........sssLms
.....sssLHHHhms
..sssLHHHHhhHLms
.sHLHHHHHHhHHLmd
sLHHHHHHhHLmmdds
sLhHHHhHLmmdddms
sLlmhLLmmdddmmms
sLmmhmmddmmmmss
.sLmmdmmmmsss
..sLdmsssss
...sss
''','s:555961 d:727881 m:a1a7aa l:bfc4c3 L:e1e4df h:ccd1cd H:dce0da')

    # 缺角的断面分出皮、馅和较薄的底层。
    yield draw('''
.
.
.
.
......sssss
....ssHHHhHss
..ssHhmlmmlhHss
.sHhmlHmmllmhHs
.sHlmlmlLdmlhHs
.sHhmlmdldmlhHs
.slmdddLldmlhHs
..sd.sLlddlhHds
......sdhHhhds
......sdhddss
.......ssss
''', 's:80582c d:9c613d m:c57a40 l:d99058 L:e5a17a h:e5b15f H:f7cd79')

    # 盆口的内壁是有色深层，厚近沿压住后壁。
    yield draw('''
.
.
......ssss
....ssdddmss
...sdmxxxxmds
...slxxxxxxms
...sdHHmmmhds
...sLHhmmmds
....sLhhmdds
....sLhmmdds
.....sLmmds
.....sdmdds
......ssss
''', 's:592b22 d:7e4435 m:95604e x:6a3529 l:a46a50 h:b47760 L:c38a6c H:dda283')


if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    art = list(sprites())
    assert len(art) == len({im.tobytes() for im in art}) == 16
    for index, im in enumerate(art, 1):
        im.save(root / f'{index:02}.png')
