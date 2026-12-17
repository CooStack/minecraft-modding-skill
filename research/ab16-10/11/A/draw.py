from collections import Counter
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import ZipFile

from PIL import Image, ImageColor, ImageOps


def draw(matrix, palette):
    rows = matrix.strip().splitlines()
    assert len(rows) <= 16 and all(len(row) <= 16 for row in rows), rows
    colors = {key: (*ImageColor.getrgb('#' + value), 255)
              for key, value in (pair.split(':') for pair in palette.split())}
    colors['.'] = (0, 0, 0, 0)
    rows += [''] * (16 - len(rows))
    image = Image.new('RGBA', (16, 16))
    image.putdata([colors[c] for row in rows for c in row.ljust(16, '.')])
    return image


def sprites():
    # 环由右上接到牌肩。牌身窄端顺轴加宽，中央留一片连续的明面。
    yield draw('''
.
............cc
...........cbac
...........c..c
..........cb..c
........scsccac
.......sHhssds
......sHHhlmds
.....sHHhlmmms
....sHHhhlmmms
...sHhlhmmmms
..sHhllmmmms
..smllmmdss
...smmdss
....sss
''', 'c:61452c b:e5c491 a:8f6c48 s:855c3a H:f1d3a0 h:e2bd85 l:cfa570 m:ba8c59 d:a27850')

    # 先排远后近的口沿。内壁有深色区，亮的近沿盖住内壁下缘。
    yield draw('''
.
.
.
......dddde
....ddmmmnnee
...dlmpxxxmmne
..dlpxxxxxxpne
..dHlHhnmmmmed
..dmHHhhnmmee
...dnHhmmmee
...dmhhmmmee
....dmhmmee
....dnmmee
.....dnee
......ddd
''', 'd:793d2d e:5f302b p:91412d x:492c25 m:ba6244 n:a7553d l:dc8158 h:d77b58 H:ed9c6e')

    # 钥首、锁齿和柄是一套金属件。两个眼窝留在头内。
    key = '''
.
.........sss
........sHHHs
.......sHHhms
.......shEHEs
.......smEmEs
.......smsmds
......sHsdss
.....sHmds
....sHmds
...sHmds
..sHmdshs
..sHmdshs
...smmss
....ss
'''
    yield draw(key,'s:642b19 H:f3b25e h:dc8541 m:c47232 d:924420 E:2f9eb0')
    yield draw(key.replace('.........sss','........sssss').replace('.......sHHhms','......ssHHhmss').replace('.......smEmEs','.......sdEdEs'),
               's:192f3a H:8299a5 h:5a7488 m:4c565f d:363f4b E:54d4c7')

    # 旋风棒是连续的窄轴，旋带绕杆交叠。两端均有收口。
    yield draw('''
.
.............ss
............sHs
...........sHms
..........shms
.........sHLs
........sHLs
.......sHmss
......shms
.....sHLs
....sHLs
...sHmss
..shms
.sHLs
..ss
''', 's:3b5762 H:e9f9ed L:b5e3de h:91cbd1 m:67a2b4')

    # 风弹以合拢的团形风涡表示，中心回卷和薄边留在轮廓内。
    yield draw('''
.
.
.......sssss
.....sslHHhss
....slHHHhmmss
...slHHhmssss
..slHHmssmhlss
..sHHhssmHHhms
..sHhmsmHhmsms
..sHHlmsmssms
...sHHllmmhss
...smHHHhlss
....smmmmss
......sss
''','s:6f9fa8 m:9fcbcf l:bce5e2 h:d9f3ef H:f6fffa')

    # 犰狳甲面沿脊线交错，留出较宽的根部和偏心尖端。
    yield draw('''
.
.
.....ddd
...ddlHldd
...dlHHcmmdd
..dlHHcllmdd
..dlHcllHcmmdd
..dlcllHcllmmdd
...dclHcllHcmd
...dlccllHcmd
....dlcllcmd
.....dmccmd
......dmdd
.......dd
''','d:65443c m:915b4c c:9f6553 l:c7866a H:dda084')

    # 海龟鳞甲保留平宽的上缘、外凸中央脊和较短的下缘。
    yield draw('''
.
.
.....ssssss
...ssLLggmgss
..sgLHLggnmgms
..sgLHggmngmms
..sgLgLggmgmms
..sggggnmngmms
...sgLggmggms
...sgggmnmms
....sgMmggs
.....smmms
......sss
''','s:31543a m:4a7045 n:56824a M:638a4c g:709e54 L:90b85f H:b3d674')

    # 平摊皮革用收腰及四角支脚，纵向皮纹不隔断主面。
    yield draw('''
.
......ssss
..ss.slLmms.ss
..smslLlmmmsms
...slLlhlmmms
...slmhlmlmms
....sLhlmmms
....sllmhmms
....slmllmms
....sLhlmlms
...slLhlhmmms
...slhlmmmlms
..slmmssmmmms
..smss..ssmss
...s.......s
''','s:663923 m:9d5630 h:b76c3e l:ba753f L:d49558')

    # 刷毛、铜箍和木柄分到轴的三个区段。铜箍横过毛根。
    yield draw('''
.
..........sss
.........sHHfs
........sHhhffs
.......sHhhfms
......sfhfbcs
......sbCccs
.....sCccs
....sbods
...sbods
..sbods
..sods
...ss
''','s:65452e H:f1d698 h:dbc281 f:c3a274 m:997c55 c:a9512e C:e69a62 b:d38959 o:ac7441 d:8a5731')

    # 三种陶片的图案压在同一正面，断口和折边共用。
    clay = '''
.
........sssss
......ssllllns
..ssssllllllns
..slh11111mns
..slh22222mns
..slh33333mns
..slh44444mns
..snh55555mns
..ssm66666mnnss
....sh77777mnns
...slhmmmmnnnns
..slhmmnnnnss
.slnnnnnnss
.ssssssss
'''
    palette='s:694432 n:925b45 m:a76a4d l:c0835e h:b57756 a:794836 b:653829'
    for motif in (
        'hhbaa hbahb hbmhb hbmhb hhmhb hhbmb hhbbb',
        'hhbaa hbhba habhb hhbhh hbham bhmmh hmmmm',
        'hhbhh hbabh bmmmb hbbbh hbabh hhhbh hmmmh',
    ):
        form=clay
        for number,row in enumerate(motif.split(),1):
            form=form.replace(str(number)*5,row)
        yield draw(form,palette)

    # 螺壳有扁圆外腹，旋沟向中心收卷，开口暗侧受近缘遮挡。
    yield draw('''
.
.
......ssss
....ssHHLlss
...sHLmmhHLls
..sHLmotmhHmls
..sHmtHLomhLms
..sLmtHLmthLms
..sLmhottmHmmms
..slLmhhHLmmmds
...sllHHLmlddds
...smmmlldddds
....smmmmddss
.....ssssss
''','s:744c3e o:794738 t:875044 d:935b4c m:ae7763 l:bc8b72 h:d69a75 L:e9b88d H:f7d5aa')

    # 海洋之心是蓝色珠宝团块，中央保留弯亮面，冷底留蓝而非纯黑。
    yield draw('''
.
.
.......sss
.....ssmmnss
....smllnnnds
...smHLlnnddns
..smHLnnddcdns
..smLnnndcddns
..sllnndcddmls
..smnnndddmLls
...smnddddLhls
...sdmnndmlls
....smmnnmls
......ssss
''','s:163d65 d:205e8d c:256fa5 n:2876ad m:398fc2 l:55b6dc L:83dbed H:bfecf5 h:a1e5ef')

    # 幻翼膜为一片有张力的薄膜。凹口沿可见骨缝收窄。
    yield draw('''
.
.
............ss
..........ssLHs
........ssLHHhs
..ss..ssLLhHhhs
..shssLLHhLhds
...shLHHllhds
...sLHhhmmhds
....sHLhmmds
....sLlmmmds
.....smmssds
.....sds..sds
......s....ss
''','s:625451 d:978478 m:aa9988 h:ddcead l:b8a994 L:d4c5a4 H:f4e6c4')


