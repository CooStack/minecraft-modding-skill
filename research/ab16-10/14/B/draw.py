from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


HERE = Path(__file__).resolve().parent


def paint(colors, top, rows, image=None):
    if image is None:
        image = Image.new('RGBA', (16, 16))
    palette = [ImageColor.getcolor(f'#{color}', 'RGBA') for color in colors.split()]
    for y, row in enumerate(rows.strip().splitlines(), start=top):
        start, marks = row.split()
        for x, mark in enumerate(marks, start=int(start)):
            if mark != '.':
                assert 0 <= x < 16 and 0 <= y < 16, (x, y, row)
                image.putpixel((x, y), palette[int(mark, 16)])
    return image


def tool(head_colors, top, head):
    shaft = paint('392810 563e1c 795c2a 997643 c39b55 251b0f', 5, '''
      10 234
      9 2340
      8 2340
      7 2340
      6 2340
      5 2340
      4 2340
      3 2340
      2 2340
      2 015
    ''')
    return paint(head_colors, top, head, image=shaft)


RABBIT = '''
  9 001
  3 1110.12320
  2 134320245420
  1 13566435665420
  1 14677666666530
  1 13577635666520
  2 14663543665420
  2 14642435664310
  2 1362102355430
  3 131..13445310
  4 11....124310
  11 11430
  12 0001
'''


