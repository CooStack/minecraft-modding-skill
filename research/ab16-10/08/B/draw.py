from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


HERE = Path(__file__).resolve().parent
DIGITS = '0123456789ABCDEF'


def item(colors, top, rows):
    palette = [ImageColor.getcolor(f'#{color}', 'RGBA') for color in colors.split()]
    icon = Image.new('RGBA', (16, 16))
    for y, row in enumerate(rows.strip().splitlines(), start=top):
        left, marks = row.split()
        for x, mark in enumerate(marks, start=int(left)):
            if mark != '.':
                icon.putpixel((x, y), palette[DIGITS.index(mark)])
    return icon


def stew(colors, surface):
    wood = '312013 4e301b 6b472a 8e6237 a97d4c c29a66'
    rows = f'''
      5 122221
      3 13{surface[0]}21
      2 3{surface[1]}2
      2 4{surface[2]}1
      2 234555544321
      3 2443432221
      4 12233321
      6 1121
    '''
    return item(f'{wood} {colors}', 5, rows)


def review_sheet(icons):
    cell = 105
    panel = Image.new('RGB', (4 * cell, 4 * cell), '#b5afa7')
    draw = ImageDraw.Draw(panel)
    for index, icon in enumerate(icons):
        x, y = (index % 4) * cell, (index // 4) * cell
        draw.rectangle((x+4, y+4, x+83, y+83), fill='#858585')
        draw.rectangle((x+86, y+4, x+101, y+19), fill='#858585')
        enlarged = icon.resize((80, 80), Image.Resampling.NEAREST)
        panel.paste(enlarged, (x+4, y+4), enlarged)
        panel.paste(icon, (x+86, y+4), icon)
        draw.text((x+4, y+89), f'{index+1:02}', fill='#282626')
    panel.save(HERE / 'evidence-icons.png')


icons = [
    # 01 Cooked cod
    item('61412c 80583a 986b45 ac8056 bd9262 cdab76 dec090 ebd4a6 f2e0b5 543425', 1, '''
      11 231
      10 145.1
      10 25532
      10 23421
      6 23.44321
      5 24555521
      5 4687551
      4 34787731
      3 34687541
      3 36887531
      2 34775631
      2 4697631
      2 3575421
      3 133210
    '''),
    # 02 Cooked salmon
    item('552a24 74362a 93432d ad5537 c36945 d3794c e28d59 ecaa74 f3bd86 f8d2a0', 2, '''
      12 321
      11 45.1
      10 24532
      10 24541
      6 22.45521
      5 34566731
      5 4686752
      4 34588752
      4 46798631
      3 34687531
      2 34698541
      2 4578631
      2 23565410
    '''),
    # 03 Raw mutton
    item('642b2f 823239 a83e42 c34d52 d75b5e e26e70 f18787 f7a695 f8c5ae f8d6bd e5a68e 9b605d', 2, '''
      9 12210
      8 1344320
      7 14565430
      6 246765321
      6 356654321
      5 135456320
      4 134665430
      4 23576532
      4 23665320
      4 3A875420
      3 B8996430
      2 B98A321
      3 BB20
    '''),
    # 04 Cooked mutton
    item('452820 603728 77472d 8d5435 a3653e b4764a c89160 d9a776 ebbb8b edcba4 ab785c 7a4f3d', 2, '''
      9 12310
      8 1345420
      7 23465432
      6 245754321
      6 356644320
      5 245754320
      4 244675420
      4 34566320
      4 23556430
      4 4A876430
      3 B8996430
      2 B98A321
      3 B210
    '''),
    # 05 Raw porkchop
    item('814c4f a25c5d bb6a6e cf7e7f e18e8b eda29d f5b4a7 f8c7b8 fcdfca efe0cd e69799 ba666e', 3, '''
      8 12221
      6 126777762
      5 2765555672
      4 27864564582
      3 278655A4672
      2 277555454572
      2 28645455A672
      1 27654A555682
      1 278655445871
      1 28755657871
      2 1878877741
      3 124444210
    '''),
    # 06 Cooked porkchop
    item('542e20 703b29 8b4d31 a35f3b b6764a c48759 d29a6b e2ae7d ecc395 dba486 a2634f ce9e77', 3, '''
      8 12221
      6 124666642
      5 2544655642
      4 26765456562
      3 265654A4642
      2 266454454452
      2 27646465A652
      1 26544A565662
      1 267645546771
      1 37664566771
      2 1667677641
      3 124443210
    '''),
    # 07 Rabbit stew
    stew('a96d3c c88c52 d6a260 edbb71 f5d3a1 a95531 d7813e 9b623e 88502f 785633',
         ('887998', '789BCDA897', '67899C9897')),
    # 08 Rabbit's foot
    item('674128 8b5731 a56a3b bd8148 cc9b62 d8ae76 e6c590 f3d8a6 fae8c2 8d5d50 bd8c72 e3b79d', 2, '''
      9 3.332
      8 3457642
      8 3467674
      7 34676741
      6 34576641
      6 3576631
      5 3467541
      4 34586431
      3 34587521
      2 34587531
      2 3567642
      2 39AB521
      3 12321
    '''),
    # 09 Rabbit hide
    item('735038 956743 b48055 c89a68 d4ab7d e2be92 eecda5 f1d8b0 f6e1bd a5785d', 2, '''
      2 121.12.21
      2 24323534321
      3 3577743542
      4 256787542
      5 35778542
      5 3467642
      4 35666521
      4 45667532
      3 357886542
      3 4677685421
      3 3467754321
      2 24234432321
      2 21.22.2..11
    '''),
    # 10 Rotten flesh
    item('492c27 64372c 784332 925038 a95e40 bf6d4b c78159 d5976b 524330 6c5538 828052 938f5e 555438', 2, '''
      9 231..1
      8 3455231
      7 15466541
      6 2357B7652
      6 345BA6552
      4 3245568941
      3 345558B948
      2 345679A641
      2 2348955438
      2 3458A54481
      2 345897481
      3 1244431
      3 11.11
    '''),
    # 11 Poisonous potato
    item('514122 725727 8d6e2f ac8740 c09a49 d4ae60 e8c27b 626a30 778236 879644 9eac52 b4b65c 555a29 9b903a', 3, '''
      7 728770
      5 2799A9881
      4 287ABA99821
      3 2848AAB9B8C1
      3 38459889A871
      2 2453499A97871
      2 34564D9A87771
      2 345D596D78720
      2 2855D9977821
      3 2788887721
      4 21277711
      5 11111
    '''),
    # 12 Potato
    item('70441d 8e5724 ab7230 be853a ce9848 dcae58 e8bd6a f0cc80 f5d994 95632f ad7e42 c59854', 3, '''
      7 232221
      5 245666642
      4 35677876642
      3 3566887A6542
      3 356778676532
      2 346868675B432
      2 4577967665431
      2 46568766A5431
      2 356776765431
      3 2455656431
      4 12454321
      5 11121
    '''),
    # 13 Mushroom stew
    stew('87613c ad8456 c09b68 d1a87a e7bf96 eacda3 9d5236 b86748 704e33',
         ('788998', '789AB99887', '7688DCC987')),
    # 14 Beetroot soup
    stew('752625 942e28 ae3830 c44934 d65b44 e07458 e99473 a5463a',
         ('678986', '89A9B9D987', '6789889876')),
    # 15 Cookie
    item('704623 925d2f ab7537 c18a47 d39a55 e3ac68 edbe80 f2cc91 513523 6e452b 8c6342 a97a51', 2, '''
      6 122321
      4 1234554321
      3 23567B756432
      3 35679A567532
      2 245678B657642
      2 34675667A6541
      1 23569A576B5421
      1 34668B56765431
      1 24567546A6541
      2 235674698542
      2 1354567A5431
      3 12455444321
      5 12333321
    '''),
    # 16 Pumpkin pie
    item('713e23 934f29 b46532 ca7c3d dc8c46 e6a054 f0b771 f6c68b ab4f25 c05f28 d5782e e38835 f09b48 f4ac5e b56e42 d8a164', 3, '''
      6 233432
      4 2356666542
      3 356DCCCB6652
      2 346DCCDCCB653
      1 346CDCCBCBB652
      1 346CCDCCCB9652
      1 346BBCCBBC8652
      1 24576666655431
      1 244FF5F5544331
      2 2344444E43221
      3 23333432221
      5 12222221
    '''),
]


if __name__ == '__main__':
    for number, icon in enumerate(icons, start=1):
        icon.save(HERE / f'{number:02}.png')
    review_sheet(icons)
