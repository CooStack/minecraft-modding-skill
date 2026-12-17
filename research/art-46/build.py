"""第二轮：逐格绘制，统一画布与成对剪影。"""
from pathlib import Path
import os
import sys
from zipfile import ZipFile, ZIP_DEFLATED

from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]/'scripts'))
from mc_pixels import draw

palette = {}
for keys,colors in [
    ('k','221928'),('abcde','382334 66343a 995031 d88940 ffc76a'),
    ('012345','172237 314057 52677a 819aaa c2d8dc f5ffef'),
    ('fghij','143734 126052 1d9a82 41e5bc b8ffda'),
    ('lmnop','38174d 682c92 a14bdd e397ff ffe0fb'),
    ('qrstu','531633 972443 db3e41 ff7540 ffd595'),
    ('vwxyz','33401d 5a7925 91b92e d4ed60 fff8ab'),
    ('ABCDE','47253a 88452d c77534 f0ab4a ffe69b'),
    ('FGHIJ','153760 206cb4 26b2ed 73eaff dcffff'),
    ('KLMNO','2f212c 6c4241 b87a55 efb979 ffead0')]:
    palette.update(zip(keys,['#'+color for color in colors.split()],strict=True))

cards = []
def pair(title,art,variants,tones=''):
    rows = art.split()
    alt = rows.copy()
    for line in variants.split():
        y,row = line.split(':')
        alt[int(y)] = row
    tint = dict(palette)
    for item in tones.split():
        tint[item[0]] = '#'+item[1:]
    sprites = []
    for grid,colors in [(rows,palette),(alt,tint)]:
        assert len(grid)<=16 and max(map(len,grid))<=16,(title,max(grid,key=len))
        im = draw([r.ljust(16,'.') for r in grid]+['.'*16]*(16-len(grid)),colors)
        crop = im.crop(im.getbbox())
        im = Image.new('RGBA',(16,16))
        im.paste(crop,((16-crop.width)//2,(16-crop.height)//2))
        sprites.append(im)
    assert sprites[0].getchannel('A').tobytes()==sprites[1].getchannel('A').tobytes(),title
    cards.append((title,sprites))

pair('铁锹','''
..........00000
.........0544430
........05444320
.......054443320
......0544333220
......044333220
.......0333220
......aeb0220
.....adca.00
....adca
...adca
..adca
.adca
adca
aca
.a
''','''
1:.........0545540 2:........05444320 3:.......054433420
4:......0544344320 5:......043343210 6:.......0334210
7:......aeb0210 8:.....adba.00 10:...aeca 13:acba
''','242535e 3929d99 4cdd7c8')

pair('矿脉扫描仪','''
...........00
........00.040
.....00004020
....03332040
...034443020
..034111430
.0341fgh140
.031fijhf10
.021fhhgf10
..021fff10
..0e21110
.0dc0210
0dcb000
0cb0
.00
''','''
2:.....00005030 3:....04331040 4:...03edce020 5:..034111320
6:.0311ffh140 7:.021fijfh10 8:.021gihff10 9:..021fgi10
10:..0e31120 11:.0ec0120 12:0dba000
''','h27bcd4 i67edff jdbffff')

pair('寻迹罗盘','''
......aaa
.....aeada
....aaabaaa
..aaeeeddccaa
.aeda11111adca
.ada11i1h11aca
ada1giiih111aca
ada11ijighh1aca
aca1hgiih111aba
aca111hg1111aba
.aca11g1111aba
.abcaa111aabba
..aabccdcbbaa
....aaabaaa
......aaa
''','''
3:..aazeddedcaa 4:.aeda1g1f1adca 5:.ada11h1i11aba
6:aea1gijji1g1ada 7:aca11ijighh1aca 8:aba1hgihg11faba
9:aca1g1ig1111aba 10:.aca11h1g11aba 11:.abdaa111aabca 12:..aabccdcbbaa
''','144204a f5b2866 g9352bc hcc71f1 if6b5ff jfff5f9')

pair('菌菇浓汤','''
........qqq
...vv..qtssq
..vxyv.qtssq
.aaawaaONNaaa
aeddCCDDNDDdea
adCEvxyCDDCCda
adcCCwDDCDEdca
abdddddddddcca
abccbbbbbbbcba
.abcccccccbaa
..abbbcccbba
...aabbbbaa
.....aaaa
''','''
1:...vv..qussq 2:..vyxv.qtsrq 3:.aaxwaaONMaaa
4:aeDDCCEDNCCdea 5:adCEvxyCDDEBda 6:adcDCwBDCECdca
7:abeedddccddcba 8:abccbbbbbbaaba 9:.abdccbccbbba 10:..abccbbcbba
''','Dffb62f Efff5a1')

pair('煎蛋培根盘','''
.....aaa..aaa
...aaqssaausra
..aussrrutsrra
.0arsrrusrrba0
044aaaaaaaavx40
0455OOOOO5vyw40
0345OeDDO55v430
02345EDDO554320
.0234555554320
..01234444310
....0000000
''','''
1:...aautraausta 2:..atsrruutsrra 3:.0arruutrrsba0
4:054aaaaaaaavx40 5:045555OOO5vyw30 6:0345OzDDO54v430
7:02345EDCO554310 8:.0134554444320 9:..01233443310
''','382acb5 4badce2')

pair('蜂蜜牛角包','''
.....AAAAA
...AAEEEDCAA
..AEDADDDCDCA
.ADDCADDDCADCA
.ADCCBCCCBAECA
AECBAABBBAACDA
ADCA..AAA..ABCA
ACBA.......ABDA
ABCA.......ABCA
.ACBA.....ABCA
..ABA.....ABA
...AA.....AA
''','''
1:...AAEzEDCAA 2:..AEzAEDDCEDA 3:.AEDCADEDBADCA 4:.ADCCBCCCBADCA
5:AzDBAABBBAADCA 6:AECA..AAA..ABDA 7:ADBA.......ABCA
9:.ADBA.....ABBA
''','B9d3c20 Cdd6621 Df89324 Effcb56')

pair('星雾药剂','''
.....aaaa
.....aeda
....044440
....032230
.....0400
....044230
...05444320
..054nnnon20
.054onppnmm20
.04onomnnmm10
.04nmmnnomm10
.03nmmmmnml10
..03nmmmml10
...02222210
....000000
''','''
1:.....adca 2:....054340 3:....033320 4:.....0430
5:....054330 6:...05433320 7:..05oppnon20 8:.054onmnomm20
9:.04nnmoponm10 10:.04nmmmonmm10 11:.03ommmmmlm10 12:..03nnmmll10
''','177468d 27472ad 39e9bd1 4bfcdf1')

pair('红葡萄酒','''
....qqqq
....qtsq
....qrrq
....kfgk
....kfgk
....kfgk
...khfgfk
..kigffffk
..khgqqqqk
..kgEENNNk
..kgEqsqNk
..kgNNNNMk
..kgrrrqqk
..kfqqqqqk
..kkkkkkkk
''','''
1:....qusq 2:....qddq 3:....kgfk 4:....kgfk 5:....kgfk
6:...kigffk 7:..kjhgfffk 8:..khfrqqqk 9:..kgzEEENk
10:..kfEqrsNk 11:..kgENNNMk 12:..kfrsrqqk 13:..kgrqqqqk
''','f1d3836 g426b44 h8ca856 ib7d782')

pair('青柠汽水','''
.........rrr
........rttr
..vv....rsr
.vxyv...rtr
vyyxxv..rsr
vx05555555550
.v04433333320
..05jijjiih10
..04iyiiihg10
..04iiihihg10
...0hihhhg10
...04hihhg10
...03hhggg10
...033444320
....0000000
''','''
1:........ruur 3:.vyzv...rur 4:vyzyxv..rsr
5:vy05554555540 6:.v05443444320 7:..05jjyiiji10 8:..04iyiiihg10
9:..05iihjihg10 10:...0hijhhg10 11:...04hihig10 12:...03ihggg10
''','g429132 h83be2f icbdf3d jfffaab')

pair('月牙法杖','''
..........aaaa
........aaeeaa
.......aeda
......aeda..l
......ada..lol
......adc.lopnl
.......acd.lonl
......laadddla
.....lnlaaaaa
....lnml
...adcl
..adca
.adca
adca
aba
.a
''','''
1:........aaEdaa 2:.......aEda 3:......azda..l 4:......aea..lpl
5:......adc.lopnl 6:.......aed.lnml 7:......laaeedla
8:.....lolaabaa 9:....lnml 10:...aEcl 11:..acba 13:aeca
''','l173759 m0c7697 n20bfc7 o81f6ef pfffedf')

pair('骑士剑','''
.............00
............050
...........0540
..........05420
.........05420
........05420
...aa..05420
...ada05420
....ada420
.....ada0
....acada
...aca.ada
..aca...aa
.aea
.aa
''','''
2:...........0550 3:..........05430 4:.........05420 5:........05420
6:...aa..05430 7:...aea05320 8:....aea320 9:.....aIa0
10:....abaea 11:...aca.ada 12:..aba...aa 13:.ada
''','2445569 3879aa5 4cbe1e7 5fffbed')

pair('等离子刃','''
............FFF
...........FIJF
..........FIJHF
.........FIJHGF
........FIJHGF
.......FIJHGF
......FIJHGF
....00IJHGF
....030HGF
....01300
...031I30
..0310020
.0310..00
0210
000
''','''
1:...........FFIF 2:..........FIIJF 3:.........FIJIGF 4:........FIJIGF
5:.......FIJIGF 6:......FIJIGF 7:....00JIGGF 8:....040IGF 9:....01200
10:...041I20 11:..0G10030 12:.0310..00
''','F471837 Gae1d55 Heb335a Iff755d Jffdbac')

if __name__=='__main__':
    face = Path(os.environ.get('WINDIR',''))/'Fonts/msyh.ttc'
    def font(size):
        return ImageFont.truetype(str(face),size) if face.is_file() else ImageFont.load_default(size=size)
    out = root/'icons'
    out.mkdir(exist_ok=True)
    board = Image.new('RGB',(1200,1184),'#10151f')
    pen = ImageDraw.Draw(board)
    for group,heading in enumerate(('工具','食物','药水与饮品','武器')):
        y = 12+group*292
        accent = ('#72d6bd','#ffb273','#c0a0f7','#8dc8ff')[group]
        pen.text((18,y+4),f'0{group+1}   {heading}',font=font(22),fill=accent)
        for col in range(3):
            n = group*3+col
            title,images = cards[n]
            x = 18+390*col
            pen.rounded_rectangle((x,y+46,x+381,y+281),radius=10,fill='#222c3b')
            pen.text((x+190,y+67),title,font=font(19),fill='#f2f5f8',anchor='mm')
            pen.line((x+190,y+96,x+190,y+257),fill='#36465a')
            for i,im in enumerate(images):
                tag = f'{n+1:02d}{"AB"[i]}'
                im.save(out/(tag+'.png'))
                left = x+23+i*191
                big = im.resize((144,144),Image.Resampling.NEAREST)
                board.paste(big,(left,y+94),big)
                pen.text((left+55,y+258),tag,font=font(17),fill=accent,anchor='mm')
                board.paste(im,(left+92,y+249),im)
    board.save(root/'review.png')
    with ZipFile(root/'icons.zip','w',ZIP_DEFLATED) as bundle:
        for path in sorted(out.glob('*.png')):
            bundle.write(path,path.name)
