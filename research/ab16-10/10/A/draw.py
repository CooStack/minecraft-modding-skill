from collections import Counter
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import json
import sys

from PIL import Image, ImageColor, ImageOps


def ink(shape, palette):
    rows = shape.strip().splitlines()
    assert len(rows) <= 16 and max(map(len, rows)) <= 16, rows
    colors = {k: (*ImageColor.getrgb('#'+v),255) for k,v in (p.split(':') for p in palette.split())}
    colors['.'] = (0,0,0,0)
    image=Image.new('RGBA',(16,16))
    image.putdata([colors[c] for row in rows+['']*(16-len(rows)) for c in row.ljust(16,'.')])
    return image


def sprites():
    # 已处理的完整软果。阴影在瓣缝内，浅色果肉没有碎片或晶体切角。
    yield ink('''
.
.
........dd
......ddcdd
....ddclRpdd
...dcplhhppdd
..dcklHhhhpkdd
..dkphHHhlpkmdd
..dplhHhlppmddd
..dphhllpckmdd
...dppckkkmddd
...dkkmckmddd
....dmkmmmdd
.....dmmddd
......dddd
''','d:4f304b c:78496c p:aa608c k:90517e m:704163 l:c783aa h:e8a8c5 H:f8c7da R:b884a4')

    # 炖菜压在近沿后，露出低汤面；最下一行是连续碗足。
    yield ink('''
.
.
.
.
.
.....abbbba
...abcQquecca
..bcQqYqYQqedba
..bggfeQqQeebba
..bfcbbbcbbbba
...bfddeedcba
....bbcccbba
......aaaa
''','a:221705 b:38260c c:473312 d:644222 e:77502a f:845b2c g:a7793e Q:b09047 q:d3b364 Y:eed68b u:79874b')

    # 打开的一册向两边展开，封面在下面。羽片斜向上，轴根压在中缝附近。
    yield ink('''
.
............s
...........sb
..........sFbs
.......s.sFFs
.....ssssFFs
...ssPlpsFFs
..sPlwlpTFsdds
.sPlwflTFsLlLds
.sPlwfTTsLplLdss
tsPllTsPLwlLLdds
.tssPlPPwllLddst
..ttdPPlllLddst
...ttddLLddsst
.....tttstt
''','s:5e4938 b:b0bbc0 F:f6f5ec T:d7d3cf d:997350 P:f7e4bc l:ead3a2 L:d1b786 w:bc9d6a f:ddc294 p:d5ba8c t:713d36')

    # 两册成品共用斜封面与页侧。亮页沿左下近端转折后通往右边长边。
    book = '''
.
........dd
......ddhhdd
....ddhhmhmdd
..ddhmmhMhmhdd
.dhhmmMmmmdmhd
.dhhmMmmmmhmmdd
dhhMhmhmmmddddd
.dwhhhmmdddpppwd
.dwphhdddppPPpd
..dwPddPPPPppdd
...dwPPPppdddt
....dwpdddt
.....ddtt
......d
'''
    yield ink(book,'d:512929 t:392722 h:b1543b m:93422e M:a04a35 w:e3c89a P:f5e6c1 p:d2b788')
    yield ink(book.replace('Mhmh','Mqhq').replace('Mmmmm','Mqmqm').replace('ddpppwd','ddkKpwd').replace('ddppPPpd','ddkKPPpd'),
              'd:48263d t:322430 h:96537e m:7c365a M:ac6088 q:b27a9f w:e2c19d P:f4e0c6 p:d0ad9d k:b58848 K:e9cb79')

    # 图面展开，可见纸边及斜向翻卷。两状态沿用同一张图纸的外轮廓。
    sheet = '''
.
.....xbbb
....xaaffxbb
...xlhhllfafxbb
..xlhhFFhFFhhfb
..xlhFHHhhFFhfx
..xlhFFFFhhHhfx
..xlhFhFhhhfhfx
..xlhhFFFhFhfxx
..xlfhhFhhhlfax
...xfaalhhlfLax
....xxbaffaLLax
.......xxaLaax
.........xxx
'''
    yield ink(sheet,'x:86674c b:ad8c66 f:ccac77 F:f2dcad H:f8e5bf h:e9cf9b l:dbbe8a a:bc996d L:e6cb94')
    yield ink('''
.
.....xbbb
....xaaffxbb
...xlhhllfafxbb
..xlhGGGwwGhhfb
..xlhGqGwwGghfx
..xlhqqGgWGGgfx
..xlGqqggWWggfx
..xlGgGggwwGGxx
..xlfGGGgwwlfax
...xfaalwWlfLax
....xxbaffaLLax
.......xxaLaax
.........xxx
''',
              'x:846548 b:a58460 f:c7a572 F:edd5a5 H:f2dda5 h:e4cc97 l:dac08b a:b99668 L:e2c78f g:9ca86b G:b7b877 w:78a9b2 W:93bbc0 q:7c9763')

    # 单张纸比卷图薄，保留右下窄侧影及一处卷角。
    yield ink('''
.
.
..........ss
........ssFbs
......ssFFhFbs
....ssFFFFhFFbs
..ssFFhFFFFFFLs
.sFhFFFFFFFLLbs
.sbLFFFhFLLbbss
..sbLLFLLbbsss
...sbbLbbsssb
....sbbsbbb
.....sbb
......s
''','s:8b8b85 b:b7b6af L:d7d5cd h:eeece1 F:f9f7eb')

    # 挂签孔位靠单个窄头，纸面保持无字，尖端到签身连成一条轴。
    yield ink('''
.
.
...........ss
..........sHss
.........sH.hs
........sHL.ms
.......sHLhsss
......sHLhhms
.....sHLhhms
....sHLhhms
...sLhhmms
..sLhhmms
..smhmms
...sms
....s
''','s:7b5636 H:efcc91 L:dfb27a h:cd9c64 m:b07f4d')

    # 方框有悬挂点和退入的深色背板。亮绿光感来自倒角和局部材料色。
    yield ink('''
.
.......dd
......dmd
.dHlHLHlLHLHlLd
.Lggmmgggmmggmd
.Lgmmmmmmmmggmd
.LgssuUsuusgmd
.LgsuUuuUusmmd
.LgsuUuuuusggd
.LgsUuUuuusgmd
.LgsuUuuuUsggd
.Lgssssssssgmd
.Lggmggmgmgggd
.dggggmggmggmd
.ddddddddddddd
''','d:294740 m:2e6055 U:655334 u:54442c g:4a7c62 s:3f3825 L:a6cb77 l:c9e891 H:f1edaa')

    # 先验口沿、截面与连续底部，再画无釉的陶土。
    yield ink('''
.
.
.
.....sssssS
...ssddmmdsSS
..sHhddxxdmmSS
..shHhhnnnmmSS
...smHhhnmmSS
...smhhhnmmSS
....smhnmmSS
....smhnmSSS
.....snmmSS
.....snmSSS
......SSSS
''','s:7d392a S:572d2e d:9f5139 m:b56249 x:4b2725 h:d48060 H:e99b73 n:c16b53')

    # 花样与地球用同一张卷起的纸。符号限于打开的纸腹。
    scroll='''
.
...sssssssss
..sLLHHHHLLLds
.sLHhhhhhHLdms
.smLhLLLhLdmds
..smmddddmdss
...sHLhhLLms
...sHL111Lms
..sLh22222hmds
..sLH33333hLms
..sHL44444hmds
..sLH55555hLms
..sLh66666Lmds
..sLHHhHLhLmds
..sssssssssds
'''
    parchment='s:886c50 L:d6bc92 H:f7e5bb h:e9cf9f m:ba9a70 d:a5845e G:82744e e:9d895b o:756548'
    def pattern(motif):
        shape=scroll
        for i,row in enumerate(motif.split(),1):
            shape=shape.replace(str(i)*len(row),row)
        return ink(shape,parchment)

    yield pattern('hhh hGGGh GooeG GeoGG GeooG hGGGh')

    # 右上为收尖的药筒，左下为导杆，带纹沿筒身横向行进。
    yield ink('''
.
............ss
...........span
..........spHnn
.........srpHnn
........srprrd
.......spprrd
......sppHHd
.....srpHrd
....srrrdd
.....sdm
....sbm
...sbm
..sbm
..sm
''','s:663d34 d:8f382a p:d64c38 r:bd402e H:f5e6c6 a:e36950 n:b34130 b:ae8442 m:80552d')

    # 两砖沿斜长轴共用模具，有顶面、窄端与连续低侧壁。
    brick='''
.
.
..........ss
........ssHHs
.....sssHhHHhs
...ssHhhhHHhmhs
..sHhhhhhHhmhmds
.sHhhhhHhmmdddds
.sHHmmmddddmmdds
.shmmddddmmddds
..smmmmmmddddd
...smdddddss
....sddss
.....ss
'''
    yield ink(brick,'s:6d3228 H:dd9066 h:c87952 m:ab5c3c d:934a34')
    yield ink(brick,'s:291f24 H:6d4c51 h:65434b m:54343f d:412a33')

    yield pattern('hhh hGeGh GeeoG heoeh GeheG hhGhh')


