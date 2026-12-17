"""第四轮全新题材。每个字符对应最终资源的一格。"""
from pathlib import Path
import sys
import os
from zipfile import ZipFile, ZIP_DEFLATED
from PIL import Image, ImageDraw, ImageFont

root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]/'scripts'))
from mc_pixels import draw

colors={}
for keys,values in [
    ('0123456','14121c 292536 434559 69788c 9fb4c2 d5e3e6 fffef8'),
    ('abcdef','331a12 633119 995521 bd7a32 e8a95d ffd69b'),
    ('ABCDEF','60230c 9b450f d3790d f8b824 ffea55 fff9a4'),
    ('ghijkl','173014 345915 58811e 7db42c a2df45 d5fa73'),
    ('GHIJKL','0b2d34 09515b 13817e 1bb6a4 5beec5 cfffe5'),
    ('mnopqr','101c44 234482 2679be 52b4e1 93e8ff e3fffd'),
    ('MNOPQR','280e40 482071 7234a6 a562df d89aff ffddff'),
    ('stuvwx','440d1b 791328 b31c33 e63737 ff7562 ffbe98'),
    ('STUVWX','581d42 912957 cf4775 eb7f94 ffb4b5 ffe1d7'),
    ('yzYZ','874825 c27744 efac66 ffeabd')]:
    colors.update(zip(keys,['#'+v for v in values.split()],strict=True))

