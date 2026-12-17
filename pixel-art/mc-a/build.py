from pathlib import Path
from pixelstudio import Sprite
from PIL import Image, ImageOps
import zipfile, tempfile, base64

root = Path(__file__).resolve().parent
out = root/'A'
out.mkdir(exist_ok=True)
items = []

def draw(name, colors, grid):
    palette = ['#'+c for c in colors.split()]
    s = Sprite(16,16,palette=palette)
    for y,row in enumerate(grid.split()):
        assert len(row)<=16 and y<16, (name,row)
        for x,c in enumerate(row):
            if c!='.': s.px(x,y,palette[int(c,16)])
    path = out/(name+'.png')
    s.save_png(str(path))
    items.append(path)

iron='262333 525364 848893 bbc2c8 e6e9e5 ffffff'
draw('iron_hammer',iron+' 351c14 703c21 ad662d e6aa54','''
......000
.....05430
....0543320
...054322100
...0432144300
....0214533210
.....0143212440
......012124530
.....6960124320
....6987601320
...68776..010
..69876....0
.69876
.6876
..66
''')
draw('wooden_boomerang','3d1e12 69331a 914820 c47730 e9a74b ffdd88 a03821 f6dcab','''
.
..........0000
.......00055440
....00054476630
..0054433277310
.0544322231000
.0432211000
..043210
...04220
...043210
....07420
....067310
.....06310
.....04310
......010
.......0
''')
draw('echo_eye','070e1b 111c32 182f42 124951 0a7979 12b5a6 52efcf ceffec 424563','''
.
.....000000
...0023382100
..024421112320
..032110011140
.03213566531220
.04157700553180
.02367600466320
.01356000065310
.02145600554130
..081350053120
..013214431210
...0021133200
.....000000
''')
draw('banana','492719 82501b c07a14 eca620 ffd638 fff06b fffbc1 949431','''
...........00
..........0710
..........070
..........040
..........0540
..........0540
.........065430
.........054430
........0654430
.......06544320
.....0065544320
.0000555444320
.015554444320
..0234443320
...02222200
....00000
''')
berry='532136 913148 d32344 ff4955 ff9690 fffef1 ffebd2 f6bca8 d58260 a95039 38572e 8ebd39'
draw('strawberry_cake',berry,'''
........a.a
.......abab0
......033a320
.....00343220
...005032221000
.005655011105670
0555555666656770
0556655555677760
0765556677766880
0867767768822290
0888678822216780
0122822166888990
.08811888999900
...0889990000
.....0000
''')
draw('vibranium_pickaxe','100d20 242037 393556 5e6085 a6b9dc f0eeff 5a24a4 9e4cf3 db95ff','''
....00000
...04544300.00
....00278420310
......00673210
........022430
.......03107320
......0720.0840
.....0810..0730
....0310...0620
...0320.....010
..0720......010
.0810........0
0430
020
.0
''')
draw('copper_wire','4e201c 862f21 b64c2d e37847 ffa071 ffd5a0','''
.
.......00000
.....005543300
....05421004530
...043005430230
..0430530013020
.0530430..03020
.040030...03020
.040020..032030
.03202000320430
..030154420430
..02300000430
...014444320
..043000000
.0530
.010
''')
draw('strawberry_shake',berry+' 59384a 99778a f8d6dd 301c32','''
...........110
..........1330
.....ccc..120
....c555cc10
...c556e5520
..c55e535e56c
.cc555655555cc
.cdeeeeeeeeedc
..c544433332c
..c5e4444342c
..c5e3444422c
...ce444342c
...c4f34f32c
...c33f33f1c
...cdeeeeedc
....cccccc
''')
draw('blaze_pearl','591526 941a19 cd3412 f35a0f ff9616 ffd337 fff589 fffff1','''
.........0
.....0..030
....03..040.0
....0400350030
..003344554020
..024566654320
.02467022354210
.03570144415320
.04502565402420
.03402465402410
.02340144034210
..013520035310
..012345543210
...0112322110
.....000000
''')
for material,colors,shine in [('iron',iron,'3445332344532'),('gold','56290e a3540a e78e0b ffce20 fff571 fffff1','3445332445533'),('diamond','05383a 086264 0b9b9b 21d8cb 79fff0 ecffff','3453244355432')]:
    rows=['.............00','............0540']
    for i,v in enumerate(shine[:12]):
        rows.append('.'*(11-i)+'0'+v+('3' if v=='5' else '2' if v=='4' else '1')+'0')
    rows+=['.00']
    draw(material+'_rod',colors,' '.join(rows))

assert len(items)==12
board=Image.new('RGB',(80,60),'#282533')
check=Image.new('RGB',(240,60),'#999999')
html=['<!doctype html><meta charset=utf-8><title>A · 16×16</title><style>body{background:#282533;display:grid;grid-template-columns:repeat(4,20vmin);place-content:center;margin:0;height:100vh;gap:3vmin}img{image-rendering:pixelated;width:100%}</style>']
with zipfile.ZipFile(root/'A-16x16.zip','w') as z:
    for i,p in enumerate(items):
        im=Image.open(p).convert('RGBA'); a=im.getchannel('A')
        assert im.size==(16,16) and set(a.getdata())=={0,255} and len(im.getcolors())<=17
        x,y=2+i%4*20,2+i//4*20
        board.paste(im,(x,y),a)
        for j,img in enumerate((im,Image.new('L',im.size,20),ImageOps.grayscale(im))):check.paste(img,(x+j*80,y),a)
        z.write(p,p.name)
        html.append('<img alt="'+p.stem+'" src="data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()+'">')
(root/'A.html').write_text('\n'.join(html),encoding='utf8')
proof=Image.new('RGB',(800,660),'#999999');proof.paste(board.resize((800,600),Image.Resampling.NEAREST));proof.paste(check,(280,600))
target=Path(tempfile.gettempdir())/'mc_a_proof_8651.png';proof.save(target);print(target)
