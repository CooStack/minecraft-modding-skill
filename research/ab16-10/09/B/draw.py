from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


HERE = Path(__file__).resolve().parent
MARKS = '0123456789ABCDEF'


def paint(colors, top, rows, target=None):
    image = target if target is not None else Image.new('RGBA', (16, 16))
    palette = [ImageColor.getcolor(f'#{color}', 'RGBA') for color in colors.split()]
    for y, row in enumerate(rows.strip().splitlines(), start=top):
        left, marks = row.split()
        for x, mark in enumerate(marks, int(left)):
            if mark != '.':
                image.putpixel((x, y), palette[MARKS.index(mark)])
    return image


def bowl(surface, food=''):
    wood = '2a1b0d 462d16 684523 845a2d a3723a bd9352'
    rows = f'''
      5 122221
      3 12{surface[0]}22
      2 3{surface[1]}2
      2 3{surface[2]}1
      2 144554454321
      3 244433321
      4 12343211
      6 1111
    '''
    return paint(f'{wood} {food}', 5, rows)


BOAT = '''
  4 433
  4 453..322
  3 45623444432
  2 345745776542
  1 3456731226652
  0 34575124532152
  0 45752256423252
  0 46734575412462
  0 36775665324362
  0 377776546346654
  1 367777753456764
  2 3677642.245674
  3 366531..25674
  4 222.....2222
'''

CHEST = '''
  5 0220
  3 02244410
  2 0244553440
  2 24655654420
  2 24155524420
  2 24161524420
  3 4162114320
  4 21721232
  5 121211
'''


def chest(image):
    return paint('4a2716 653719 825026 a36b32 c58c45 e1ab58 f3d27e d5c3a0', 0, CHEST, image)


def boat(colors):
    return paint(colors, 1, BOAT)


icons = [
    # 01 Mushroom stew
    bowl(('788A98','789BCB9897','76887DB997'),
         '785332 a2794d b58d5f c89f70 dfb487 b66c4c e3c192 b99063'),
    # 02 Poisonous potato
    paint('5d4c28 755d2a 8e7034 b28a44 c49e50 d7af62 e9c77b 626b30 7c8437 8d9844 a8ab4f b7b758 525a2a a6963d', 4, '''
      7 721770
      5 2789AA9881
      4 2879BA69881
      3 2849ABA983C1
      2 38459AA889A81
      2 3456499A97771
      2 345D496D78720
      2 245469977821
      3 2787887721
      4 21277711
    '''),
    # 03 Suspicious stew
    bowl(('78A9C8','78A9AC97AA','68AC79BA86'),
         '79713b 9d8850 c3a15f d5b376 ebd39a 716e46 8a9251'),
    # 04 Bowl
    bowl(('222322','3122223332','2112233322')),
    # 05 Golden carrot
    paint('734415 945915 b3711a cb8e20 e5aa2e f2c444 f9d65c fce885 fff3ab 4e4b23 696332 848137 a5a044 c9b34e 8a641f', 1, '''
      7 AB9
      7 ABB..BC9
      5 9BAABACBC9
      6 ACBBCBCD9
      6 245BBAC9
      5 246764CB9
      5 257887CB9A
      4 25778649BB9
      4 2578864.99
      3 24676431
      3 2576431
      2 245531
      2 2341
      2 11
    '''),
    # 06 Beetroot
    paint('492029 682431 8b3041 a9384c c3495c dc6073 ec7a8b f79eac 273a2b 3c5733 52753f 68934c 83a45b a8bd70 6b423e', 1, '''
      9 9B9.89
      8 ABC8.BA
      7 9AC9BC9
      7 9ABCBD9
      6 19ABCBD9
      5 134A9C9
      4 134561E1
      3 135675430
      2 1346765430
      2 1356564320
      2 124564320
      3 1244320
      3 12210
      2 110
    '''),
    # 07 Glow berries
    paint('5a3f20 975724 b96c24 d8882a e9a63b f3c651 f9df79 fff0a8 39452a 4a5a2e 63723b 7c9346 9da552 4f4028 7b621f', 1, '''
      6 AAB9
      3 8B..9AB9
      3 8AA899A..8A
      3 89A23328ABB9
      4 89145631AA8
      5 1246753189
      5 1246541893
      6 12345E253
      7 89247641
      4 2328.136743
      3 135531.12541
      3 1366531.1231
      4 124431
      5 121
    '''),
    # 08 Chorus fruit
    paint('3f2c45 56405c 6b5075 88678f 9d7ca7 b596b8 c8abd0 dec2df e9cee7 4b384e 64486d 9a789b d1b2cd', 2, '''
      6 1221
      5 235642
      5 2346531.11
      4 23456422531
      3 123575246531
      2 1235752467631
      2 2368873467531
      2 235775446531
      2 134654347631
      3 124443575310
      4 12567654310
      5 234763210
      6 12332
    '''),
    # 09 Popped chorus fruit
    paint('492f4d 5d3e60 76507a 90668c a5799e c094b0 d4afc3 e5bdd0 edd1da f3e0e0 644459 895977 eac6d6', 3, '''
      8 223
      7 23452.21
      4 12.2467542
      3 234245788642
      2 2344568997561
      2 1235679985620
      2 2456865575431
      2 2467853565310
      2 1346542446310
      3 12444345310
      4 1122332210
      6 01111
    '''),
    # 10 Acacia boat
    boat('4f2d22 673b2a 865038 a95f3d bc734b d78652 e4985e edac72'),
    # 11 Dark oak boat
    boat('251a14 36271a 4a3523 5e4530 6e5138 7e5b3c 8e6c46 a18155'),
    # 12 Mangrove boat
    boat('3e2020 502827 6f3733 89453d a55247 b86455 c77863 d58c75'),
    # 13 Cherry boat
    boat('54343c 7f535c a16f79 bf8992 d99fa1 e9b3b1 f4c5c2 f8d8d4'),
    # 14 Pale oak boat
    boat('474546 605a58 7c7470 9a9289 b4aba2 cdc3b8 e0d8cc eee6df'),
    # 15 Birch chest boat
    chest(boat('4b4230 6a5d3f 89805c ac9e71 c7b886 daca96 e7d5a2 f0e0b1')),
    # 16 Bamboo chest raft
    chest(paint('41381f 615235 716238 8b7846 a28c4b b8a252 cab45a e0c86e c2b45d 6e793f 8e9850 abaa5a', 2, '''
      5 543
      4 564.542
      3 456465754
      2 45646477554
      1 456464676754
      0 45646457646754
      0 675746247646754
      0 675746256464675
      0 5667562467646574
      1 457664245676464
      2 45764524676464
      3 4564542457664
      4 4322...33642
      5 22......222
    ''')),
]


def review_sheet(images):
    cell = 105
    board = Image.new('RGB', (4 * cell, 4 * cell), '#b5afa7')
    draw = ImageDraw.Draw(board)
    for i, image in enumerate(images):
        x, y = (i % 4) * cell, (i // 4) * cell
        draw.rectangle((x+4, y+4, x+83, y+83), fill='#858585')
        draw.rectangle((x+86, y+4, x+101, y+19), fill='#858585')
        zoom = image.resize((80, 80), Image.Resampling.NEAREST)
        board.paste(zoom, (x+4,y+4), zoom)
        board.paste(image, (x+86,y+4), image)
        draw.text((x+4,y+89), f'{i+1:02}', fill='#282626')
    board.save(HERE/'evidence-icons.png')


if __name__ == '__main__':
    for index, icon in enumerate(icons, start=1):
        icon.save(HERE/f'{index:02}.png')
    review_sheet(icons)
