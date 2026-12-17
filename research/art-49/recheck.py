"""保留原图，分别复查局部删改与结构重画。"""
from PIL import Image, ImageDraw
from build import root, cards, draw, colors, font, study

changes=[]


def sample(code,caption,art=None):
    title=cards[int(code[:2])-1][0]
    original=Image.open(root/'icons'/(code+'.png')).convert('RGBA')
    if art is None:
        variant=original.copy()
        variant.paste((0,0,0,0),(7,13,9,15))
    else:
        rows=art.split()
        w=max(map(len,rows))
        assert max(w,len(rows))<=16,(code,w,len(rows))
        tile=draw([row.ljust(w,'.') for row in rows],colors)
        variant=Image.new('RGBA',(16,16))
        variant.paste(tile,((16-w)//2,(16-len(rows))//2))
    if __name__=='__main__':
        print(code,study(variant).get('enclosed_xy'))
    changes.append((code,title,caption,original,variant))


sample('10A','只去掉四格扇尾')
sample('10B','只去掉四格扇尾')
sample('03A','对齐纸边和两端卷口','''
.aaaaaaaaaa
afZZZZZZZfea
aeccccccccba
.afZZZZZZea
.afZPPPPZea
.afPONNPZea
.afPORNPZea
.afZONPPZea
.afZZZZZZea
.aeccccccea
afZZZZffffea
aeccccccccba
.aaaaaaaaaa
''')
sample('04B','露出汤面后沿和碗壁','''
....111111
..1156555511
.15CDDEEEED51
15CEDCgiDDECD1
155CDEjhgDC551
1mn55555555nm1
.15nnmmmmnn51
..1455555541
...13444431
....111111
''')
sample('11A','重画主体的连续大面','''
.........11
........1541.aa
.......154541da
......15432541
.....1543221541
.....14322111451
......1321133341
.......11123231
......aea.1221
.....ada...11
....aca
...ada
..aca
.aeba
abca
.aa
''')
sample('17B','鳞根与外缘分层','''
.....sssss
...sstuuutss
..stuvvvuvuts
.stvwvvuvvvuts
.suwuvvwvvvuts
.stvvvwvwvvuts
.stuvwvuvwvuts
..stvvuuuvvts
..sstuvvvutss
...swsuvusvs
....swstsvs
.....swuvs
......sus
.......s
''')
sample('18B','收束瞳孔，补反光','''
....MMMMM
..MMOPQPONM
.MPQQQQPPOOM
.MQRLKKKJPOM
MPRLKKGKKJINM
MQQJKL0GJJINM
MPOJKG00JIHNM
MPOIJG0GJIHNM
MOOHIJGJIHONM
.MNOHHHHHONM
.MNOOOOOONNM
..MMNNNNNMM
....MMMMM
''')
sample('20A','校正顶面和端面走向','''
..........GGG
.......GGGKKJG
....GGGKLKKKJJG
.GGGKKLLKKJJJJG
GLLLKKKKJJJJJIGG
GKKLKKJJJJJIGGIG
GJKKLJJJJIGGJIHG
GJJJKJJIGGJIIHHG
GHJJGGGGJIIHHGG
.GHIGIJIIHGGG
..GHGHHGGG
...GGGG
''')
sample('21A','突出腰线与折射面','''
....ssssss
...sxwwwvus
..sxvuvvvuts
.sxvuuuvvvuts
sxwxxxxwwwvvts
swutvwwvtuvuus
.svtuvvvtuvts
..stuvvutuvs
...stvuvtus
....suuvts
.....svvs
......ss
''')

def compare(rows,labels):
    page=Image.new('RGB',(1080,15+255*((len(rows)+2)//3)),'#131b26')
    pen=ImageDraw.Draw(page)
    for i,(code,title,caption,before,after) in enumerate(rows):
        x=12+(i%3)*356
        y=12+(i//3)*255
        pen.rounded_rectangle((x,y,x+343,y+242),10,fill='#293240')
        pen.text((x+172,y+24),code+'  '+title,font=font(20,True),fill='#fff9eb',anchor='mm')
        pen.text((x+172,y+50),caption,font=font(15),fill='#c5d1e1',anchor='mm')
        for k,(im,label) in enumerate(zip((before,after),labels)):
            cx=x+86+172*k
            big=im.resize((128,128),Image.Resampling.NEAREST)
            page.paste(big,(cx-64,y+68),big)
            page.paste(im,(cx+16,y+210),im)
            pen.text((cx-12,y+217),label,font=font(15,True),fill=['#c5d1e1','#8eeacd'][k],anchor='mm')
    return page


if __name__=='__main__':
    compare(changes,('原稿','试修')).save(root/'recheck.png')
