from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


HERE = Path(__file__).resolve().parent


def paint(colors, top, rows):
    image = Image.new('RGBA', (16, 16))
    palette = [ImageColor.getcolor(f'#{color}', 'RGBA') for color in colors.split()]
    for y, row in enumerate(rows.strip().splitlines(), start=top):
        left, marks = row.split()
        assert 0 <= y < 16 and 0 <= int(left) <= 16 - len(marks), (y, row)
        for x, mark in enumerate(marks, start=int(left)):
            if mark != '.':
                image.putpixel((x, y), palette[int(mark, 16)])
    return image


INGOT = '''
  10 11
  7 112562
  4 1125676552
  2 125667666652
  0 1576666666776521
  0 1477666667765420
  0 2447766776544310
  0 2344777644445310
  0 2345565444543210
  1 23465444543210
  2 23454433331
  3 1123311
'''


def dye(colors, top, powder):
    base = '''
      0 801123344332108
      0 89A012233221A98
      2 89A9111119A98
      4 899A9A998
      6 88888
    '''
    return paint(f'{colors} 4d2d29 77564f a27c6b', top, powder.strip() + '\n' + base.strip())


sprites = [
    # 01 Redstone dust
    paint('2e0809 4a1110 631610 7d2017 97291d b83122 cb432c d65437', 3, '''
      7 22
      6 2352
      5 235432
      4 23554321
      3 2344433210
      2 235442354310
      2 2345453342310
      2 2456432322310
      2 1234531323110
      3 01223422110
      4 001222100
      6 00000
    '''),
    # 02 Cookie
    paint('563421 784824 99612c b47636 c78842 d8964b e7a963 f0bc74 6d4229 875033 a2643c', 2, '''
      5 333333
      3 3345656433
      2 34565665A543
      1 3456566596543
      1 34565A84565643
      1 45685698586963
      1 45659565665653
      1 46568655685963
      1 36565689865643
      1 34585656565843
      2 2345665665432
      3 23454554332
      5 222222
    '''),
    # 03 Iron ingot
    paint('4f5357 686d70 858b8e a2a7aa babfc1 ced1d4 e2e4e3 f3f5ef', 2, INGOT),
    # 04 Red dye
    dye('742133 9b2b3b b33d48 cc4d52 e35a58 f46d64 fd8174 faa295', 3, '''
      7 33
      3 2233444.22
      2 234565543242
      2 246656545542
      3 235554656542
      2 2346655545432
      2 2356565545432
      1 2345644564432
    '''),
    # 05 Light blue dye
    dye('203f6c 305487 426aa0 527fbb 648fce 7ba8e3 9bc3f0 beddf8', 2, '''
      4 222
      3 23552
      2 2356652.22
      2 245665523452
      2 245556544652
      2 2344555445432
      2 2354545455432
      2 2345545454432
      1 2334544564432
    '''),
    # 06 Yellow dye
    dye('71551a 9b7a1c b99e22 cfb92a e1cb35 edde50 f5ea7a f9f0a1', 1, '''
      10 33
      9 3565
      7 33456542
      6 345566542
      5 3456656542
      4 34555656542
      3 345565654542
      2 3456656545432
      2 3456545454432
      1 2345644564432
    '''),
    # 07 Gold ingot
    paint('713c16 8d5118 b2751d cc9324 e2ad34 f4c74c fbdc61 ffed87', 2, INGOT),
    # 08 Amethyst shard
    paint('46306c 563987 704cab 875fc4 a67ed9 c19ae9 d7b4f4 eed0fa fcddf7', 2, '''
      10 2332
      8 2346542
      7 23467542
      6 234687542
      6 246774632
      5 246764633
      4 246754532
      3 235765432
      2 23476432
      2 2356432
      2 234642
      3 23432
      4 232
    '''),
    # 09 Lapis lazuli
    paint('142653 183677 234a91 2d57a7 366ac4 497ed3 6495df 83b1ef', 2, '''
      7 12222
      6 12355321
      5 1236764321
      4 12365343421
      4 13657443421
      4 13446434521
      3 12345344531
      2 12367544532
      2 13464344321
      2 1235344321
      2 123443221
      3 12211
    '''),
    # 10 Melon slice
    paint('343916 4b521b 62691e 7e8426 a3a43b bdb579 e1c3a1 9e2a28 b6362e d64c3f ed6251 852522', 2, '''
      10 31
      9 2341
      8 236431
      7 2785431
      6 27985431
      5 278985431
      4 279A795431
      3 27A989B5431
      2 2798B9896431
      1 279A998B9631
      1 245669996431
      2 2344454431
      3 2222221
    '''),
    # 11 Dried kelp
    paint('10110e 1c1c17 292922 38372d 474634 565442 68634c 767059', 1, '''
      7 40
      5 134540..20
      4 23543043220
      3 234323244330
      2 2334533445430
      1 22345223345540
      1 23354443345530
      0 234343554235430
      0 23435234425330
      0 1342532334330
      1 134423243330
      1 12332243430
      2 0122332230
      4 00122200
      5 00000
    '''),
    # 12 Glow berries
    paint('654421 885020 a96222 c8782b e89d3d f6b858 ffce72 ffe19a 384b24 4d6027 667539 87903d 9ea746 a97f2e', 1, '''
      8 8BA
      7 8BCAB
      7 89ABB8
      6 899A9B8
      5 89.89AB8
      3 2333.8A9B8
      2 245543.89B8
      1 24567541.8B8
      1 256775431.89
      1 246675431.8
      1 245654321243
      2 345643.25654
      3 22332.245643
      8 235542
      9 2332
    '''),
    # 13 Fermented spider eye
    paint('361423 4e1d2d 672337 852d42 a1394b bb4d53 d46461 ed9182 64392f 865340 a37353 c89a76 f0c9a6', 4, '''
      7 1122
      6 1244311
      5 134567431
      5 1456C5431
      5 135654431
      4 1343344431
      3 123434431
      4 11223341
      8 8921
      8 8A1
      9 81
    '''),
    # 14 Glowstone dust
    paint('634123 82502a a46837 c28249 df9c51 f0b460 ffcb72 ffdc91 926345', 3, '''
      7 22
      6 2352
      5 246432
      4 24646532
      3 2464546432
      2 235465574432
      2 2456464653432
      2 3454654354432
      2 2354546436432
      3 23464543432
      4 223434322
      6 22222
    '''),
    # 15 Diamond shovel
    paint('173d39 235e54 2c8b79 3aab96 52c6ae 73e0c8 a8f4df 553c22 77562d a87d45 382414', 2, '''
      11 112
      10 12552
      9 125342
      8 1253342
      9 173452
      8 789152
      7 789A.1
      6 789A
      5 789A
      4 789A
      3 789A
      2 789A
      3 7A
    '''),
    # 16 Beetroot soup
    paint('351e10 523218 714624 936034 ae7a49 c79663 732823 912e2b a93632 c74a3f d9604e', 5, '''
      5 122221
      3 12677888721
      2 36789AA98782
      2 479988877871
      2 234555443321
      3 2444333221
      4 12344321
      6 1121
    '''),
]


def save_sheet(images):
    cell = 105
    sheet = Image.new('RGB', (4 * cell, 4 * cell), '#b5afa7')
    drawing = ImageDraw.Draw(sheet)
    for index, image in enumerate(images):
        x, y = (index % 4) * cell, (index // 4) * cell
        drawing.rectangle((x + 4, y + 4, x + 83, y + 83), fill='#858585')
        drawing.rectangle((x + 86, y + 4, x + 101, y + 19), fill='#858585')
        zoom = image.resize((80, 80), Image.Resampling.NEAREST)
        sheet.paste(zoom, (x + 4, y + 4), zoom)
        sheet.paste(image, (x + 86, y + 4), image)
        drawing.text((x + 4, y + 89), f'{index + 1:02}', fill='#282626')
    sheet.save(HERE / 'evidence-icons.png')


if __name__ == '__main__':
    for index, sprite in enumerate(sprites, start=1):
        sprite.save(HERE / f'{index:02}.png')
    save_sheet(sprites)
