"""第五轮物品画稿。每行的第二列仅替换该题的对照区域。"""
from base64 import b64encode
import json
from pathlib import Path
import sys
import os
from zipfile import ZIP_DEFLATED, ZipFile

from PIL import Image, ImageDraw, ImageFont

root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]/'scripts'))
from mc_pixels import draw, study

colors={}
for keys,ramp in [
    ('0123456','161421 272334 424353 68748a 9eb5c3 d8e7e9 fffef6'),
    ('abcdef','341917 603422 89502a b8783c e7a253 fbd78c'),
    ('ABCDEF','532112 923c16 cc6818 f69c20 ffcf37 fff493'),
    ('ghijkl','153021 30521e 588221 87af29 b3db3b e0f784'),
    ('GHIJKL','10293b 154552 14746f 22a684 50e7af bffff1'),
    ('mnopqr','0c1c39 213965 295eab 429ddb 79deff deffff'),
    ('MNOPQR','230f39 48226a 7537aa ac5def d597ff ffddff'),
    ('stuvwx','440d1c 7e1426 b81d2f ee3736 ff7660 ffb891'),
    ('STUVWX','491332 86224a c2386c f06e99 ffa9c2 ffdfe1'),
    ('yzYZ','924024 cc6e39 ffaa65 ffe6b9')]:
    colors.update(zip(keys,('#'+c for c in ramp.split()),strict=True))

