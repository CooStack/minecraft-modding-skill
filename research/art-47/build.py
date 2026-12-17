"""新题盲评：用原生像素格绘制两版独立构图。"""
from pathlib import Path
import os
import sys
from zipfile import ZIP_DEFLATED, ZipFile

from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]/'scripts'))
from mc_pixels import draw

inks = {}
for letters, ramp in [
    ('0123456','151523 27273a 43465a 687789 9fb2bd d7e5e0 fffff2'),
    ('abcdef','321b13 593116 855027 ae7438 e9a853 ffdb87'),
    ('ABCDEF','4c241a 8f411c c06a1c ed9b21 ffd34a fff59f'),
    ('rstuvw','440f1f 83132b bb2336 ed4140 ff8861 ffc29e'),
    ('ghijkl','163526 2a602f 508937 80bb30 b6e854 ecffa0'),
    ('GHIJKL','0c2d39 095255 068879 1dc5ae 6df5ce dcfff0'),
    ('mnopq','10214b 254482 3376bd 5fc4f3 9df0ff'),
    ('MNOPQR','2b123e 54206d 8032ac be61df ebacff fff0ff'),
    ('UVWXYZ','562534 993c38 c46139 e58847 ffbb68 fff2c1')]:
    inks.update(zip(letters,['#'+c for c in ramp.split()],strict=True))

