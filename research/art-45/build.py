"""复现同题材的两组原尺寸像素画与评分板。"""

from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]/'scripts'))
from mc_pixels import draw, proof, study


def paint(rows, colors):
    image = draw(rows.split(),{key:'#'+value for key,value in colors.items()})
    assert image.size==(16,16)
    return image


fruit = paint('''
.........kk.....
...ggg..kbk.....
...gslggbk......
....glmgk.gggg..
.....ggkkglsmg..
....dddkkgggg...
...dhhrarrard...
..dhwwhrarrrad..
..dhwhrrahrrad..
..drrrrahrraad..
..draarrrraabd..
...daarrraabd...
...dbaaaaabbd...
....dbbaabbd....
......dddd......
................
''',dict(k='382326',b='772444',g='214932',s='b3de4a',l='69ae32',m='3a7a32',
         d='45182f',a='b62845',r='ed4443',h='ff8247',w='ffda88'))

lamp = paint('''
......kkkk......
.....kHbbak.....
.....kb..ak.....
....kkbkkakk....
...kHGbbbbbak...
..kHGbbaaaaack..
..kkkkkkkkkkkk..
...kHttottoak...
...kGtoetotak...
...kbtoewotak...
...kboewweock...
...katoeeotck...
..kkcaaaaaackk..
..kHGgbbbcacak..
...kkkaaaakkk...
......kkkk......
''',dict(k='2b1d2b',c='503040',a='824039',b='bf6539',g='e88e4c',G='efaa54',
         H='ffde90',t='14777a',o='22b9a4',e='89f5c8',w='faffdc'))

tile = paint('''
4454444455443444
3333433343343443
3323332333332333
3122222223232233
2112222222221222
2222122221121221
1111111121111111
0000000000000000
4544443434455444
3334343334333343
3322333333332333
3222223323232223
2222211222212222
2122222222221122
1211111111211111
0000000000000000
''',dict(zip('012345',('223341','324c56','386464','44817b','5e9a88','85b59b'))))
for y in range(16):
    x = 11 if y<8 else 3
    tile.putpixel((x,y),tile.getpixel((0,7)))
    if y%8 in (1,2,3,4):
        tile.putpixel((x+1,y),tile.getpixel((0,0)))

def grouped(image, groups):
    other = image.copy()
    for color,points in groups.items():
        ImageDraw.Draw(other).point(points,'#'+color)
    assert image.getchannel('A').tobytes()==other.getchannel('A').tobytes()
    return other


ripe = grouped(fruit,{
    'ffcf65':[(3,7),(4,6),(5,8),(8,10),(9,9)],'fff3bc':[(4,7),(5,7),(4,8)],
    'ff8638':[(3,8),(4,9),(5,9),(6,9),(6,8),(7,7),(9,8),(10,8),(11,7),(8,11)],
    'cc293d':[(7,10),(10,10),(11,9),(6,11),(9,12)],'8d1a40':[(4,11),(5,12),(7,13),(9,11),(10,12),(11,11),(12,10)],
    '661b39':[(4,12),(5,13),(10,13),(11,12)],'8a5424':[(8,2),(9,1)],
    'cfed57':[(4,2),(5,3),(12,4)],'5ea634':[(6,3),(11,4),(12,3)]})
lit = grouped(lamp,{
    'f59957':[(7,1),(5,4),(7,4),(9,4),(4,5),(5,11),(4,13),(7,13),(11,13)],
    'ffe99b':[(6,1),(4,4),(3,5),(5,5),(4,7),(4,8),(11,7),(3,13),(6,13)],
    '71333a':[(6,5),(8,5),(10,5),(7,12),(8,12),(9,12),(10,12)],
    '075664':[(5,7),(6,7),(9,7),(10,7),(5,11),(10,11)],
    '30cbbc':[(8,7),(5,9),(9,10),(7,11),(8,11)],
    '90ffdc':[(6,9),(8,8),(9,9),(6,10),(8,10)],'fffce2':[(7,8),(7,9),(8,9),(7,10)]})
stone = grouped(tile,{
    '2a4954':[(2,2),(3,3),(3,4),(4,4),(7,6),(8,5),(9,5),(10,5),(9,10),(10,10),(10,11),(11,12),(12,12),(13,13),(0,11),(1,10)],
    '69a797':[(1,2),(2,3),(3,5),(8,1),(9,1),(13,3),(14,3),(6,9),(7,9),(12,10),(13,10),(14,11),(2,12)],
    '416e70':[(0,7),(1,7),(6,7),(7,7),(13,7),(14,7),(5,15),(6,15),(12,15),(13,15),(3,12),(11,2)],
    '508980':[(0,0),(1,0),(6,0),(7,0),(13,0),(14,0),(5,8),(6,8),(12,8),(13,8)]})

board = Image.new('RGB',(816,562),'#181c26')
pen = ImageDraw.Draw(board)
for index,image in enumerate((fruit,lit,tile,ripe,lamp,stone)):
    label = 'ABCDEF'[index]
    image.save(root/(label+'.png'))
    print(label,study(image))
    x,y = 16+264*(index%3),16+273*(index//3)
    pen.rectangle((x,y,x+255,y+256),'#29313e')
    pen.text((x+12,y+7),label,'#ecede4',font=ImageFont.load_default(size=20))
    big = image.resize((208,208),Image.Resampling.NEAREST)
    board.paste(big,(x+24,y+34),big)
    board.paste(image,(x+226,y+10),image)
    if index%3==2:
        proof(image,True).save(root/(label+'-tile.png'))
board.save(root/'review.png')
