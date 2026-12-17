from pathlib import Path
from PIL import Image,ImageDraw
root=Path(__file__).parent
sheet=Image.new('RGB',(72,72),'#898989')
seen=set()
def paint(i,pal,*layers):
    colors=['#'+s for s in pal.split()]
    im=Image.new('RGBA',(16,16))
    pen=ImageDraw.Draw(im)
    for y0,rows in layers:
        for y,row in enumerate(rows.split(),y0):
            assert len(row)<=16 and y<16,row
            for x,c in enumerate(row):
                if c!='.':pen.point((x,y),colors[int(c,16)])
    f=root/f'{i:02}.png'
    im.save(f)
    with Image.open(f) as pic:
        assert pic.size==(16,16) and pic.mode=='RGBA' and set(pic.getchannel('A').getdata())=={0,255}
        seen.add(pic.tobytes())
        sheet.paste(pic,(1+(i-1)%4*18,1+(i-1)//4*18),pic)
paint(1,'451c0f 722e16 973f1d bb5628 de7037 f59354 393339 786c63 a7a19b e0dfdb',(2,'''
..........0000
.........045430
..000...0443320
.044400044333210
0454344433322210
044333333222110
03222212211000
.0110033210.10
..00.03210..10
.....0110..676
.....6986..686
.....6..6...6
.....6786
'''))
metal='171c1f 30383a 4c5659 6e797c 929ea1 b6c1c4 d9e1e0'
rim=(3,'''
........00000
......00322220
....00321111120
..0032111111110
.03111111111220
.01111111122330
''')
front=(7,'''
.3..........340
.430.....003420
.35330000344320
.23543345433210
.12454304432110
..023430332100
...012202100
....00100
''')
paint(2,metal,rim,front)
chest=(1,'''
.......7777
.....77abba77
...77abaaa9987
..7aba99998887
..799977778897
..7777c9777777
..7a99d7899987
..7a9977899887
...7887788877
....7777777
''')
box=' 3f220c 754118 a16121 d68a28 fcb548 d8dddd 83878a'
paint(4,metal+box,rim,chest,front)
paint(5,metal,rim,(1,'''
.......00000
.....003444300
...003321112330
..0331111111230
..0233211123320
..0134433333210
...01234432110
....001332100
......02210
'''),front)
paint(6,metal,rim,(1,'''
.......1111
.....11433411
...11434332321
..134433232321
..132211213231
..120001223121
..134443124331
..120001213221
...1111122111
....111111
'''),front)
boat=(3,'''
.....00000
....042111000
....0310003320
..0002433322100
.04321111004230
.03211000002320
.04333211102210
.04344432100310
..0345443300430
..02344332000320
...002332100.030
.....0000.....00
''')
paddle=(4,'''
......00
......040
.......040
........040
.........040
..........040
...........040
............0430
............0430
.............030
..............0
''')
paint(3,'523919 714e25 947038 b18c4d d2ad68 e8c488 000000'+box,boat,chest,(8,'''
.04333211102210
.04344432100310
..0345443300430
'''),paddle)
paint(7,'6e521d 92752e b7a23e d8c157 e6d978 fbf1ab',(4,'''
........00000
......004445300
....004443214430
..00444321543210
.044432154321430
0433215432143210
032154321432110
0014321432110
..0014321100
....001100
......00
'''),paddle)
paint(8,'312010 422c1b 5b4024 765532 976f44 b38b55',boat,paddle)
iron='353536 555556 747476 99999b bbbbbb d8d8d9 f6f6f6'
bucket=(2,'''
.....000000
...0011111100
..011111111110
..011111111110
..001111111100
..023000000320
..024553321320
..124653321320
...1465332130
...1365332130
...1344332120
....12433210
.....011110
......0000
''')
paint(9,iron+' 9e2804 d54003 f37608 ff9f0c ffd42e fff166',bucket,(3,'''
....77888777
...89bbaa9987
...9acbaab987
....899aa888
.......98
.......8
'''))
paint(10,iron+' 999ab0 bcc1d4 dfe3ef f3f5fc ffffff',bucket,(3,'''
....78888887
...8aabbbaaa8
...9baaaaaa98
....89999998
'''))
paint(11,iron+' 788fa9 9cbdd4 beddf0 def1fa ffffff',bucket,(1,'''
.......aa
.....aabba8
....aabbaba8
...abbaaaba98
...9aabaa9998
....899a9988
......89
'''))
water=(3,'''
....77888877
...89a9999988
...9aa9999988
....88999988
........98
........9
........8
''')
aqua=iron+' 173690 254cbd 345ed7 4a77ef'
paint(12,aqua+' 4f3928 886545 b4956f ddc8a3 151419',bucket,water,(0,'''
.......bbb
....bbbcccb..bb
...bcdddcccbbcb
...bdfedddcccbb
....beeeedbbbcb
.....bbbb....bb
'''))
paint(13,aqua+' 291b14 493525 6a4d35 8a6948 111110',bucket,water,(1,'''
.....bbb....b
....bddcb..bc
...befddcbbcb
...bcccddccb
....bbbbbbb
'''))
paint(14,aqua+' 872b54 ce5482 f593ac fcc5ca 301823',bucket,water,(0,'''
...b..b...b..b
...cb.ccccc.bc
....cdeeeeedc
...bcdfdedfdcb
...cbddeeeddbc
.....cccccc
'''))
frame='60421e 885d2f ac7d43 c99e5e e2bc79 f9d79d 603316 985127 c47438 e19349 f2b967'
paint(15,frame+' 50677c 819baa b0c3b9 475932 788d48',(2,'''
.55555555555554
.43333333333332
.42bbccccdddd12
.42bccddddddd12
.42ccddd55ddd12
.42cdddd55ddc12
.42eeccccccce12
.42efeeecccee12
.42ffffeeeeff12
.41111111111112
.32222222222221
.11111111111110
'''))
paint(16,frame+' 443e36 888079 c8bdb1 fff2e3 ffffff',(1,'''
.......bb
.......cc
..555555555555
..436666666632
..42778dd87712
..4278dfed8712
..4289ebb98912
..4289a9998912
..428899998812
..427888888712
..421111111112
..333333333331
..111111111110
'''))
assert len(seen)==16
sheet.resize((720,720),Image.Resampling.NEAREST).save(root/'check.png')
print(len(seen),'verified')