cards=[]
def pair(title,feature,left,right,art):
    lines=[row.split() for row in art.strip().splitlines()]
    assert all(1<=len(line)<=2 for line in lines)
    w=max(len(s) for line in lines for s in line)
    assert w<=16 and len(lines)<=16,(title,w,len(lines))
    icons=[]
    for side in (0,-1):
        tile=draw([row[side].ljust(w,'.') for row in lines],colors)
        icon=Image.new('RGBA',(16,16))
        icon.paste(tile,((16-w)//2,(16-len(lines))//2))
        icons.append(icon)
    cards.append((title,feature,left,right,icons))


pair('黄铜放大镜','镜片反光','斜面亮带','弧面亮斑','''
.......AAAAA
......AEFFFDA
.....AEmqqppCA  .....AEmrrqpCA
....AEmqrqpomA  ....AEmqrqpomA
....AFqrrqpomA  ....AFrqqppomA
....ADrqqpoonA  ....ADqqppoonA
....ACqqpoonmA  ....ACpppoonmA
.....ACpponmA   .....ACpoonqA
....aDEAAAAA
...adcAa
..adcaa
.adba
aeba
.aa
''')

pair('手持对讲机','液晶屏显示','信号格','无线电波','''
..00
..030
..020...00
..010..0430
.00000000000
0333333344420
0320000000020
030HHHHHHKH00 030HHHKKHHH00
030HHHKHHKH00 030HHKHHKHH00
030HKKKKKKH00 030HKHKKHKH00
0310000000010
032t22222g210
0211111111120
0223333332210
0211111111110
.00000000000
''')

pair('传送卷轴','羊皮纸上的符印','紫色旋涡','四角星','''
.....aaaaaaa
....afZZZZZea
...aeabbbbaea
...afZZZZZfba
...afZPPPZea  ...afZZPZZea
..afZPNNPPea  ..afZZPQZZea
..afZPNRNPda  ..afZPQRPZda
..afZPPPNfca  ..afZZPQZZca
.afZZZONZeda  .afZZZZPZeda
.afZZZZZZea
..aaaaaaaaaa
.afZffeeedda
aeaccccccca
.aaaaaaaaa
''')

pair('南瓜浓汤','汤面配料','奶油旋纹','香草叶','''
....aaaaaa
..aaDEEEEDaa
.aDECZZZZCDEa  .aDECCgjhCDEa
aEDCZDDCZDCDEa aEDCikjhgDCDEa
aDCCZZZZDCCCDa aDCCgjhDDCCCDa
abbbCDDDDCbbba
.adbaaaaaabca
.acddcccccbaa
..abcddccbba
...aabbbbaa
.....aaaa
''')

pair('柠檬烤鱼盘','烤鱼表面','焦黄鱼皮','斜向烤纹','''
...AAA
..AFDEA..ggg
..AEDDAaghjig..a
.aaaacddedcca.ac
acdddeeeeddddadc  acdcdeceedcddadc
ae0eeddcccdcccca  ae0ecddbccbcccca
.acdcccbcbbbagab  .acdccbbcbbaagab
13haaaaaaaagh341
15544hhhh4455551
.13566666665531
...1123333211
.....111111
''')

pair('芝士汉堡','顶层面包','原味烘焙','撒芝麻','''
....aaaaaaa
..aaeeeffeeaa   ..aafeefZeeaa
.aeefffeeeedda  .aeZfffeeZedda
.adeeeeddddcda  .adeeeZdddcZda
acddddcccccccca
gkjghjkijjghjkg
.svvuussuvvvts
aFEEDDDDDEFEEDa
abbbEbbbbDDbbba
.acbaababbaaba
.aeeedddddddca
..acccddcccba
....aaaaaaaa
''')

pair('樱花药水','粉色药液','透亮渐层','漂浮花瓣','''
....aaaa
....aecb
...155541
...134431
....1541
...165431
..16554431
.15XWWVVU31
15XWWVVVUT31 15XWWVVXUT31
15WWVVUUTT31 15WWVXXXTT31
14WVVUUTTT31 14WVVUXTTT31
.13UUTTTS31  .13UUXTTS31
..13444431
...111111
''')

pair('红封米酒','白瓷瓶身','素白釉','红纸酒签','''
....sssss
...svvuuts
...sttttts
....15541
....15431
....15431
...1565431
..156654431
.15665554431  .156stts4431
.15655554431  .156uEEt4431
.15555544331  .155uCet4331
.14554444321  .145stts4321
..134444331
...1111111
''')

pair('热可可','红陶杯里的配料','棉花糖','鲜奶油','''
...111.11       .....11
..16551541      ....1561
.a1665154aa     ...155651a
aac1551bcbaa    .a15655541a
abbbbbbbbcba    ab15665541ba
asssbbbbsssaaa
aswwssssttastsa
aswvvvvuutas.ta
aswvvvuuttas.ta
asutvvuuutassta
astuuuutttaaba
.astttttsa
..aaaaaaa
''')

pair('炎羽法扇','扇面图案','火焰纹','金色羽脉','''
.....ssssss
..sssuuvvuusss
.suvuuvwwvvuvus
svvuvvvwwvvuuvus
svuvwwvEwvwwuvus  svDuvvvwwvvvuDus
.suvDEvFEvEDvus   .svDuvvEDvvuDvs
.suvEFDFEDEEvus   .suvDvvEDvvDvus
..stDEFFFEDvts    ..stuDvEDvDuts
...stDEFEEDts     ...stuDEEDuts
....sACEDCAs
.....sAEAs
......aCa
......aDa
.......ss
.......tt
''')

pair('古堡战锤','金属嵌饰','素铁','黄铜镶边','''
.......11..aa
......1541ada
.....154331a
....15433221    ....154ED221
.....13321331   .....1DE21331
......12113341  ......1211DE41
.....ada.133541 .....ada.1ED541
....ada...1351
...aca.....11
..ada
.ada
aeba
aba
.a
''')

pair('星核光矛','能量核心颜色','青蓝','品红','''
..............0
............04q0 ............04X0
...........04qp0 ...........04XW0
..........04qpo0 ..........04XWV0
.........04qpo0  .........04XWV0
........03qpo0   ........03XWV0
........0qpo0    ........0XWV0
.......03100
......0420
.....0q20        .....0X20
....0320
...0320
..0420
.0p20            .0W20
0310
.0
''')

pair('紫茄子','表皮亮面','长条反光','点状反光','''
...........gg
..........gkg
........ggjhgg
.......gkiihhg
......Mghhgihg
.....MQPOOOghM   .....MRPOOOghM
....MQPPOOONM    ....MQRPOOONM
...MQPPOOONNM    ...MPQPOOONNM
..MQPPOOONNM     ..MPOPOOONNM
.MQPPOOONNNM     .MPOPOOONNNM
MQPPOOONNNM      MPPPOOONNNM
MPOOONNNNM
MOOONNNMM
.MNNNMM
..MMM
''')

pair('红辣椒','弯曲幅度','轻弯','卷尖','''
.........ggg
........gijg
........ghg
......ggijgg
.....sgjihhgs
....swvghguuts
....svwvuutts
....svwvuutts
...svwvuutts
...svvuutts      ..svvvuutts
..svvuutts       .svvuuutts
..svutts         svvuutts
.svuts           suuttss
.suts            .suttss
sts              ..ssuts
s                .....ss
''')

pair('金麦穗','籽粒分区','成片亮色','逐粒分明','''
..........A..A
.........AEAAEA
........AEFDEDA
.......AAEDDECA  .......AACDADCA
......AEDFECCA   ......AEAFECCA
.....AEFEDCDCA   .....AEFADADCA
....AAEDDECCA    ....AACDDEACA
...AEFDECDCA     ...AEFAEADCA
..AACEDECCA      ..AACEDAACA
..AEDCDCA        ..AEACACA
.gACDCAhg
.gjgCAgig
..ihCijg
..ACAgg
.ACA
..A
''')

pair('霜狼牙','牙尖的霜色','象牙白','冰蓝','''
.......11111
.....11454431
....145333331
....133444431
.....15555541
.....16555431
.....16555431   .....16555431
....16555431    ....16rrq431
....1655431     ....1rrqqo1
...1655431      ...1rrqpo1
..1655431       ..1rrqpo1
.155431         .1rqqo1
15431           1qpo1
131             1o1
11
''')

pair('赤龙鳞','鳞面结构','中央棱线','层叠生长纹','''
.......ss
.....sswuss
...ssvwwvuts
..svvvwwvuuts    ..svvvwwvuuts
.swvvvwvvuutts   .swwvvvvvuutts
swvuvvwvvuuutts  swvwvvuuvwwutts
svvuvvwvvuuttts  svuvwwvvwwuttts
suutuvwvvuuttts  suuuvwwwwvuttts
.suutuwvuuttts   .stuvvwwvvuuts
.stttuvuutttts   .sttuvvuvuutts
..sttuvuuttts    ..stttvvvvuts
...sttvuutts     ...sttuvutts
....stuutts
.....sttts
......sss
''')

pair('幽影之眼','瞳孔形状','圆瞳','竖瞳','''
....MMMMM
..MMOPQPONM
.MPQQQQPPOOM
.MQRLKKKJPOM
MPRLK000KJINM   MPRLKK0KKJINM
MQQJ00000JINM   MQQJKL0KKJINM
MPOJ00000JHNM   MPOJKL0KKJHNM
MPOI00000IHNM   MPOIJK0JJIHNM
MOOHI000IHONM   MOOHIJ0JIHONM
.MNOHHHHHONM
.MNOOOOOONNM
..MMNNNNNMM
....MMMMM
''')

pair('粗银矿','矿脉分布','大块结晶','碎晶散布','''
......111111
....114665431
...15566433211   ...15532455211
..1466543245431  ..1436543245431
..1554323454431  ..1553323452431
.14332124433221  .14354122433251
145543334322321  145343334523321
156654322445421  156324542245321
145443224554311  143443223552311
.1332212343211   .1332512343211
..1122233211
....111111
''')

pair('碧潮锭','金属反射带','宽亮面','窄亮带','''
........GGGGG
......GGKLLLKG     ......GGKLKKJG
....GGKLLLKKJJG    ....GGJLLKJJJJG
..GGKLLLKKJJJIG    ..GGJJLLKJJJJIG
GGKLLLKKJJJIIGG    GGJJJLLKJJJIIGG
GKLLKKJJJIIHHIG    GJJJLLKJJIIHHIG
GKKJJJJIIHHIIHG    GJJJLKKIIHHIIHG
GJJJJIIHHHHHHGG
GIIIIHHHHHHGG
.GHHHHHHHGG
..GGHHHGG
....GGG
''')

pair('绯红宝石','切面分布','大切面','多切面','''
....ssssss
...sxwwwvvs
..sxwvvvvuts   ..sxwwvuwuts
.sxwvuuuuuts   .sxwwvuvvuts
sxwxxxxxxxxvvs swvvwxwwxwuvvs
svuwvvvvvvuuts svuvuxvvwvuvts
.svuvvvvvuuts  .svtvuvvuvuts
..suvvvvuuts   ..sutuvvutts
...suvvutts    ...stuvutts
....suutts     ....stuvts
.....stts
......ss
''')

groups=['工具','食物','药水与饮品','武器','农作物','怪物材料','矿物']
accents=['#8de6c8','#ffd298','#99d4ff','#f2b0ba','#c4e98c','#dfb5ff','#84e5de']

def font(size,bold=False):
    return ImageFont.truetype(str(Path(os.environ['WINDIR'])/'Fonts'/('msyhbd.ttc' if bold else 'msyh.ttc')),size)

def render():
    out=root/'icons'
    out.mkdir(exist_ok=True)
    page=Image.new('RGB',(1200,7*310+12),'#101620')
    pen=ImageDraw.Draw(page)
    for n,(name,feature,a,b,icons) in enumerate(cards):
        group,col=divmod(n,3)
        x,y=18+390*col,group*310
        accent=accents[group]
        if not col:
            pen.text((x+2,y+24),f'{group+1:02}   {groups[group]}',fill=accent,font=font(20,True),anchor='lm')
            pen.line((x+165,y+25,1179,y+25),'#344150')
        y+=48
        pen.rounded_rectangle((x,y,x+382,y+254),10,fill='#283240')
        pen.text((x+191,y+23),name,fill='#faf9f3',font=font(21,True),anchor='mm')
        pen.text((x+191,y+49),'对照项  /  '+feature,fill='#c0cddd',font=font(15),anchor='mm')
        pen.line((x+191,y+74,x+191,y+234),'#414e5f')
        for k,im in enumerate(icons):
            label=f'{n+1:02}'+('AB'[k])
            im.save(out/(label+'.png'))
            cx=x+96+k*191
            big=im.resize((144,144),Image.Resampling.NEAREST)
            page.paste(big,(cx-72,y+62),big)
            page.paste(im,(cx+66,y+65),im)
            pen.text((cx,y+227),label+'  '+(a,b)[k],fill=accent,font=font(16,True),anchor='mm')
        stats=[study(im) for im in icons]
        print(n+1,name,'alpha',*[item.get('enclosed_xy',[]) for item in stats],
              'changes',sum(u!=v for u,v in zip(*(list(i.getdata()) for i in icons))))
    page.save(root/'review.png')
    page.crop((0,0,1200,1240)).save(root/'first.png')
    page.crop((0,1240,1200,page.height)).save(root/'second.png')
    rows=[]
    for i,(name,feature,a,b,icons) in enumerate(cards):
        images=[b64encode((out/f'{i+1:02}{side}.png').read_bytes()).decode() for side in 'AB']
        rows.append([groups[i//3],name,feature,[a,b],images])
    template=(root/'sheet.template.html').read_text(encoding='utf8')
    (root/'第五轮评分.html').write_text(template.replace('/*CARDS*/[]',json.dumps(rows,ensure_ascii=False)),encoding='utf8')
    with ZipFile(root/'icons.zip','w',ZIP_DEFLATED) as archive:
        for n in range(len(cards)):
            for letter in 'AB':
                name=f'{n+1:02}{letter}.png'
                archive.write(out/name,name)

if __name__=='__main__':
    render()