def matrix(im):
    rows=[[im.getpixel((x,y)) for x in range(16)] for y in range(16)]
    gray=ImageOps.grayscale(im)
    counts=Counter(c for r in rows for c in r if c[3])
    selected=sorted(counts,key=lambda c:(299*c[0]+587*c[1]+114*c[2],c))
    keys=dict(zip(selected,'123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'))
    report=[f'{im.mode} {im.size} 可见 {sum(counts.values())}，bbox {im.getbbox()}；行宽 {[sum(c[3]>0 for c in r) for r in rows]}',
            ' '.join(f'{keys[c]}=#{c[0]:02X}{c[1]:02X}{c[2]:02X}×{counts[c]}' for c in selected)]
    for y,r in enumerate(rows):
        exact=''.join(keys.get(c,'.') for c in r)
        lum=''.join(str(min(gray.getpixel((x,y))//26,9)) if c[3] else '.' for x,c in enumerate(r))
        alpha=''.join('#' if c[3] else '.' for c in r)
        report.append(f'{exact}  {lum}  {alpha}')
    return '\n'.join(report)


def sheet(images,columns):
    lines=(len(images)+columns-1)//columns
    panel=Image.new('RGB',(columns*86,lines*68*5))
    for phase,ground in enumerate(('#898989','#c8c8c8','#383a43','#898989','#898989')):
        y0=68*lines*phase
        panel.paste(ground,(0,y0,panel.width,y0+68*lines))
        for i,im in enumerate(images):
            if phase>=3:
                alpha=im.getchannel('A')
                im=(ImageOps.grayscale(im).convert('RGBA') if phase==3 else Image.new('RGBA',(16,16),'#232431'))
                im.putalpha(alpha)
            x,y=(i%columns)*86,y0+(i//columns)*68
            panel.paste(im,(x+1,y+26),im)
            zoom=im.resize((64,64),Image.Resampling.NEAREST)
            panel.paste(zoom,(x+20,y+2),zoom)
    return panel


def main(jar=None):
    out=Path(__file__).resolve().parent
    topics=(out.parent/'topics.txt').read_text(encoding='utf-8').split()
    drawn=list(sprites())
    assert len(drawn)==len(topics)==len({im.tobytes() for im in drawn})==16
    for a,b in ((3,4),(5,6),(11,15),(13,14)):
        assert drawn[a].getchannel('A').tobytes()==drawn[b].getchannel('A').tobytes()
    logs=['色值、明度十分位、剪影来自解码后的原始 16×16 像素。']
    final=[]
    for i,(name,im) in enumerate(zip(topics,drawn,strict=True),1):
        path=out/f'{i:02}.png'
        im.save(path)
        with Image.open(path) as saved:
            assert (saved.format,saved.mode,saved.size)==('PNG','RGBA',(16,16))
            assert set(saved.getchannel('A').getdata())=={0,255}
            final.append(saved.copy())
        logs.append(f'{i:02} {name}\nSHA256 {sha256(path.read_bytes()).hexdigest()}\n{matrix(final[-1])}')
    sheet(final,4).save(out/'self-check.png')
    if jar is not None:
        names=('chorus_fruit beetroot_soup mushroom_stew book feather knowledge_book skull_banner_pattern '
               'creeper_banner_pattern item_frame bowl firework_star arrow stick resin_brick clay_ball '
               'iron_ingot leather painting cauldron bucket glass_bottle').split()
        assert set(names).isdisjoint((out.parent/'ids.txt').read_text(encoding='utf-8').split())
        refs=[]
        with ZipFile(jar) as archive:
            assert json.loads(archive.read('version.json'))['id']=='26.4'
            for name in names:
                with Image.open(BytesIO(archive.read(f'assets/minecraft/textures/item/{name}.png'))) as ref:
                    refs.append(ref.convert('RGBA'))
                logs.append(f'近邻 {name}\n{matrix(refs[-1])}')
        sheet(refs,6).save(out/'neighbors.png')
    (out/'self-check.txt').write_text('\n\n'.join(logs)+'\n',encoding='utf-8')


if __name__=='__main__':
    main(*sys.argv[1:])
