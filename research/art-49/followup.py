"""从本轮已评分的试修图出发，不改动此前画稿。"""
from build import root, draw, colors
from recheck import changes, compare

wood={'a':'#281e0b','b':'#493615','c':'#684e1e','d':'#896727'}
rows=[]


def revise(index,caption,art,palette=colors,offset=(0,0)):
    code,title,_,_,before=changes[index]
    after=before.copy()
    lines=art.split()
    w=max(map(len,lines))
    tile=draw([s.ljust(w,'.') for s in lines],palette)
    x,y=offset
    assert x+w<=16 and y+len(lines)<=16
    after.paste(tile,offset)
    if index>=4:
        assert after.getchannel('A').tobytes()==before.getchannel('A').tobytes(),code
    rows.append((f'{index} · {code}',title,caption,before,after))


revise(0,'横展折扇 · 留出扇骨间隙','''
................
.....aaaaaa
..aaaEEFFEEaaa
.aFEvvtwwtvvEFa
aFwswwtvvtwwswFa
awuvvsvwwvsvvuwa
.aEuuusvvsuuuEa
..aEEuDFFDuEEa
...afAaaaaAfa
....ae.dD.ea
.....aedDea
......aDDa
......aEEa
.......aa
................
................
''')
revise(1,'偏转折扇 · 打开内弧','''
.......aaaaa....
.....aaEFFFaa
...aaEvwtvwwa
..aEFvsvtvsva
.aEvuwsvvtvua
.aVwwvusvtuDa
aEuvvtvuuDaea
aFwsvvuuDa.da
aEvvuuvDa.e.a
auutvuDa.e..a
auvuuDa.e..da
auuDDa.e..d.a
.aDeeeeccddeEa
..aaaaaaaaaaca
............aa
................
''')
revise(4,'仅调整木柄 · 分开两侧明暗','''
......bda
.....bca
....bda
...bca
..bda
.bcaa
bdaa
.aa
''',wood,(0,8))
revise(5,'鳞面脊线与生长纹','''
.....sssss
...sstuuutss
..stvwwvuvuts
.stvvuvwuuvuts
.svuvvvwvvtuts
.sutuvvwvvutus
.stuvuwvuvvuts
..stuvvwvvuts
..ssuvvwvutss
...suuuwvtus
....swuvuus
.....swvvs
......sus
.......s
''',offset=(1,1))
revise(7,'沿长边校正反射带','''
..........GGG
.......GGGKKJG
....GGGKKLLKJJG
.GGGKKLLLKKJJJG
GKKLLLKKKJJJIIGG
GKLLKKKJJJIIGGIG
GJKKKJJJIGGJIIHG
GJJKKIGGJIIHHHHG
GIJJGJIIHHHHHGG
.GIIGIHHHHGGG
..GIGHHGGG
...GGGG
''',offset=(0,2))
revise(8,'透亮切面 · 保留不透明实色','''
....ssssss
...sxXxxwws
..sxwvuutwts
.sxvtsttuvuts
sxwwwxxxxvwvts
swttuvvuttsuws
.svstwwutuvws
..stuvwuvwws
...stuvvwws
....stvwus
.....svus
......ss
''',offset=(1,2))

if __name__=='__main__':
    compare(rows,('上版','新版')).save(root/'followup.png')
