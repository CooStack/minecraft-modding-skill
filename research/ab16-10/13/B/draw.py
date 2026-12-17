from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


HERE = Path(__file__).resolve().parent


def paint(colors, top, rows, target=None):
    image = target if target is not None else Image.new('RGBA', (16, 16))
    palette = [ImageColor.getcolor(f'#{color}', 'RGBA') for color in colors.split()]
    for y, row in enumerate(rows.strip().splitlines(), start=top):
        left, marks = row.split()
        for x, mark in enumerate(marks, start=int(left)):
            if mark != '.':
                assert 0 <= x < 16 and 0 <= y < 16, (x, y, row)
                image.putpixel((x, y), palette[int(mark, 16)])
    return image


DISC = '''
  5 11111
  2 11233433211
  1 1233443443321
  1 23453266254321
  0 123432768244321
  0 122344666433221
  0 122334434432211
  1 1222333332221
  2 11122222111
  5 11111
'''


def record(label):
    grooves = '101115 1c1c21 29292e 343538 414247 525156'
    return paint(f'{grooves} {label}', 3, DISC)


ARMOR = '''
  11 04
  10 04541
  10 06.41
  9 045651
  9 0453210
  2 045422223320
  1 045432222210
  1 453222223454
  1 432222224344
  1 321122223234
  1 011111111110
'''


icons = [
    # 01 Echo shard
    paint('0c141b 152127 1d2c34 173d49 194d55 256c74 378990 51aca9 79cec2 0b2933', 1, '''
      2 12
      1 135211
      1 1465321
      1 13764321
      1 125433321
      2 1232324321
      3 12232324321
      4 12323674321
      5 1232345431
      6 122233421
      7 12234521
      8 1236451
      9 134541
      10 01110
    '''),
    # 02 Netherite upgrade smithing template
    paint('311c21 492328 622b2d 7c3733 96433c ad5147 c66556 3d3239 766e72 a6a1a1 d9d2ce', 0, '''
      6 443
      5 34543
      5 34565431
      4 34565654321
      4 234565454320
      3 2344547544320
      3 2344578744320
      2 2344578984320
      2 2344789A98320
      1 1234789A989320
      1 1233779A977320
      1 1223448A84320
      1 122344898320
      2 11234477320
      4 11233220
      6 00000
    '''),
    # 03 Music disc 13
    record('b9a44d d5c16a e2cd79'),
    # 04 Music disc 11
    paint('101014 1b1a20 24232a 302e35 3c3941 555059 62554c 796b58', 3, '''
      5 11111
      2 11234433211
      1 1234444333221
      1 23445266654321
      0 123443767433211
      0 12234466743..21
      0 12234443432.21.
      1 1223344331.2
      2 111222221
      5 1111
    '''),
    # 05 Music disc otherside
    record('288db2 76c793 9ad2cd'),
    # 06 Recovery compass
    paint('17282f 263940 263a44 34454e 485c64 617983 819da0 a5c4c1 d7ebd8 2c6268 3d9290 5bbcb1 99e3cd b5f8dd', 2, '''
      5 122221
      3 1267767621
      2 125532344521
      1 12532222234521
      1 14332222223341
      1 14332233223341
      1 15333CD3323351
      1 1643CBD3323461
      1 17533BA3335461
      2 17725A2334661
      3 12777766621
      5 111111
    '''),
    # 07 Golden horse armor
    paint('6a3c10 8c4b15 aa6318 c68720 dda831 f2c747 ffde70', 3, ARMOR),
    # 08 Leather horse armor
    paint('492a1a 5d3521 7c472b 955737 ad6940 c5814f dd9b65', 3, ARMOR),
    # 09 Iron helmet
    paint('242426 3d3c3f 626265 818489 a1a4a5 babdbd d7dad7 edefea', 3, '''
      5 111111
      4 124665421
      3 1256765421
      3 1356654421
      3 1345221431
      3 1341111431
      3 1341111421
      3 1231111421
      4 11....11
    '''),
    # 10 Diamond boots
    paint('123c3a 1a5654 24877e 27a498 3cc6b4 5fe8d0 99f7df c4fbeb', 3, '''
      4 111..111
      3 15651..1541
      3 15641..1541
      3 14541..1431
      3 14531..1541
      3 14531..1441
      2 145431..15431
      1 1454431..14541
      1 1344320..01342
      1 11100......000
    '''),
    # 11 Chainmail chestplate
    paint('43454a 5e6368 787e84 8d9297 a8adb0 c4c7c5 d6d9d6', 2, '''
      1 12221....12221
      1 14341....14341
      1 15.452..254.41
      1 145.43554.4531
      1 13.453.45.5431
      1 1121535.353211
      3 153.45.541
      3 1454534.51
      3 14.3545431
      3 1345.34341
      3 1245345341
      4 13434331
      5 111111
    '''),
    # 12 Bundle
    paint('492d1c 624126 815534 a56a41 c5824e db9a62 eab77b f2cd9d 835b3c 9b673f', 1, '''
      6 4433
      5 456233
      5 456532541
      6 456645421
      5 345665421
      4 3467754321
      3 34566454321
      2 345666554321
      2 356676655321
      2 345666655421
      2 345665554321
      2 234555544321
      3 23444443321
      5 12222221
    '''),
    # 13 Arrow
    paint('4d382a 68452d 996b46 bb8a59 777674 989996 bdbeb9 d9dad5 edebe2', 2, '''
      12 654
      11 6784
      10 5674
      10 645
      9 234
      8 234
      7 234
      6 234
      5 234
      4 234
      3 5734
      2 5764
      2 564
    '''),
    # 14 Firework star, uncolored base
    paint('25262a 3e3f43 55565b 6a6c73 81858b 989da3 b0b2b7 5d5857', 2, '''
      7 22
      5 22..22
      4 234..442
      3 234.43.32
      3 23.4544.32
      2 2.353.4.4531
      2 2.454.3.4521
      3 2344544331
      3 22.34531.2
      4 223.32.21
      5 1122111
      7 111
    '''),
    # 15 Totem of undying
    paint('64401b 8b5720 ad7328 cb8a33 e1a543 f1bf5e f8d57e fbe7a0 276a44 41945a 75ae64 7b541f', 1, '''
      6 2333
      5 235653
      5 345765
      4 23587853
      4 2359A953
      1 23434566543342
      1 23545667654432
      2 234455654432
      3 2234565432
      5 345653
      5 345543
      5 234543
      5 234432
      6 1222
    '''),
    # 16 Purple dye
    paint('45254f 602f73 783d93 9551ae ad6ac0 c88bd3 dba6e2 553060 704386 8a60a1', 2, '''
      10 112
      9 14541
      5 12.145541
      4 1451245431
      4 1455324541
      2 124532345431
      1 1455324455431
      1 1455434555431
      1 2354344543431
      1 17223334322271
      2 1792234222871
      3 17832222871
      4 1178888711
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
        enlarged = image.resize((80, 80), Image.Resampling.NEAREST)
        sheet.paste(enlarged, (x+4, y+4), enlarged)
        sheet.paste(image, (x+86, y+4), image)
        draw.text((x+4, y+89), f'{index+1:02}', fill='#282626')
    sheet.save(HERE/'evidence-icons.png')


if __name__ == '__main__':
    for i, image in enumerate(icons, start=1):
        image.save(HERE/f'{i:02}.png')
    review_sheet(icons)
