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


TEMPLATE = '''
  6 443
  5 34543
  5 34565431
  4 34565654321
  4 234565454320
  3 2344545544320
  3 2344554544320
  2 2344454554320
  2 2344545544320
  1 1234454544320
  1 1233444543320
  1 122344444320
  1 122344343320
  2 1123443320
  4 11233220
  6 00000
'''


def template(colors, emblem, rows):
    base = paint(colors, 0, TEMPLATE)
    return paint(emblem, 5, rows, target=base)


icons = [
    # 01 Miner pottery sherd
    paint('442820 633a2f 784536 8c5543 9e6850 af795c c18c70 643a30 73453a 855549 a07157', 1, '''
      7 1111111
      6 12455542
      2 111125665542
      2 124455565542
      2 124456665442
      2 124556654542
      2 124566554341
      2 124545554441
      2 1234656554321
      4 12445443330
      3 124344443320
      2 1244443332100
      1 123333332100
      1 0000000000
    '''),
    # 02 Brush
    paint('483020 6c4b31 886240 a47b4b be9158 dab072 845439 9e684a bf825e d79d74 6b5c57 8d7c70 ab9885 c4b09b e1ccb1 53443f', 1, '''
      12 AB
      11 ABCD
      10 ABCDE
      9 ABCCDE
      8 ABDEDCB
      7 679CBAA
      6 126798A
      5 1246796
      4 12431
      3 12431
      2 12341
      1 12431
      1 1351
      1 121
    '''),
    # 03 Coast armor trim smithing template
    template('373d45 484e59 626674 7c7f8b 9296a5 a8adba bec5ce', '455d78 6494bb 83b8db bbd9e7', '''
      8 ..01
      7 .0121
      5 .012301
      4 .012321
      3 .012320
      3 .122310
      4 .1110
    '''),
    # 04 Sentry armor trim smithing template
    template('343a42 4b4d56 60646a 747982 898c97 9f9fa8 b4b5b9', '595267 86738e a68eab c8b0c9', '''
      7 .0110
      6 .012320
      5 .0123020
      5 0122200
      4 0113210
      4 0122210
      5 01110
    '''),
    # 05 Netherite upgrade smithing template
    template('32151b 471c22 60262a 7d3131 9a433c ab5248 c86e59', '352b31 777478 a9a7a5 d7d4cb', '''
      7 .01
      6 .0121
      5 .012320
      4 .0133320
      4 013323310
      5 .02320
      5 .01210
      5 .01110
    '''),
    # 06 Echo shard
    paint('10191e 15232a 19323a 17434d 1f5962 297982 3b9fa4 6ac8ba 9be3c9 0d2938', 1, '''
      2 12
      1 13521
      1 1465321
      1 13764521
      1 125432321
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
    # 07 Disc fragment 5
    paint('181c24 252b31 34383f 42454c 53565f 656773 7c7e87 426a73 719b9c 293c44', 2, '''
      5 123.
      4 12356
      3 123453
      2 134534.21
      2 13443.2321
      2 2452334551
      2 2452345471
      3 2344431872
      3 2355447791
      4 234444210
      5 23434210
      7 122110
      8 0011
    '''),
    # 08 Bone
    paint('77706a 91877b afa59a c4b8a6 dacbb4 e9dbc4 f1e5ce f9eddb fdf7e6', 1, '''
      10 12.21
      9 124.22
      9 256763
      8 2457632
      7 24567532
      6 24567321
      5 24575321
      4 24575321
      3 24575321
      2 23675321
      1 12467521
      1 245676321
      1 134677542
      2 122..21
    '''),
    # 09 Bone meal
    paint('67656d 85828d a09ca8 b4b0bb c9c6ce dad8de eae7e6 f6f3ed fdfaf2', 3, '''
      7 232
      6 24542
      5 2467542
      4 24767542
      3 2478766542
      2 24658765432
      2 256876765432
      2 246778756432
      2 245675675432
      3 24565465432
      4 123434321
      6 11111
    '''),
    # 10 Honeycomb
    paint('833c18 9f4515 b75b1b d67320 e89524 f4aa32 ffc745 ffd968 ffe699 c97c2c e6a73b', 2, '''
      5 23431
      4 25665431
      3 2674566541
      2 26774378641
      2 276435735641
      1 2564327634641
      1 2657447343641
      2 2673237447641
      2 267743676541
      3 25765476641
      4 2356766541
      5 23455431
      6 122221
    '''),
    # 11 Fire charge
    paint('331c1a 51281e 77351f 9d4720 bc5c1d d97823 ec982d ffb738 ffd763 fff0a6 70432b a65e2b', 2, '''
      6 1221
      4 12344321
      3 12565654321
      3 134676B54321
      2 1256876454321
      2 1347897366431
      2 1356398765431
      2 1245378856431
      2 1234569735431
      3 123456754321
      4 1234565431
      5 12244321
      7 1111
    '''),
    # 12 Clay ball
    paint('444958 606574 767b8a 8c91a0 a1a6b2 b8bdc5 ccd0d4 d9dcdb', 3, '''
      6 1221
      4 12344321
      3 13565654321
      3 145665654321
      2 1356766654321
      2 1356576565431
      2 1356766654321
      2 1245665564321
      2 124565654321
      3 12345554321
      4 122343321
      6 11111
    '''),
    # 13 Prismarine crystals
    paint('46675d 5c8175 7da696 9ab9ac aecfc0 c4dbce dde8dc ecf2e7 6b9789 849f99', 3, '''
      6 221
      5 234221
      4 234565421
      4 345675432
      5 23445421
      5 122332221
      4 23453234221
      3 234563345432
      2 2346753345652
      2 2356543234542
      2 1234332122331
      2 11111.11111
    '''),
    # 14 Fermented spider eye
    paint('391c23 57282b 773631 914337 b55243 ce6857 df816c eca18a 5a3e36 775042 916a4b b48a65 e5baa0', 3, '''
      7 1121
      5 1133411
      4 123567321
      3 12356C54321
      3 13456654321
      3 13565443321
      4 1235444331
      5 112333221
      7 893A221
      8 89BA21
      9 89A21
      10 821
    '''),
    # 15 Ghast tear
    paint('465d5c 637e7d 829c9c a0b9b8 b9d0cc d3e4dd e9f2e7 f8fbef', 4, '''
      8 11
      7 1342
      6 133542
      6 2456632
      5 13577532
      5 24677542
      6 2456542
      6 134542
      7 1232
    '''),
    # 16 Eye of ender
    paint('304038 435846 5d7356 788956 97a25b afb364 c5c17b dbd79a ebe4b1 285743 397b56 4da367 74bf77 a9d489 26432f 141f19', 2, '''
      6 12221
      4 123454321
      3 124567654321
      3 345678876543
      2 12467CAAB7651
      2 1357DACFBA641
      2 1457DBFFBA641
      2 1357DACFA9641
      2 12467CBA97631
      3 234567765431
      3 12345665431
      4 123443321
      6 112211
    '''),
]

paint('62392e 76473a 885645 9e684f', 5, '''
  7 32110
  6 .001201
  6 ..011201
  6 .011.101
  5 .011..
  4 .011...
  4 011....
''', target=icons[0])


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
