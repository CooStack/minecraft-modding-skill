from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


HERE = Path(__file__).resolve().parent
DIGITS = '0123456789ABCDEF'


def paint(colors, top, rows, target=None):
    icon = target if target is not None else Image.new('RGBA', (16, 16))
    palette = [ImageColor.getcolor(f'#{color}', 'RGBA') for color in colors.split()]
    for y, row in enumerate(rows.strip().splitlines(), start=top):
        left, marks = row.split()
        for x, mark in enumerate(marks, start=int(left)):
            if mark != '.':
                assert 0 <= x < 16 and 0 <= y < 16, (x, y, row)
                icon.putpixel((x, y), palette[DIGITS.index(mark)])
    return icon


BOOK = '''
  8 0111
  6 0144431
  4 014345431
  2 01455454431
  1 145554445431
  0 13455454445431
  0 143454455444311
  0 17455444443167
  0 128454443167776
  1 12844316777660
  2 1283167776600
  3 12867766000
  4 12866000
  5 1100
'''


def book(cover):
    pages = 'bdb7a0 e8e1c8 f4efd9'
    return paint(f'{cover} {pages}', 1, BOOK)


PATTERN = '''
  3 1222222221
  2 136888886331
  1 12678877776321
  1 12355555555421
  2 112444444311
  3 2366888732
  3 2367888732
  3 2378888732
  2 23678887732
  2 237888887732
  2 237888887732
  2 236788878732
  2 236677777632
  2 123333333321
'''


def banner_pattern(stamp):
    base = paint('554332 6b5945 8e7b61 ac9c7f bbad8d c6b798 d8c9ad e7dabe f2e7cc', 1, PATTERN)
    return paint('80745c 93876b a29579 b1a58a', 7, stamp, target=base)


BRICK = '''
  9 111
  7 115651
  5 115675451
  3 11557645521
  1 1157764564321
  0 15776546543221
  0 26455665432220
  0 24365454322200
  0 2337654322200
  1 23234322200
  2 233322000
  3 222000
'''


