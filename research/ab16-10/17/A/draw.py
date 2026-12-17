from pathlib import Path

from PIL import Image, ImageColor


def sprite(pattern, palette):
    rows = pattern.strip().splitlines()
    assert len(rows) <= 16 and all(len(row) <= 16 for row in rows), rows
    colors = dict(pair.split(':') for pair in palette.split())
    rgba = {key: (*ImageColor.getrgb('#'+color), 255) for key, color in colors.items()}
    rgba['.'] = (0, 0, 0, 0)
    im = Image.new('RGBA', (16, 16))
    im.putdata([rgba[key] for row in rows + ['']*(16-len(rows)) for key in row.ljust(16, '.')])
    return im


def dye(top, pigment):
    # 有色粉体在各自的外缘转暗，暖褐边从托底两侧接入。
    foot = '''sauvmmdmdmdmsuas
saTvvdmddmdvTuas
..svVTvvvvvuss
....ssVTuvss
......ssss'''
    wood = 's:412520 a:614034 u:856853 v:93795c V:b2a17a T:a18c67'
    return sprite(top.strip()+'\n'+foot, wood+' '+pigment)


def artworks():
    yield dye('''
.
.
.
....eee
...eHHLe..ee
..eHHHLle.eHe
..eLHHlHLLHHle
..eLHLLHLHLLme
..emlLLlLLLmde
..edmLmlLLmlde
.seddmlmLmmmdes
''','e:345e91 d:3d65a1 m:5488ce l:719fe6 L:94bdf6 H:cee8fc')

    yield sprite('''
.
.
.....mmmmmm
...smmhHhmmss
..smHhHHhHhmms
.smHhKKHHhHHhms
.smhHKKhhbHhHms
.smHHhhhHHHbhms
.smhHbHHhHHhHms
.smHHhhhKKhHmms
.sdmhhhHKKhbhds
..sdmbhhmmmdss
...ssddmdmsss
.....ssssss
''','s:4d2d1a d:87512e m:b6783b h:d88848 H:e89c56 K:532d19 b:704220')

    yield sprite('''
.
.
.
.......ss
......sdYs
.....sdLHlds
....sdHLlddds
...sdHHlHdmdss
..sdLLldmHldds
..sdHLldmLddds
..smdYHLLdddss
...sdmldmdmds
....ssdmddss
......ssss
''','s:593923 d:885327 m:a46837 l:da914a L:efab59 H:ffc577 Y:ffe1ae')

    yield dye('''
.
.
.......ee
.....eeHHle.ee
....eLHHHlm eHLe
...eLLlHHLmLLme
...elLllHLLHlme
..eLmlLLHLLLLme
..emlmLLlmLmde
..emlmlmlLlmde
.semmdlmmdmddes
'''.replace(' ',''),'e:164b60 d:175773 m:25728e l:3787a3 L:50a7c3 H:74cddd')

    yield dye('''
.
.
......eee
.....eHHLe
.....eHHLleeee
....eLHlLHLLHLe
...eLLmHLmlHLme
..eHHLlllLHLme
..eHHHLlLLLlmd
..emLlHHlLLmdd
.semmlLLlmmdde s
'''.replace(' ',''),'e:924908 d:a64b0b m:bd5b09 l:dc801e L:ef9b2d H:ffd184')

    yield dye('''
.
.
..........ee
.........eHLe
...ee...eHHHe
..eHHe..eHLHe
..eHLLeelHHHle
.elLHHLHLLHlLle
.ellHLLHLHlLmde
.elmLLlLlLLlmd e
.sedlLmLlmLmdes
'''.replace(' ',''),'e:903d70 d:9d5294 m:b966a5 l:d583b5 L:f4b3d4 H:ffdae7')

    yield sprite('''
.
.
.......sssss
......sdLhmds
.....smLHLldds
....smLHmldmds
....smhmlmLmds
....slhHmlhmds
...smLmlmLmds
..smHLdmhLdds
..smlhmdmlmds
..sLdmmhldds
..smLhldsss
...ssss
''','s:0f2c68 d:1b4289 m:325db6 l:4571ce L:6087df h:547cd7 H:83a1ee')

    # 各晶枝共根，茶灰裂隙在暖白晶面间分隔方向。
    yield sprite('''
.........sss
........sHHls
..sss..sHHHls
.sLLls.sHHHlds
.sLHHLsdHHLLds
.sLLLhdhHllmds
.sdhhlmHLlmmds
...sdhmhLlddHhs
...sldhlLlmLlds
..sdhdhlLldmHls
..sHHdhlmlmdLls
..sHLldhlldHLls
..shlldhldhllls
...sls.lls.llss
...ss..ss..ss
''','s:76625d d:928279 m:aa9685 l:c6b49e h:d9cdbd L:ede4d8 H:fcf8ef')

    yield sprite('''
.
.........ss
.......ssHLs
.....ssHHlmds
...sslHLlmdmds
..slHmmLmldmdss
.sdlmLHmlmdmss
..sdmlmLmmdss
...ssmdmssss
..smdssssdsms
.sdmmlmmdmLlds
..slmmmdmldss
...smmLmdss
....sdmss
.....ss
''','s:271509 d:49291e m:603a2c l:6c4940 L:846963 H:a09185')

    yield sprite('''
.
.
...ss
...sHLss
..sLHmLHs
...sHLLLHss
...smLHLlLhss
....smLhLHLlmds
....sLmhLLLmds
.....smLHLLmds
.....sLmhLmds
......smLmmds
......smdmds
.......smms
........ss
''','s:326757 d:3c7768 m:458773 l:539781 h:6ca99a L:85bcaa H:a9d6c8')

    yield dye('''
.
.
..........eee
.........eHHLs
.....ee.eHHHLs
....eHHeeHHLds
....eHHHLHLmds
..eeLHHLmmLmds
.eHHLHLHLLHLmds
.eLHHLHLLHHmmds
.sedLmLlmLmdmds
''','e:793e85 d:772a76 m:a64fa3 l:b759b1 L:d477cd H:eaa9eb')

    # 肉和根菜的亮色在口沿上方，木色侧壁沿下缘连续。
    yield sprite('''
.
.
.
.
.
.......rs
.....rrHHrr
...rsHHrYYrrs
..rYlHHrrhHYrs
..sggmrrmlmgbs
..sfdbbbbbbdbs
...sfddddddbs
....sbbdbbs
......ssss
''','s:291a08 b:47320d d:6c4d16 g:845c20 f:967039 m:954822 r:995030 l:c0703f h:df8d52 H:f4b771 Y:f9a437')

    yield sprite('''
.
.
......sss
.....sHrrs
.....srRrr..ss
..dg.sRrrs.sHrs
..dggdsss..srRs
..dgddgsdggrRrs
..dgss..gdgsss
...ssrssgdggd
..ssHrrsgd
.dsrRRrs
.dsrRrss
...sss
''','s:4a1b1d r:882829 R:ad211d H:e34e72 d:2c5031 g:407b42')

    yield sprite('''
.
.
.
.
.....a
.....ab.....a
.....ba..a..ab
.........ab.ba
...aba...ba
...b
....b..a...aba
...ba.aba..ba
.......ba
''','a:bcaa72 b:d6d7a9')

    yield sprite('''
.............sss
............sHms
...........sHLms
..........sHLms
.........sHLms
........sHLms
..ss...sHLms
..sds.sHLms
...smsHLms
...smLLms
....smds
...sdsdss
..sbs.smds
ssbs....ss
sbs
sss
''','s:2b2110 d:563d18 m:6a5122 L:8f7031 H:a78443 b:8b6530')

    yield sprite('''
.
.
.
.
......sss
.....sLHls
.....sLYHds
.....sLHlds
.....sHHLds
......sLlds
......smds
.......ss
''','s:704b14 d:9a641a m:c18120 l:dea52b L:efc64a H:ffe774 Y:fff9bd')


if __name__=='__main__':
    output = Path(__file__).resolve().parent
    art = list(artworks())
    assert len(art) == len({im.tobytes() for im in art}) == 16
    for i, image in enumerate(art, 1):
        image.save(output/f'{i:02}.png')
