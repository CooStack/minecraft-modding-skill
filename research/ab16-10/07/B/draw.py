from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


HERE = Path(__file__).resolve().parent
DIGITS = '0123456789ABCDEF'
SPRITES = [
    # 01 Powder snow bucket
    ('343a3c 596064 7d8589 9da7a9 c6ccca e5e9e6 fefdf4 91a9b6 b2c9d3 d8e8e9 f0f8f5 738b9d', 0, '''
      6 56A
      4 07AA6650
      2 0179666AA970
      2 0996A6669960
      2 018989998810
      2 0537878B2210
      2 054332221210
      2 045443332210
      2 045543322210
      2 035543322210
      2 035543322110
      3 0454332210
      3 0354322210
      4 03432210
      5 000000
    '''),
    # 02 Tadpole bucket
    ('343b40 59616a 818b93 a3acae c8d0cd e8eae0 233e8f 3159aa 4f80d1 74adde 2c221e 4a332a 674231 956348 be9163 100f13', 1, '''
      5 000000
      3 0034444300
      2 0389998988210
      2 0788998C78C0
      2 0187989BCDCF0
      2 0536A7BDEDA10
      2 045336ABCA210
      2 045443332210
      2 045543322210
      2 035443322110
      3 0454332210
      3 0354322210
      4 03432210
      5 000000
    '''),
    # 03 Cod
    ('58413b 716151 897668 a39079 c3b398 d9ccb0 e8ddbf 767774 999895 b9b9ac d7d5c3 282528 b09876 8e8984', 1, '''
      11 0010
      10 12348
      8 13348B0
      7 12248180
      6 1238A987
      4 0112489A9
      3 012248997
      4 12348770
      3 12349871
      3 1328970
      3 128970
      1 01.2780
      1 01237810
      1 011...0
    '''),
    # 04 Salmon
    ('522d27 73382d 974735 bd5646 d9735d ec9377 f1ad88 584f3d 6f6d49 969263 a9a574 c2b389 e5bea0 201d1d', 1, '''
      10 0770
      9 789A80
      8 78A9AD7
      6 2789BBC80
      5 23589BC70
      3 0346758C70
      2 1234554C70
      3 12454C71
      2 12344C710
      2 2344C710
      3 235C0
      1 07.23C0
      1 77237710
      1 077...0
    '''),
    # 05 Tropical fish
    ('793c28 a85125 c85f26 e17526 f08f2f ffac48 ffc367 513732 af9377 d3b997 f1dcb9 fff2d5 30242a', 1, '''
      9 21
      8 321
      7 23132
      5 12345321
      4 1234567A431
      3 123457B6C431
      3 23457A654431
      2 123458544321
      2 134447BA321
      2 1347BA4321
      2 1367A4320
      1 13243220
      1 1233210
      1 121...10
    '''),
    # 06 Pufferfish
    ('75432a 995a35 ac713f bd8950 cc9f62 e2b875 ebc58c f6d8a3 f6e1b9 f8eacb fff2d9 2f2526 5c3927 b67f43', 1, '''
      5 ..2...1
      4 2.24.213
      3 .236545403
      3 12535436454
      2 .34665B54420
      2 233B7757543
      1 .34778777642
      1 233788C87642
      1 .24789A98631
      1 233689986420
      1 .2356786431
      2 2.13454410
      2 .1.3.1..1
      3 ..0
    '''),
    # 07 Cooked cod
    ('543326 704733 865840 a06645 b17b57 bf8b63 ca9b72 d8ad80 e4bf92 edcc9f 94674c f1d8ac', 2, '''
      8 012110
      7 24776651
      6 347898641
      5 24789B8650
      5 2357687531
      4 2459787531
      3 2458786420
      2 2457976321
      1 3477765320
      1 245766421
      1 235443210
      2 11222110
      3 0000
    '''),
    # 08 Cooked salmon
    ('582d26 773829 97442e b25236 ca6440 db784b ea8a56 f39d62 f4b77f f7c89a f6d9aa b88155', 2, '''
      8 011210
      7 24664741
      5 4574876531
      5 4577898420
      4 34589785631
      4 45897756320
      3 46797764321
      2 45798976421
      1 45786654320
      1 3467564321
      1 355543221
      2 13332110
      3 00110
    '''),
    # 09 Snowball
    ('8394a4 96a5b4 aabbc8 bed0d8 cddae2 dde7e9 eaf0ef f6f7f2 fffdf6 d5e2ea', 2, '''
      6 1231
      4 236777631
      3 36788877531
      2 368888876541
      2 478887776541
      2 478787766542
      2 477877696431
      2 367776695431
      2 366675955321
      3 25766594321
      4 246544321
      5 0122231
      7 011
    '''),
    # 10 Slimeball
    ('294e31 3f6b3b 508944 68a64e 80ba55 97cb62 adde72 c8ea8c e2f1a7 63ba69 75c878', 3, '''
      6 1221
      4 12566431
      3 1567876431
      2 25788664532
      2 25675765432
      2 26454556432
      2 25453456431
      2 24348954321
      3 13479A6432
      4 124565321
      5 0122321
      6 0011
    '''),
    # 11 Magma cream
    ('6c2c22 8b3321 aa4423 c94e25 e16b28 ee8d2e f5a636 ffbe4c ffd46a ffe78e', 2, '''
      6 2112
      4 12344432
      3 1356665432
      2 24788876431
      2 24799867541
      1 257887576430
      1 246767586430
      1 235576876420
      2 13456776431
      3 0256664320
      4 013344320
      5 0112210
      7 001
    '''),
    # 12 Ink sac
    ('20252f 29313d 323c4a 3c4a58 485868 586b7c 6c7a83 78868b', 1, '''
      9 22110
      7 24555320
      6 346765421
      5 3466533210
      5 3455532320
      5 2344322320
      4 2343232210
      4 2324322210
      3 234323210
      3 34323100
      2 4233210
      2 2310.10
      1 110...0
      1 0
    '''),
    # 13 Glow ink sac
    ('16434a 1b5961 26737a 318e91 3da9a7 51c4bc 73d7cc 9ce8d9 c2f3dc e8ffe5', 1, '''
      9 43320
      7 46787531
      6 468988542
      5 4689986540
      5 3578876541
      5 3457764531
      4 3466543121
      4 3456434320
      3 345432430
      3 46432410
      2 5343410
      2 4430.10
      1 320...0
      1 10
    '''),
    # 14 Dragon's breath
    ('555064 78738d 9a92a9 c3bace ece5ea 67556d 7d3977 995193 be65ab d47ab7 e995cf f6b8db 60465b 99766e bd9581', 1, '''
      6 5DEC
      5 25DDC5
      5 345552
      6 3..1
      6 3..1
      5 4....2
      4 4.3....2
      3 439A98982
      3 43AB989762
      3 39AA987A72
      3 28A979B761
      4 189787762
      5 1667651
      7 1111
    '''),
    # 15 Honey bottle
    ('675342 86694b 9b7448 b17d37 c28838 d69a41 e8aa49 f5bd58 ffcc68 f8d489 f8e9b5 a4a99b c4c4b0 e0dbc0 ac855a', 1, '''
      6 1EE1
      5 1E9E10
      5 DCBBBC
      6 C..B
      6 C..B
      5 D...B
      5 D....C
      4 D9A865C
      4 CAA8764B
      4 B8976653
      4 19876753
      4 18766642
      5 1766542
      5 122211
    '''),
    # 16 Bottle o' enchanting
    ('4e475f 6a617d 877c9d a998c5 c3acd8 e4d4ed 596f56 74844e 879743 a7b64a c7cb53 dddd69 efea87 f9f5b0 9b91ab c4b7ce', 1, '''
      6 13310
      5 245432
      5 233210
      6 E..2
      6 E..2
      5 F....2
      4 F.CBD..2
      3 FCBDCB982
      3 EBBDCBBA92
      3 EAACDBBA82
      3 2ABCCEA873
      4 1AAAB9882
      5 1788862
      7 1111
    '''),
]