sprites = [
    # 01 Echo shard
    paint('10171d 16232c 1b303a 173c45 20525a 226976 34858d 51b8b3 83d8c7', 1, '''
      2 120
      1 13510
      1 146521
      1 13765410
      1 125653210
      1 1122333210
      2 1132324210
      3 12233264321
      4 11224574321
      5 1123334321
      6 112234221
      7 11223521
      8 1223641
      9 123421
      10 00110
    '''),
    # 02 Netherite upgrade smithing template
    paint('341819 4c2022 60262a 743232 8b3b38 a24b43 b75b4b 675653 877b77 a59a92 cdc4b8', 1, '''
      4 33333333
      3 45665555531
      3 45655544431
      3 24565445421
      3 24564474421
      3 24554787421
      3 24547898731
      3 23578A98731
      3 235479A7941
      3 23444898431
      3 23454898421
      3 12344444321
      4 123433221
      5 1111111
    '''),
    # 03 Purple dye
    paint('4b283f 56324f 6f3a76 85469c 9d55b8 b66bcc c283d7 d49ade 5c3e4c 7b515d 996b7c', 2, '''
      5 22233
      4 23555532
      4 246665532
      5 2354655432
      4 23455454632
      3 235546455432
      3 245654565443
      2 2354655544432
      1 23456445644332
      1 28333465433382
      2 28A8333433882
      3 28983233882
      4 288998882
      6 222222
    '''),
    # 04 Resin clump
    paint('66301d 873b1c a7471c c35b1a de731f ef8e29 ffaa3a ffc353 ffda71 90401f', 2, '''
      8 33323
      6 33466743
      5 347876653
      4 35766567643
      3 347776664532
      2 3465666454321
      2 3454655544321
      1 34546555443321
      1 23555544334521
      1 23555443346751
      2 22233212358751
      8 23566521
      10 22221
    '''),
    # 05 Resin brick
    paint('642812 833413 a8450b c95d0e e9791a f99225 ffaf3d ffc75b ffdb84', 2, '''
      10 22
      7 223562
      4 2235676532
      2 235766555632
      1 35766555667632
      0 357765566777632
      0 468665687653432
      0 346867876543421
      0 345876655434421
      0 34465554434421
      1 245454444221
      2 2444433221
      3 222221
    '''),
    # 06 Nether star
    paint('526c6d 658688 87a5a5 a5bec0 c0d2d2 dbe8e4 f1f2d9 fff6ad fffbcb', 1, '''
      8 2
      7 232
      6 23532
      6 24642
      4 223576321
      3 234577754321
      2 2345787877654
      2 2346786767554
      3 234577776543
      4 123576421
      6 24642
      6 13531
      7 232
      8 1
    '''),
    # 07 Raw rabbit
    paint('84574d 966459 ad776b c88e80 dda99a eac1af f5d6c3 fce5d3', 1, RABBIT),
    # 08 Cooked rabbit
    paint('61321d 7f4126 9d5934 b8774b cb9164 dca878 e9bb8d f0cda6', 1, RABBIT),
    # 09 Diamond axe
    tool('164440 225d55 347670 379c8d 46bbaa 73dbc7 a5ead7 193d38', 1, '''
      8 112
      7 125621
      6 1255421
      6 25544321
      6 25444321
      7 12344421
      8 7233421
      9 72221
      11 11
    '''),
    # 10 Stone hoe
    tool('29292b 454548 636267 818287 99989b afadae 484137', 1, '''
      7 1111
      6 124432
      7 11234321
      9 123321
      10 13421
      9 62311
    '''),
    # 11 Golden pickaxe
    tool('523915 795418 a97719 d5a023 eebb32 f9d446 ffeb74 473411', 2, '''
      6 122221
      5 3565444321
      6 1122344421
      9 7235421
      10 122431
      10 1..441
      12 2441
      12 2451
      13 351
      13 11
    '''),
    # 12 Charcoal
    paint('131416 1c1b19 282620 353127 433c31 514838 685a45 776950', 1, '''
      7 111
      5 1223321
      4 136654221
      3 1235754211
      3 12436553211
      3 123235422321
      2 1223212321211
      2 1332112231121
      2 1243211123221
      2 1123432123211
      2 1221323211211
      3 112211221211
      4 1111111211
      6 11111
    '''),
    # 13 Copper nugget
    paint('6a3827 8b4932 a6563e c16b4d da805e ed9b78 f8b298', 5, '''
      8 22
      7 2452
      6 245542
      5 2456542
      5 2543431
      4 2334321
      5 12221
    '''),
    # 14 Iron ingot
    paint('4f5051 6e7072 888a8d a3a5a6 bbbdc0 cdced0 e2e3e1 f5f4ef', 2, '''
      10 22
      7 222552
      4 2225666552
      2 226666666652
      0 26766666667762
      0 257766666776542
      0 255776677654451
      0 245577765444551
      0 244556544455431
      1 2456544454331
      2 24554433331
      3 2223311
    '''),
    # 15 Pumpkin pie
    paint('774622 995b2b b67536 d08b4a de9a50 ebac61 f3bd75 f8ca85 b87954 d3955e e6a461', 4, '''
      5 333433
      3 3467776433
      2 3466AA997642
      1 346A98589A7642
      1 366A958589A7641
      1 3659855699A8641
      1 346843689A9761
      1 34555.679A9761
      2 2333..78A8761
      7 34776431
      7 2222231
    '''),
    # 16 Flower pot
    paint('4c261f 61342a 794336 905546 ab6754 c37d67 da947d e7a78a 583126 724236', 2, '''
      6 1222
      4 23455432
      3 24556655432
      3 25688899642
      3 25688999652
      3 26765665542
      3 24665655432
      4 2456554432
      4 235654432
      5 24554321
      5 2344321
      6 12221
    '''),
]


def save_review_sheet(images):
    cell = 105
    sheet = Image.new('RGB', (4 * cell, 4 * cell), '#b5afa7')
    draw = ImageDraw.Draw(sheet)
    for index, image in enumerate(images):
        x, y = (index % 4) * cell, (index // 4) * cell
        draw.rectangle((x+4, y+4, x+83, y+83), fill='#858585')
        draw.rectangle((x+86, y+4, x+101, y+19), fill='#858585')
        enlarged = image.resize((80, 80), Image.Resampling.NEAREST)
        sheet.paste(enlarged, (x+4, y+4), enlarged)
        sheet.paste(image, (x+86, y+4), image)
        draw.text((x+4, y+89), f'{index+1:02}', fill='#282626')
    sheet.save(HERE / 'evidence-icons.png')


if __name__ == '__main__':
    for index, sprite in enumerate(sprites, start=1):
        sprite.save(HERE / f'{index:02}.png')
    save_review_sheet(sprites)