icons = [
    # 01 Popped chorus fruit
    paint('452b47 633c5e 81547b 9b6c92 b686a7 c998b3 dbb0c3 edc7d1 f5d9db f8e3e1 74536e a87e99 d2a5ba', 3, '''
      7 122
      6 12343.21
      4 12.2357642
      3 234245788432
      2 1235578997541
      2 2345679987620
      2 2456865585420
      2 2467864585310
      3 356754468421
      3 124434653210
      4 1122433210
      6 01011
    '''),
    # 02 Suspicious stew
    paint('332012 553719 734c26 916234 ac7843 c38f55 735f34 9b804a b69a60 c9ac6c d5b478 ebd49a 8f8d57 bca568 8d663b', 5, '''
      5 122221
      3 13689A8B941
      2 3A89AD8AAAB82
      2 4A77ACAA8AA41
      2 234554544321
      3 2443333221
      4 12343211
      6 1111
    '''),
    # 03 Book and quill
    paint('655d69 837d89 a9a5ae c8c6c9 e5e3df f1eee6 fbfaef 423a46', 0, '''
      13 12
      12 3452
      10 234652
      9 2346651
      8 2346651
      7 2346541
      7 135642
      6 234531
      6 13421
      5 17421
      5 171
      4 171
      4 71
    ''', target=book('322119 563a2b 795137 95684a ab825b bd926a')),
    # 04 Written book
    paint('633533 875345 b57762 d79b7e d8b683 af945e', 3, '''
      8 122
      6 12322
      5 1234521
      4 12044221
      3 1222221
      3 121
    ''', target=book('331e20 572c2c 75413d 93544a a86757 b97562')),
    # 05 Enchanted book
    paint('582d3d 854357 ab6980 d995a2 81532c b98142 e0b565 f5d992', 3, '''
      9 011
      8 01223
      7 01123
      6 01123
      5 01223
      4 01234
      3 013564
      3 014764
      4 46754
      4 4464
    ''', target=book('372133 572c47 77334e 933b58 b34b61 c65b70')),
    # 06 Empty map
    paint('605041 7e6953 988365 b19c77 c9b38b d9c299 e7d3aa f2e0ba f9ebce a29374', 2, '''
      9 23321
      7 23456621
      5 2346777621
      3 23467777631
      2 236877777631
      2 245688777641
      2 256778876431
      2 36577866321
      2 356858631
      3 36798621
      3 2579621
      4 255321
      5 13310
    '''),
    # 07 Filled map
    paint('675342 80694f 9a815e b49c77 cbb58a dfc99d efdeb1 f6e5bd dbe0a2 bdce86 aabb73 7eab9c 9bc5ab c3d1a0 d9a98a ecd6aa',2, '''
      9 23321
      7 23456621
      5 2346777621
      3 23467B86731
      2 2368BC987631
      2 2456BCAC8741
      2 2567CBBA9431
      2 36579BCC321
      2 3568A9631
      3 367D8621
      3 257F621
      4 255321
      5 13310
    '''),
    # 08 Paper
    paint('737478 93939a acabb1 c3c3c8 d6d5d8 e4e3e3 f1f0ec fcfaf4 fffdf8', 2, '''
      8 2331
      6 2356621
      4 2356777621
      2 235677887621
      1 2467788877621
      1 2677888877421
      2 2677888774321
      2 356788774321
      3 2678774321
      3 357774321
      4 2674321
      4 234321
      5 2221
    '''),
    # 09 Name tag
    paint('4c3937 6b5147 916b52 ad8567 c29a76 d6b28b e8cba1 f1d9b5 a4a6a4 c4c6b8 dbdcd1 7e8b87', 1, '''
      11 B88
      10 B9A.B
      10 B9.AB
      9 23B8AB
      7 2346B8B
      6 3456.5421
      5 3456765421
      4 3456765421
      3 3456765421
      2 346765421
      2 46765421
      2 2565421
      3 24321
      4 121
    '''),
    # 10 Glow item frame
    paint('41332c 593e31 744e36 93643f b47c4d ce955a ebac6b 325a55 477b68 5b9e7e 78b98d 91d5a9 b6e7be cff5da 65523c 857149', 2, '''
      7 22
      1 45665665665643
      1 5BBAABABABA973
      1 5D8FFFFFEEE873
      1 5C9FFFEEFFF983
      1 5C8FFFFEFEF873
      1 5C9FEFEEFFF973
      1 5B8FFFFEFEF973
      1 5C8EFFEEFFE873
      1 4B9FEFFFEEE973
      1 4B8EFEFFEEE873
      1 49ABABBABAA873
      1 23343433434332
    '''),
    # 11 Flower pot
    paint('502828 6c3730 894738 a75843 bf6f52 d38968 e6a57e f0b893 50321f 684330 895746', 4, '''
      5 433334
      3 3455666543
      2 357888889654
      2 45889999AA43
      2 467655555643
      2 346655545431
      3 2456544431
      3 2356543321
      4 346543321
      4 235543210
      5 1222111
    '''),
    # 12 Globe banner pattern
    banner_pattern('''
      6 .111.
      5 .10201.
      5 1002031
      5 1332011
      5 .12021.
      6 .111.
    '''),
    # 13 Firework rocket
    paint('602527 833134 a74648 c44e50 df676b ed8383 fa9c92 795331 9b6c42 bb8855 d4a76e 94818a b7a5a9 dbc6c2 f0dfd7 f8efe5', 1, '''
      14 3
      12 245
      10 24553
      9 245653
      8 245651
      7 1CDDC1
      6 1DEEC1
      5 124431
      4 124431
      4 1CCDC1
      4 7A9CBC
      3 7897
      2 7897
      1 789
    '''),
    # 14 Brick
    paint('623328 834235 9f4d3c b15e48 c36f53 d68263 e19b78 efb090', 2, BRICK),
    # 15 Nether brick
    paint('291c21 3c2530 4f2e3d 613746 713f4e 824957 955865 ac6472', 2, BRICK),
    # 16 Flower banner pattern
    banner_pattern('''
      8 1
      6 10101
      5 1023201
      6 13231
      7 101
      8 1
    '''),
]


def review_sheet(images):
    cell = 105
    panel = Image.new('RGB', (4 * cell, 4 * cell), '#b5afa7')
    draw = ImageDraw.Draw(panel)
    for index, image in enumerate(images):
        x, y = (index % 4) * cell, (index // 4) * cell
        draw.rectangle((x+4, y+4, x+83, y+83), fill='#858585')
        draw.rectangle((x+86, y+4, x+101, y+19), fill='#858585')
        large = image.resize((80, 80), Image.Resampling.NEAREST)
        panel.paste(large, (x+4, y+4), large)
        panel.paste(image, (x+86, y+4), image)
        draw.text((x+4, y+89), f'{index+1:02}', fill='#282626')
    panel.save(HERE / 'evidence-icons.png')


if __name__ == '__main__':
    for i, image in enumerate(icons, start=1):
        image.save(HERE / f'{i:02}.png')
    review_sheet(icons)