def paint(colors, top, rows):
    palette = [ImageColor.getcolor(f'#{color}', 'RGBA') for color in colors.split()]
    sprite = Image.new('RGBA', (16, 16))
    for y, row in enumerate(rows.strip().splitlines(), start=top):
        left, pixels = row.split()
        for x, code in enumerate(pixels, start=int(left)):
            if code != '.':
                sprite.putpixel((x, y), palette[DIGITS.index(code)])
    return sprite


def review_sheet(images):
    cell = 106
    grid = Image.new('RGB', (4 * cell, 4 * cell), '#aaa59f')
    draw = ImageDraw.Draw(grid)
    for index, image in enumerate(images):
        x, y = index % 4 * cell, index // 4 * cell
        draw.rectangle((x + 6, y + 4, x + 85, y + 83), fill='#8b8b8b')
        draw.rectangle((x + 87, y + 4, x + 102, y + 19), fill='#8b8b8b')
        enlarged = image.resize((80, 80), Image.Resampling.NEAREST)
        grid.paste(enlarged, (x + 6, y + 4), enlarged)
        grid.paste(image, (x + 87, y + 4), image)
        draw.text((x + 6, y + 87), f'{index + 1:02}', fill='#272529')
    grid.save(HERE / 'evidence-icons.png')


if __name__ == '__main__':
    images = [paint(*definition) for definition in SPRITES]
    for index, image in enumerate(images, start=1):
        image.save(HERE / f'{index:02}.png')
    review_sheet(images)