cards=[]
def pair(title,caption,art):
    images=[]
    for variant in art.split('|'):
        rows=variant.split()
        w=max(map(len,rows))
        assert w<=16 and len(rows)<=16,(title,max(rows,key=len),len(rows))
        tile=draw([line.ljust(w,'.') for line in rows],colors)
        im=Image.new('RGBA',(16,16))
        im.paste(tile,((16-w)//2,(16-len(rows))//2))
        images.append(im)
    assert len(images)==2
    cards.append((title,caption,images))

pair('剪羊毛铁剪','银灰剪刃 · 双环红柄','''
......11
.....151
.....151...11
....1541.1151
....143115431
....13254311
.sss124311
svvst31sss
su.su1svvus
su.tssu..ts
.sts.st..ts
......stts
.......ss
|
.......11
......161
.....1551
.....1431..11
.....14311551
....11454331
..ss1352111
.swts131ss
sv.stt.svvs
su..tsst..us
.ttts.st..ts
..ss...stts
........ss
''')

pair('掌上游戏机','亮屏 · 十字键 · 机身按键','''
.1111111111
165555555541
151111111141
151GHIJJKG41
151GJKLJIG41
151GIJGHHG41
151GGGGGG141
154444444431
151554455u31
11115444n431
141454544431
14441141131
.133333331
..1111111
|
..000000000000
.0p311111111vw0
0po1GKLKKJG1wv10
0p01GJKKIJG1vvu0
0001GIHJJHG1v6v0
0p01GHHIIHG16tu0
0po1GGGGGGG1vvu0
0o31111111113ut0
.0n222222222tu0
..000000000000
''')

pair('回溯沙漏','金框 · 流动的紫色星砂','''
.AAAAAAAAAA
AFEEEEDDDEDA
.ABBACCBBAA
..A655554A
..A5QPPN4A
..A4POON3A
...A4ON3A
....APNA
....A4PA
...A5P43A
..A54O333A
..A4PQPN3A
..AQPPOONA
.ACCCCCCCCA
AFEEDDDDDDCA
.AAAAAAAAAA
|
.....MM
..AAAPQMAAA
.AEEDDPOEDCA
..ACAAAABCA
..A5R5554A
..A4QPPO3A
...A4OP3A
....AOPA
....A4PA
...A5P43A
..A54P333A
..A4PQPO3A
..ACAAAABCA
.AEEDPQPDCCA
..AAAMOMAAA
.....MM
''')

pair('红烧牛肉饭','深碗 · 白米 · 酱色肉块','''
.....aaa
..aaaccba.gg
.aYzbYzbbaijg
.azbbacaYzbhg
155a565acb55Z1
1566555555Z651
11155556555111
.1m11111111m1
.1554noon4451
..1355445531
...12333321
....111111
|
....gg..aa
...gjigaYza
..acYbagcbaa
.aZcbaFYzbbca
0656ZZacbZ5550
05556655665540
01145555554110
.0ts111111st0
..0uuttttst0
...0stttts0
....000000
.....0110
''')

pair('烤鸡拼盘','整只烤鸡 · 绿叶 · 一只浅盘','''
.....aaaaa
...aaYZZYza..11
..aYZZYYzcca151
..aYYzcczcca51
.gacccaYzcbba.g
1ijaabaYcbbagjh1
154ijhabbaahi451
1655444444455561
.13556666665531
...1111111111
|
..11...aaaa
.165a.aZYZza
..15aaYYzccza
...aYYzccYcca
.ggaYYcbaYzba.g
1jkgaababbbaghg1
15hijgaaaagijh51
1665554445555661
.14455666554431
..112333333211
.....111111
''')

pair('蜂窝芝士','楔形切块 · 孔洞 · 金黄外皮','''
..........AAA
........AAEEFA
......AAEFEDDEA
....AAFEDCDEEEA
..AAEEFEDDCCEDA
AAEFEEEEDDDDCCA
AEEDDDCCCCDDDBA
ADCCDCDBBDDCCBA
ACDDDBBCDDCAABA
ADDBCDDDCDCBBAA
ACDDDDCBCCAAA
ACCCCBBAAA
.AAAAAA
|
.......AAA
......AFEEAA
.....AFEDDEFAA
....AEDCDEEDDEA
...AEEFEEDDDCCA
..AEFEEDDCBBCCA
.AFEDDDCCBBCCBA
AEEDCCCDDDCCBBA
ADCCDDDDCBBCBBA
ACDDBBDCCBBBAA
ADDCBCDCBBAA
.ACCCCBBAA
..AABBAA
....AA
''')

pair('冰霜药水','软木塞 · 玻璃瓶 · 冰蓝药液','''
....aaaa
....aedb
...155541
...133331
....15.1
...154.31
..16444431
.165pqqpo31
15qqqqrppom1
15pqrppooom1
14ppppoommn1
.13ooonnn31
..13344431
...111111
|
....aaaa
....adeb
...1655541
...1344431
....15.31
...1544431
..154poop31
.15qpoqoop31
.15opqrqpon1
.14pqr6rqon1
.13ooqrpqon1
.13nnpqponn1
..124333321
...1111111
''')

pair('琥珀麦酒','棕色长颈瓶 · 金黄酒液 · 麦穗标','''
...AAAA
..AEEDDA
...ABCA
...ADBA
...ADBA
...ACBA
..ADCBBA
.AEDCCCBA
AFDCCDCBBA
AECZYcZZBA
ADZcYcYcZA
ACZZZcZZBA
ADCBBCBBBA
ABBCCCCBBA
.AAAAAAAA
|
....aaaa
....aeda
...AEEDDA
....AeBA
....AdBA
...AefCBA
..AEDDDCCA
.AECBBBBBBA
.ADZZZcZZBA
.AEZYcZcZYA
.ADCZZcZZBA
.AECBBBBBBA
.ADDDCCCBAA
..ABBBBBBA
...AAAAAA
''')

pair('草莓珍珠奶茶','粉色奶茶 · 杯底珍珠 · 粗吸管','''
.......ss
.......sw
.......sv
.......sw
.1111111111
165655555541
155544444431
.1XWWWVVUU1
.1WWVVVVUU1
.15WVUVVUU1
..1WVVVSU1
..15SVSVU1
..1SVSVSS1
..15444541
...111111
|
..ss
..sw...111
..sv.1155511
..sw156655541
..15555544431
.1656666555541
..1WWWXWWVUU1
..15WVVVVVUU1
..1WVVVVUVUU1
...1WVSVVUU1
...15VVUSVU1
...1SSVSVSS1
...14SSUS341
....1111111
''')

pair('雷霆法球','紫晶或蓝晶 · 闪电纹 · 金托','''
.....MMMM
...MMQPPPMM
..MQRPPFFONM
..MRQOFEONNM
.MPQPOFFONNNM
.MPOOFFEEONNM
.MPOOOOFOONNM
.MNOONFOONNNM
.AMNNFNNNNNMA
.AEMNNNNNNMDA
..ADEMOOMEDA
...ABDEEDBA
.....ADCA
....AEDCCA
....AAAAAA
|
.....AAAA
...AAMppMAA
..AEmqrrpomA
..Amrrp6pooA
.AMrqp66ponmA
AEmppo6ponnmDA
ADmpo6666onmCA
.Amooon6nnnmA
..Amon6nnnmA
..ADEmnnmEDA
...ABDFFDBA
.....ACCA
....AECCDA
....AAAAAA
''')

pair('骑士纹章盾','金属包边 · 双色盾面 · 纹章','''
......11
...11155111
.115554444311
154nnnmmmmm431
14nppnEDnnmm31
14nppnEDnnmm31
14nEFFFFDDmm31
13nnooEDmmmn31
.14nnoEDmmm31
.13nnoEDmmm31
..13nnEDmm31
...13nmmn31
....134431
.....1221
......11
|
..AAAAAAAAAA
.AFEEEEDDDCCA
.AEstttssrrCA
.ADtuvDDtsrCA
.ADtuDEEDsrCA
.ADuDEFFEdrCA
.ACtuDEEDsrBA
.ACtsuDDtsrBA
..ACtsuusrBA
..ACtstssrBA
...ACtsrrBA
....ACsrBA
.....ACBA
......AA
''')

pair('相位环刃','悬浮弧片 · 发光内环 · 中空','''
.......000000
....00045KJ0
...04KKJHG0.0
..03JH0000.040
.03I00....0540
.0K0......0I30
04J0......0KH0
03I0.....0KJ0
0HG0....0IJ30
0000..00IJ30
..0000HJ340
..034KK430
..0KIH000
..0000
|
.......0000
....0004pq0
...03pqqon0
..03qo0000.00
.04p0....0040
.0q0.....0po0
.0p0.....0qo0
.0o0.....0q0
.030....0po0
.00.0000qo0
...0opqqo0
...0qp300
...0000
''')

pair('甜玉米','金黄籽粒 · 剥开的苞叶','''
.........AAA
.......AAFEDA
......AFECDDEA
.....AECDDECCA
....AFEDCDEDBA
....ACDEDBCDA
..gAEECDEDBA.g
..gjDECDBCAgig
..gkiDCDCgijg
..gkjigghijg
..ghjjijkjg
.gihjkkjhg
.ghijhhgg
..ghgg
.ggg
|
.....AAA
....AFEEA
...AECEFDA
...AFDCDCCA
..AECEEFEDA
..AFECDCDCA
g.AEDFDECCA
gkACDECEDA.g
gjiEDCDCAgjg
.gkiCDCAgijg
.gkjhCAhijg
..ghjihjjg
...ghjjhg
....ghhg
....gkg
.....g
''')

pair('紫皮萝卜','翠绿叶丛 · 紫白渐层 · 细根','''
........gg
..gg...gjg
.gkkg.gijg.gg
.ghjiggighikg
..gghjiijjhg
.....ghhggg
....MMiM
..MMQPPOM
.MQRQPOONM
.MPPPONNNM
.MRRQQPONM
.M65RR554M
..M65554M
...M54MM
...M4M
..MM
|
.........ggg
....gg..gklg
....gjggjkhg.gg
....gkijighgjkg
.....ghjighijg
....MMghihggg
...MQQPOOMg
..MQRQPOONM
..MQPPPOONM
.MXRQPQPNM
.M65XRQQNM
.M654454M
..M554MM
..M54M
.M4MM
.MM
''')

pair('紫葡萄','藤梗 · 掌状叶 · 成串果粒','''
.......aa
......aca.ggg
..gg.gabggikg
.gikjghgijkhg
.ghjigggjhhg
..gghMMMgMM
..MMMQPMMQPM
.MQPMPOPMONM
.MPOMNNMQPMM
..MMMQPMPOM
..MQMPONMM
..MPOMMQPM
...MMNMPOM
....MQPMM
....MPOM
.....MM
|
.....aaa
..ggg..ba
..gkjigabggg
.gjkljighjkg
gijjihgggijhg
.ghhgMMMQMgg
..MMQRPMQPM
.MQPMOOMPOPM
.MPONMMMNOM
..MMQRPMMM
..MPPOOMPM
..MONMMNOM
...MMQPMM
....MPOM
.....MM
''')

groups=['工具','食物','药水与饮品','武器','农作物']
shades=['#87e2c2','#ffc181','#c6adff','#83cdff','#c1df79']
def font(size,bold=False):
    path=Path(os.environ.get('WINDIR',''))/'Fonts'/('msyhbd.ttc' if bold else 'msyh.ttc')
    return ImageFont.truetype(str(path),size)

def render():
    out=root/'icons'
    out.mkdir(exist_ok=True)
    board=Image.new('RGB',(1200,1600),'#111720')
    pen=ImageDraw.Draw(board)
    for n,(name,note,images) in enumerate(cards):
        group,col=divmod(n,3)
        x=18+390*col
        y=12+316*group
        accent=shades[group]
        if not col:
            pen.text((x+2,y+16),groups[group],fill=accent,font=font(20,True),anchor='lm')
            pen.line((x+128,y+17,1179,y+17),'#384353')
        y+=40
        pen.rounded_rectangle((x,y,x+382,y+263),10,fill='#293240')
        pen.text((x+191,y+24),name,fill='#faf9f1',font=font(20,True),anchor='mm')
        pen.text((x+191,y+50),note,fill='#c1cad6',font=font(15),anchor='mm')
        pen.line((x+191,y+76,x+191,y+241),'#414e5f')
        for k,im in enumerate(images):
            label=f'{n+1:02}'+('AB'[k])
            im.save(out/(label+'.png'))
            cx=x+96+k*191
            big=im.resize((144,144),Image.Resampling.NEAREST)
            board.paste(big,(cx-72,y+68),big)
            pen.text((cx-15,y+234),label,fill=accent,font=font(17,True),anchor='mm')
            board.paste(im,(cx+21,y+226),im)
    board.save(root/'review.png')
    board.crop((0,1270,1200,1600)).save(root/'crops.png')
    with ZipFile(root/'icons.zip','w',ZIP_DEFLATED) as archive:
        for n in range(len(cards)):
            for letter in 'AB':
                name=f'{n+1:02}{letter}.png'
                archive.write(out/name,name)

if __name__=='__main__':
    render()