def matrix(image):
    rows=[[image.getpixel((x,y)) for x in range(16)] for y in range(16)]
    light=ImageOps.grayscale(image)
    usage=Counter(c for row in rows for c in row if c[3])
    colors=sorted(usage,key=lambda c:(299*c[0]+587*c[1]+114*c[2],c))
    keys=dict(zip(colors,'123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'))
    lines=[f'画布 {image.size}，可见 {sum(usage.values())}，边界 {image.getbbox()}，行宽 {[sum(c[3]>0 for c in row) for row in rows]}',
           ' '.join(f'{keys[c]}=#{c[0]:02x}{c[1]:02x}{c[2]:02x}/{c[3]}×{usage[c]}' for c in colors)]
    for y,row in enumerate(rows):
        rgb=''.join(keys.get(c,'.') for c in row)
        gray=''.join(str(min(light.getpixel((x,y))//26,9)) if c[3] else '.' for x,c in enumerate(row))
        shape=''.join('#' if c[3] else '.' for c in row)
        lines.append(f'{rgb}  {gray}  {shape}')
    return '\n'.join(lines)


def sheet(images, columns):
    rows=(len(images)+columns-1)//columns
    page=Image.new('RGB',(columns*86,5*rows*68))
    for state,bg in enumerate(('#8b8b8b','#c6c6c6','#353943','#8b8b8b','#8b8b8b')):
        top=state*rows*68
        page.paste(bg,(0,top,page.width,top+rows*68))
        for i,src in enumerate(images):
            im=src
            if state>=3:
                im=ImageOps.grayscale(src).convert('RGBA') if state==3 else Image.new('RGBA',(16,16),'#24262c')
                im.putalpha(src.getchannel('A'))
            x,y=i%columns*86,top+i//columns*68
            page.paste(im,(x+2,y+25),im)
            zoom=im.resize((64,64),Image.Resampling.NEAREST)
            page.paste(zoom,(x+20,y+2),zoom)
    return page


def main(jar=None):
    root=Path(__file__).resolve().parent
    topics=(root.parent/'topics.txt').read_text(encoding='utf-8').split()
    items=list(sprites())
    assert len(items)==len(topics)==len({im.tobytes() for im in items})==16
    assert len({im.getchannel('A').tobytes() for im in items[10:13]})==1
    report=['三列为色值代号、明度十分位和剪影。']
    final=[]
    for i,(topic,im) in enumerate(zip(topics,items,strict=True),1):
        path=root/f'{i:02}.png'
        im.save(path)
        with Image.open(path) as file:
            assert (file.format,file.mode,file.size)==('PNG','RGBA',(16,16))
            assert set(file.getchannel('A').getdata())=={0,255}
            final.append(file.copy())
        report.append(f'{i:02} {topic}\nSHA256 {sha256(path.read_bytes()).hexdigest()}\n{matrix(final[-1])}')
    sheet(final,4).save(root/'self-check.png')
    if jar:
        names=('lead saddle painting flower_banner_pattern bowl bucket cauldron blaze_rod stick blaze_powder '
               'fire_charge rabbit_hide prismarine_shard feather bone brick arms_up_pottery_sherd friend_pottery_sherd '
               'blade_pottery_sherd emerald ender_pearl ghast_tear shulker_shell').split()
        assert set(names).isdisjoint((root.parent/'ids.txt').read_text(encoding='utf-8').split())
        refs=[]
        with ZipFile(jar) as bundle:
            assert json.loads(bundle.read('version.json'))['id']=='26.4'
            for name in names:
                with Image.open(BytesIO(bundle.read(f'assets/minecraft/textures/item/{name}.png'))) as im:
                    refs.append(im.convert('RGBA'))
                report.append(f'近邻 {name}\n{matrix(refs[-1])}')
        sheet(refs,6).save(root/'neighbors.png')
    (root/'self-check.txt').write_text('\n\n'.join(report)+'\n',encoding='utf-8')


if __name__=='__main__':
    main(*sys.argv[1:])