items = []
def pair(name,a,b):
    icons=[]
    for art in (a,b):
        rows=art.split()
        width=max(map(len,rows))
        assert width<=16 and len(rows)<=16,(name,max(rows,key=len),len(rows))
        im=draw([line.ljust(width,'.') for line in rows],inks)
        cell=Image.new('RGBA',(16,16))
        cell.paste(im,((17-width)//2,(17-len(rows))//2))
        icons.append(cell)
    items.append((name,icons))

pair('铁镐','''
.......000.aa
.....005640da
....0545553a
...0000035530
.......ad0550
......ada.040
.....ada..030
....ada....0
...aca
..aca
.aca
aca
.a
''','''
......1111..a
....1156551aea
...154444441a
..13311115441
..11....ad1541
.......ada.141
......aea..131
.....ada...131
....aca.....11
...ada
..aca
.ada
aca
.a
''')

pair('数码相机','''
.....00000
.000.04540.000
044400000004540
035555444443330
022220000022t20
012204444301110
012041nnm130110
012031qpon20110
012031pom120110
012203111201110
033220333022220
.0000000000000
''','''
........0000
..000..055530
.0tso000000000
04445555556Z440
032223333344320
032110000011120
021104554301130
02I031GHH130120
021041LKIG20120
021031JHG120120
021102111201120
.0221033301120
..00000000000
''')

pair('秘境钥匙','''
..........MM
.........MPQM
.......MMOQQPMM
......MPEFFEDOM
......MDEMMMDPM
......MEQM.MEDM
.......MEDDEDM
......AEAMPPM
.....AEDA.MM
....AEDA
...AEDA
..AEDAEA
.AEDAADA
AEDAEA.A
.AA.DA
....A
''','''
.........AAA
........AEFDA
.......AEDCDEA
......AEDGKGDEA
......AEGKLJGDA
......ACDGJGCCA
.......ACDGCCA
......AGAACAA
.....AKIA.A
....AEGA
...AEDA
..AEDAEA
.AEDAACA
AEDADA
.AAA.A
''')

pair('豚骨拉面','''
............a.a
...........adac
..........adaaa
.........adaca
....aaaaadaca
..aaZjkkadaaa
.a6ZZwiXaccdaa
a6ZDYZcDffDcDa
a5ZZdDffDcdDDa
0aaadDDeDdaaa0
.0trraaaaarr0
.0suttttttss0
..0rssstssr0
...00000000
.....0220
''','''
..........a..a
.........ad.ad
.........acad
...gg...adac
..gijg..adcaaa
.aaijaafdaZWYa
a6ZZZadcYZZVWa
a6ZEDZfDZVWWXa
a55ZZcfYfDZdaa
0aaaabddddaa00
.0655000005540
..0mno555onm0
...0mnnonnm0
....0000000
.....0540
''')

pair('三文鱼寿司盘','''
.........UUUU
...UUUU.UvwwvU
..UwvvwUuuwuuvU
.UvuuvvuVsuvusU
.UsuvuusU66554U
04Z66555b5544230
05255443ghg32450
06533334ijg35550
.03566666665530
..001333333310
.....0000000
''','''
..........gg
....UUUU.gijg
...UwvvwUhjhg
.UUvuuvuVUhh00
UwvvwusU5UUU450
UvuwvuU5UvwuvU0
Usuvss5UuvuvsU0
0566653U66554U0
034554445444530
.0455555665540
..01122222210
....0000000
''')

pair('草莓蛋糕切片','''
........ggg
.......guuig
......rtvutrg
.....5rututr5
....566rtr6655
...56Z666655554
..56Z665555554U
.56665555444YXU
56655444YXXWWVU
4554YYWWVtssrtU
4YYXWWVtst6555U
UWXVtsr6555ZYWU
.UVr6555ZYXWVU
..U5ZYXWWVUU
...UVVUUU
''','''
.....gigg
....gruvrg
....ruvutr
...55rtut5
..5666rr6655
.566ZZ66666655
U65566555555ZZ5
U54X55YY45ZX55U
UYYW45XXWWX44VU
UXWVsXWVVssttsU
Ussttsst55655YU
U65Z555ZYXXWWVU
.UZYXXWWVVUUU
..UVVUUUUU
''')

pair('剧毒药剂','''
.....aaa
....adeda
....0aba0
...0655540
....04.20
....05.30
...054.230
...05klji0
..05kjijjh0
.05jijhhijh0
.04ihh6hhih0
03jhh666hhih0
04hghghgghhg0
.03344444320
..000000000
''','''
.....aaaa
.....aecb
....155531
....124431
.....1512
....AEEEDA
...1AAbbAA1
..15ikllijh1
.15ijigggihg1
.14jig565gih1
.13ij5g5g5hh1
.13ijg555ghg1
.12ihg454ghg1
..12ggghgg21
...12333321
....111111
''')

pair('青花瓷酒瓶','''
.....rrrr
....rtuusr
.....rstr
.....m65m
.....m55m
....m6oonm
...m655554m
..m6Z665554m
.m6555n55543m
.m65nnpo5543m
.m5on5n5onn3m
.m554on54443m
..m35554443m
...mnooonnm
....mmmmmm
''','''
......aaa
.....aeda
.....m55m
.....m65m
...rrstssrr
..rutrrrstr
...rnm65mrrs
..m65oooo4mr
.m655555544m
m66n5nooo554m
m65onn555n43m
m65no555oon3m
m554nnno4433m
.m454444333m
..mnnnoonnm
...mmmmmmm
''')

pair('鲜椰汁','''
...........sss
..gg......swws
.gijgg....su
.ghijig..sw
...ghjig.su
....aaaassaa
..aaZZ555ZZaa
.aZ65bbbbb55Za
aedZZ555555Ydba
adccaZZZZaaccca
adccbaaaabccbba
abccbbccbbbcbaa
.accbcbbbcbbba
..abbcbbcbbba
...aaabbbbaa
......aaaa
''','''
...rrr
...rwur..ggg
.....ru.giiji
.....rw.gkljg
......rugkjhg
....aaawaggi
..aaZ65555Zaa
.a65bccbbcb55a
aiZZ6555555Zgha
akhijZZZZZhhiga
ajijjighhhihhga
ahijiiihhighgga
.ahhhiihhgggga
..agghhhgggga
....aggggga
.....aaaaa
''')

pair('焰咒魔典','''
.......AA
.....AAEEAA
...AAECssuBAA
.AAEAssrufssBAA
AEAssrtuFFtssCEA
ACsrruFFEFrssrBA
AuVsrtFEFtrssrAA
AsutssrtrrssAA4A
ABsutssssrAA654A
A4ABCsrrAA6554AA
A65AAEAA6554AA
A4545AA654AA
.AA45444AA
...AA4AA
.....AA
''','''
........r
.......rur
.....r.rvr..r
.....urtuvrru
....rtuEFEutr
..AAruEFFDtrAAA
.A65ArtEEtrA65A
A6555ArutrA5565A
A4Us55ArrA55sU4A
A5Z5s55AA55s554A
A455554AA455554A
ACAA554AA455AACA
AAACAAAEEAAACAAA
...AAACDDCAAA
......AttA
.......rr
''')

pair('纹章战斧','''
..11...1...11
.1541.141.1341
1544311E1132341
153332DED232241
153222DrD222231
1422111C1122131
.131..ada..121
..1...aca...1
......ada
......aba
......aca
......ada
......aba
......aca
......AEA
.......A
''','''
..........a
.....1111ada
...11554321A1
..15443332DE21
.15433222ADA31
.1533221aca.11
.143221ada
.1321.aca
..11.ada
....aea
...aca
..ada
.aca
aca
.a
''')

pair('脉冲弓','''
...........0000
.......00003pq0
.....003pqqonp
....03qo000.p
...03200...p
..0320....p
..0p0....p
.04n0...p
.0p0...p
.0q0..p
.0p0.p
03n0p
0pop
0qp
00
''','''
.........000
.......003K0
.....004KJ0J
....03JH00.J
...04K00...J
...0H0.....J
...030.....J
0034KLLLLLLK
0034KLLLLLLK
...030.....J
...0H0.....J
...04K00...J
....03JH00.J
.....004KJ0J
.......003K0
.........000
''')

out=root/'icons'
out.mkdir(exist_ok=True)
fontfile=Path(os.environ.get('WINDIR',''))/'Fonts/msyh.ttc'
def font(size):
    return ImageFont.truetype(str(fontfile),size) if fontfile.exists() else ImageFont.load_default(size=size)

for blind in (True,False):
    page=Image.new('RGB',(1120,1072),'#141923')
    pen=ImageDraw.Draw(page)
    for n,(title,icons) in enumerate(items):
        col,row=n%3,n//3
        x,y=14+col*368,14+row*264
        accent=['#90e8ce','#ffcf8c','#c7b6ff','#92caff'][row]
        pen.rounded_rectangle((x,y,x+355,y+251),10,'#29313f')
        pen.line((x+178,y+51,x+178,y+230),fill='#424957')
        pen.text((x+178,y+23),f'{n+1:02}' if blind else title,font=font(19),fill='#f1f2ed',anchor='mm')
        for i,icon in enumerate(icons):
            code=f'{n+1:02}{"AB"[i]}'
            cx=x+89+i*178
            big=icon.resize((144,144),Image.Resampling.NEAREST)
            page.paste(big,(cx-72,y+48),big)
            page.paste(icon,(cx+22,y+209),icon)
            pen.text((cx-13,y+217),code,font=font(17),fill=accent,anchor='mm')
            if blind:
                icon.save(out/(code+'.png'))
    page.save(root/('blind.png' if blind else 'review.png'))
with ZipFile(root/'icons.zip','w',ZIP_DEFLATED) as bundle:
    for file in sorted(out.glob('*.png')):
        bundle.write(file,file.name)
