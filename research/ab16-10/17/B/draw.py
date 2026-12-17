from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


HERE = Path(__file__).resolve().parent


def paint(colors, top, rows):
    sprite = Image.new('RGBA', (16, 16))
    palette = [ImageColor.getcolor(f'#{color}', 'RGBA') for color in colors.split()]
    for y, row in enumerate(rows.strip().splitlines(), start=top):
        column, marks = row.split()
        left = int(column)
        assert 0 <= y < 16 and 0 <= left <= 16 - len(marks), (y, row)
        for x, mark in enumerate(marks, start=left):
            if mark != '.':
                sprite.putpixel((x, y), palette[int(mark, 16)])
    return sprite


def dye(colors, top, pigment):
    cloth = '''
      1 8122344332218
      1 8A912233221A8
      2 89A9111119A98
      4 899A9A998
      6 88888
    '''
    return paint(f'{colors} 502d27 78534b a17968', top, pigment.strip() + '\n' + cloth.strip())


sprites = [
    # 01 Light blue dye
    dye('223f6d 315385 42699f 527fba 678fd0 80aae2 9ac0ef b7d9f3', 2, '''
      4 122
      3 23562
      2 2346652.21
      2 246665623451
      2 245556645651
      2 2344565455431
      2 2354545465431
      2 2345535454431
      1 22345445644321
    '''),
    # 02 Cookie
    paint('522e1c 744323 98602c b37535 c88740 db974d e7a863 f1bc75 6b3e29 885131 a16239', 2, '''
      5 333333
      3 3345565533
      2 345565A55543
      1 34565A56596543
      1 34584564565643
      1 45665699586963
      1 45659565665653
      1 46588655685963
      1 36565689665643
      1 34585656565843
      2 2345665665432
      3 23454554332
      5 222222
    '''),
    # 03 Glowstone dust
    paint('603c21 7d4928 9c6034 bd7c42 dc9750 f1b45f ffc674 ffdf9e 91603e', 3, '''
      7 22
      6 2362
      5 246543
      4 24546543
      3 2456456443
      2 234566453543
      2 2456467546432
      2 3454654354432
      2 2354546436432
      3 23465443432
      4 223434322
      6 22222
    '''),
    # 04 Cyan dye
    dye('163747 205064 28637c 326e8b 42819e 4f91ac 62a6c0 83bdd0', 2, '''
      7 22
      5 23442.22
      4 2456442352
      3 24565456542
      3 23444565442
      2 234545554443
      2 2344554544433
      2 2344344544433
      1 22343445444321
    '''),
    # 05 Orange dye
    dye('683619 935013 b36b1a ca831f e99b29 faae43 ffc467 ffd995', 2, '''
      6 222
      5 235542
      5 2356553222
      4 23465324562
      3 234534345653
      2 2466543445432
      2 2466653454432
      2 2345456544432
      1 22345445644321
    '''),
    # 06 Pink dye
    dye('74435f 9b5681 b96c9e d388b0 e5a1c1 f3b9d2 f8cde0 ffe3e8', 2, '''
      10 22
      9 2352
      3 22...235652
      2 23552.236652
      2 2356532356652
      1 23465556556542
      1 23455345454542
      1 23454445554432
      1 22345445644321
    '''),
    # 07 Lapis lazuli
    paint('142653 1b3672 23498f 2e58a4 3768bc 487ccc 6291dc 81acee', 2, '''
      7 12222
      6 12455321
      5 1236754321
      4 12365343421
      4 13675443421
      4 13446434521
      3 12345344631
      2 12467544532
      2 13464344321
      2 1235344321
      2 123443221
      3 12211
    '''),
    # 08 Nether quartz
    paint('61554e 85736c 9f8b7d b6a491 cab9a6 ddccbd ece0ce f7eddf fcf7ea', 1, '''
      9 222
      8 25642
      2 232...26753
      1 26742.268764
      1 26785325776422
      1 26776425765342
      2 2577645764362
      3 246642576451
      1 23246335642422
      1 25732356542542
      1 26753256543564
      1 25775464523563
      1 23564134412343
      2 2342.122..122
      3 11.11..11
    '''),
    # 09 Netherite scrap
    paint('291914 44281f 58382e 6f4b3e 876050 a17662 b88d74 6f645e 9d8782', 1, '''
      9 11
      7 117871
      5 117876541
      3 115654454541
      2 1244544434331
      1 12444344343211
      2 12345432211
      3 1134321.331
      2 12331.1244431
      1 1233322344431
      2 124434444321
      3 123444321
      4 123321
      5 1111
    '''),
    # 10 Prismarine shard
    paint('28564e 3d7468 528d7e 6ca394 86b4a5 9dc7b7 b6d8ca cce7db 4e776d', 2, '''
      3 22
      3 24321
      2 24553221
      3 2456543221
      3 234565432321
      4 23455326432
      4 23445465432
      5 2346545321
      5 2345464321
      6 234543431
      6 123454321
      7 1234321
      8 1221
    '''),
    # 11 Magenta dye
    dye('562e69 763981 8d4b9e a65bb5 bf70c5 d588d4 e4a2e0 f3bde9', 2, '''
      10 222
      9 23552
      5 22.235652
      4 23552356652
      4 23565356542
      2 2234554456542
      1 23455445565432
      1 23456565454432
      1 22345445644321
    '''),
    # 12 Rabbit stew
    paint('321e13 513219 734826 986236 b8814a d29c60 714230 985539 b96f49 d5895b efab76 edc99a 774934', 5, '''
      7 89
      5 7789BA
      3 778A6A98977
      2 789A8B8769AB
      2 3779A8879A721
      2 235554544321
      3 2443333221
      4 12343211
      6 1111
    '''),
    # 13 Sweet berries
    paint('481c22 5f2227 852b2f a63134 c53b3b df514c f16d58 294329 3e5c31 5a763b 7a8a4a', 2, '''
      6 112
      5 124321
      5 235432..12
      2 79.23432.1242
      2 789.2332.2351
      2 78A7..21.2432
      2 7887779.23432
      3 787132..2332
      2 77.124321..21
      1 77..235432
      1 7...234432
      6 2332
    '''),
    # 14 Pumpkin seeds
    paint('9d8757 b5a171 c8b37c d8ca94 e8d8a3 e9dfad', 4, '''
      5 3
      5 43.....3
      5 541....43
      6 1..43.41
      8 542
      3 3....1...3
      3 43.......43
      3 541.43...541
      4 1..541...1
    '''),
    # 15 Wooden sword
    paint('292013 3e2e18 533e21 6b5128 835f2e a57c3d c39a56 382415 583b22 7a562e 946a34', 0, '''
      13 222
      12 2651
      11 26541
      10 26541
      9 26541
      8 26541
      2 22...26541
      2 234.26441
      3 24545441
      3 2454341
      4 23321
      3 89A1222
      2 89A1.1221
      1 1891...11
      0 1A21
      0 111
    '''),
    # 16 Gold nugget
    paint('6c4513 85581a a27320 c59831 dfb748 f4cf62 fbe483 fcf39e fffbd0', 4, '''
      6 222
      5 25642
      5 2676532
      5 2787532
      5 2676532
      6 256432
      6 246321
      7 2321
      8 21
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
