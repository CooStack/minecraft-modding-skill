from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


HERE = Path(__file__).resolve().parent
MARKS = '0123456789ABCDEF'


def paint(colors, top, rows, target=None):
    sprite = target if target is not None else Image.new('RGBA', (16, 16))
    palette = [ImageColor.getcolor(f'#{color}', 'RGBA') for color in colors.split()]
    for y, row in enumerate(rows.strip().splitlines(), start=top):
        left, marks = row.split()
        for x, mark in enumerate(marks, start=int(left)):
            if mark != '.':
                assert 0 <= x < 16 and 0 <= y < 16, (x, y, row)
                sprite.putpixel((x, y), palette[MARKS.index(mark)])
    return sprite


SHERD = '''
  7 1111111
  6 12555542
  2 111125665542
  2 124455565442
  2 124456655342
  2 125566555341
  2 124566554341
  2 124556545441
  2 1234565443211
  4 12445443330
  3 124345443320
  2 1244443332100
  1 123333332100
  1 0000000000
'''


def sherd(sign):
    clay = '422721 62372d 774436 895443 9c6650 ab765c bc886b'
    icon = paint(clay, 1, SHERD)
    return paint('62392d 734438 895545 9f6952', 5, sign, target=icon)


icons = [
    # 01 Name tag
    paint('5e4539 7d5a45 9b7558 b18c6b c7a480 dab893 edcea6 f8deb5 80817d 989b95 bbbeb3 d6d8c9', 1, '''
      12 89A
      11 9B.A
      10 8B..9
      9 29A.A9
      7 2349A98
      6 245.75421
      5 3456765421
      4 3456775421
      3 3456765321
      2 3456765321
      2 456765321
      2 35665421
      3 245421
      4 2221
    '''),
    # 02 Flower pot
    paint('572c27 77362d 904738 ac5945 c16d51 d68967 e4a081 f3b995 573b28 734734 956048', 4, '''
      5 233332
      3 2456666542
      2 356888889642
      2 45889999AA43
      2 467656555643
      2 345655544432
      3 2456544431
      3 3457543321
      4 356543321
      4 235543210
      5 1222111
    '''),
    # 03 Trial key
    paint('4d2a20 6d3c24 925029 ad642d c77a33 de973c eeb14a f5ca6d ffe695 552b29 392527 735d49', 1, '''
      10 1221
      9 157653
      8 1677872
      8 2686672
      7 167.7.62
      7 16866762
      6 167697941
      5 14676851
      4 146542
      3 146541
      2 146541
      1 14654321
      1 465541
      1 254241
    '''),
    # 04 Ominous trial key
    paint('24202d 393443 505163 636780 7a8198 929cb0 acb1c1 c4cbd5 e1e6e5 6c2c49 482b3d b64458', 1, '''
      10 1331
      9 167653
      8 1677872
      8 2686772
      7 16BB9B62
      7 1686A762
      6 1676A9A41
      5 14567751
      4 146542
      3 136541
      2 136541
      1 13554321
      1 345541
      1 254241
    '''),
    # 05 Breeze rod
    paint('484459 626078 787892 9092ab a8abc2 bcc1d4 d0d8e2 e7ecec f7f6f9 a3a1c7 b3b0d7', 1, '''
      12 132
      11 2572
      10 267A2
      9 257529
      8 247A2
      7 247642
      6 24852
      5 246752
      4 24942
      3 247A42
      2 25742
      1 24652
      1 24752
      1 1352
    '''),
    # 06 Wind charge
    paint('607985 738d9a 8ea6af a7bcc3 c1d2d6 d9e5e4 eaf0ed f4f5f1 fbfaef 9baec2 afc2d0 d1d7e2', 2, '''
      6 12321
      4 123444321
      3 23776764321
      3 478554655321
      2 1478544656541
      2 1376532467651
      2 1356212368751
      2 1246322587641
      2 1236447876541
      3 124657765421
      4 12455544321
      5 12244321
      7 1221
    '''),
    # 07 Armadillo scute
    paint('623d34 80493d 9b5747 ac6653 be7862 cf8d72 dea586 e8b99a f1c9aa 7b5140 9a624f', 2, '''
      6 12221
      4 123466543
      3 13456776541
      2 123478765541
      2 136478765532
      2 147657654431
      2 125676454321
      2 134655544321
      3 12366544321
      4 1345543321
      5 123443321
      6 1233321
      8 1111
    '''),
    # 08 Turtle scute
    paint('253c25 355030 42643a 527b43 67914f 82a35b 98b36a b0c277 cbd08e 4c7350 6e9867 8cac74', 2, '''
      6 11111
      4 122344321
      3 12365765421
      2 134678765421
      2 135676765421
      2 134544453421
      2 123435434321
      2 135536546531
      3 14664346642
      3 13565435421
      4 1345444321
      5 1233321
      6 11111
    '''),
    # 09 Leather
    paint('4f2a1d 683722 81452c 9e5635 ba683f cc7d4d dc925b e8a86d efb982 754631', 1, '''
      5 22111
      2 12.235643.21
      2 235455654352
      3 25665555642
      3 23565756541
      4 2457576542
      4 2356576541
      4 2356765531
      4 2456676541
      3 23576565541
      3 24565564541
      3 23655544441
      2 234333433332
      2 222..122..21
    '''),
    # 10 Brush
    paint('4b311e 69452b 855b37 9f7145 b68853 e1b371 8c5b40 ac694b c8825b e3a479 70635b 968174 b7a18e cfbaa5 e9d6bb 574540', 1, '''
      12 AB
      11 ABCD
      10 ABCDE
      9 ABCCDE
      8 ABDEDCB
      7 679CBBA
      6 126897A
      5 1231686
      4 12341
      3 12431
      2 12341
      1 12431
      1 2341
      1 121
    '''),
    # 11 Angler pottery sherd
    sherd('''
      7 .2110
      6 .212.1
      5 .212..10
      4 .212...10
      4 010.....10
      5 .......010
      8 ..000
    '''),
    # 12 Miner pottery sherd
    sherd('''
      7 32110
      6 .001201
      6 ..011201
      6 .011.101
      5 .011..
      4 .011...
      4 011....
    '''),
    # 13 Explorer pottery sherd
    sherd('''
      7 ..01..
      6 .012121
      5 .01230210
      5 012300211
      5 .0120210
      6 .011121
      7 ..11..
    '''),
    # 14 Nautilus shell
    paint('674135 805241 95644d ad785c c28d6b d6a67f e7bb93 f1cda9 f8ddbd ffe8cc 58403a 7c5549 a16d59 b98469 d4a489', 1, '''
      6 334333
      4 345566543
      3 45678776543
      2 4569874D6543
      2 4689764DC5321
      1 3568764DCB432
      1 4577654DCAB32
      1 4657655DCCB32
      2 3567656DD432
      2 34587666D432
      2 234567765432
      3 23456654321
      4 233444321
      6 112211
    '''),
    # 15 Heart of the sea
    paint('162c52 1d3864 194781 1b5898 206cad 217fc5 3399df 51b5ea 7ac9ef a1dbf3 c1eef7 2666a3 1c4a6d', 2, '''
      6 12221
      4 123665431
      3 12678765431
      3 136898765321
      2 12589A8754321
      2 1368987654321
      2 145787665B321
      2 1356766655431
      2 1245566765431
      3 135456576532
      3 12454576542
      4 1244565431
      6 122321
    '''),
    # 16 Phantom membrane
    paint('5f585f 7b7378 948a8e ada0a1 c4b5ae d4c5ba e5d7c8 f1e5d4 f7edde 8f7d83 b39da0 c9b4b1', 2, '''
      9 221.11
      8 2345621
      6 234677652
      4 23467787642
      3 234687766532
      2 2356776754.2
      2 246777675421
      2 2367776B542
      2 2456765A42
      2 235665A421
      2 23455A321
      3 1234431
      3 11.221
    '''),
]


def review_sheet(images):
    cell = 105
    sheet = Image.new('RGB', (4 * cell, 4 * cell), '#b5afa7')
    draw = ImageDraw.Draw(sheet)
    for index, image in enumerate(images):
        x, y = (index % 4) * cell, (index // 4) * cell
        draw.rectangle((x+4, y+4, x+83, y+83), fill='#858585')
        draw.rectangle((x+86, y+4, x+101, y+19), fill='#858585')
        large = image.resize((80, 80), Image.Resampling.NEAREST)
        sheet.paste(large, (x+4, y+4), large)
        sheet.paste(image, (x+86, y+4), image)
        draw.text((x+4, y+89), f'{index+1:02}', fill='#282626')
    sheet.save(HERE/'evidence-icons.png')


if __name__ == '__main__':
    for i, image in enumerate(icons, start=1):
        image.save(HERE/f'{i:02}.png')
    review_sheet(icons)
