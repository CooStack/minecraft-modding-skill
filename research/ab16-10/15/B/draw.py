from pathlib import Path

from PIL import Image, ImageColor, ImageDraw


HERE = Path(__file__).resolve().parent


def paint(colors, top, rows, target=None):
    sprite = target if target is not None else Image.new('RGBA', (16, 16))
    palette = [ImageColor.getcolor(f'#{color}', 'RGBA') for color in colors.split()]
    for y, row in enumerate(rows.strip().splitlines(), start=top):
        left, marks = row.split()
        assert 0 <= y < 16 and 0 <= int(left) <= 16 - len(marks), (y, row)
        for x, mark in enumerate(marks, start=int(left)):
            if mark != '.':
                sprite.putpixel((x, y), palette[int(mark, 16)])
    return sprite


INGOT = '''
  10 11
  7 112552
  4 1125666552
  2 125666676652
  0 157666666677652
  0 147766666776541
  0 244776677654431
  0 234477764444531
  0 234556544454321
  1 2346544454321
  2 23454433331
  3 1123311
'''


DYE = '''
  11 222
  8 2346652
  7 24566542
  6 24555642
  4 2236554652
  3 24655456542
  2 245566554432
  2 245666554432
  1 2345644564432
  1 28324553443382
  2 28A8533433882
  3 28985333882
  4 288998882
  6 222222
'''


def tool(head_colors, top, head):
    handle = paint('301c10 53391b 765529 9b7337 c09349 2c1e12', 5, '''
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
    return paint(head_colors, top, head, target=handle)


sprites = [
    # 01 Charcoal
    paint('111112 191813 24211b 302b21 3b3427 49402f 5c503a 67593f', 1, '''
      7 1111
      5 1223331
      4 123653221
      3 1235743211
      3 12345653211
      3 112234322321
      2 1213212431211
      2 1322112231121
      2 1243211124321
      2 1123421123211
      2 1211323211211
      3 112211221211
      4 1111111111
      6 1111
    '''),
    # 02 Iron ingot
    paint('535456 686a6d 84878a a1a3a6 babdc0 d0d2d4 e1e3e1 f4f6f2', 2, INGOT),
    # 03 Black dye
    paint('0a0a10 14141e 201b25 302a3e 3b3850 4a475f 5a5670 61576c 523231 77524d 936d64', 2, DYE),
    # 04 White dye
    paint('58566c 79778e 9897a9 b0aebd c4c3cf dad9e1 f1f1ee fcfaf6 5b3635 825851 a78374', 2, DYE),
    # 05 Glistering melon slice
    paint('655019 8b6314 ae8022 d29b26 edba43 ffdb68 ffe796 8c271e ad3023 cc4430 df5539 ed7150 9f571d b87728', 1, '''
      4 23
      3 2452
      2 234D21
      2 246AB231
      2 245AB4B21
      2 245B63B431
      2 234A3A6A431
      2 134B4A4A5431
      2 134B53BA46531
      3 145B34AA4B51
      3 234AB545B531
      4 2344B66B641
      5 2344446541
      7 11111111
    '''),
    # 06 Diamond sword
    paint('153c3a 21564e 298376 32a891 45cbb3 5de6ce 8bf4dd c1fbed 4b341e 6d4b2c 987445 b48851 22695d', 0, '''
      12 111
      11 1671
      10 16751
      9 16751
      8 16751
      7 16751
      2 12...16751
      2 134.16751
      3 15646751
      3 1455351
      4 134221
      3 89A1C22
      2 89B1.12C1
      1 1891...11
      0 1A41
      0 111
    '''),
    # 07 Golden axe
    tool('574016 846017 ae811a d6a625 eabb31 f9d451 ffe37e 68481d', 1, '''
      9 22
      8 2652
      7 265432
      6 26544321
      6 25444321
      7 22344421
      8 7234421
      9 72321
      11 22
    '''),
    # 08 Stone pickaxe
    tool('222326 3b3b3e 55555a 6c6e74 8c8d91 a3a2a2 b7b7b7 393237', 2, '''
      6 22222
      5 2465544321
      6 112234432
      10 73543
      10 12343
      10 1.234
      12 234
      12 234
      13 34
      13 11
    '''),
    # 09 Copper ingot
    paint('673321 84462e 9e5337 b96445 cb7655 de8865 ee9d77 f8b492', 2, INGOT),
    # 10 Netherite ingot
    paint('191418 281e22 372b31 48393f 54464c 615459 70656a 887d81', 2, INGOT),
    # 11 Raw gold
    paint('6c481c 925c21 ab7220 c58b23 e0a126 f4b832 ffd04a ffe472 fff18c 9d681f ba862d', 3, '''
      6 3333333
      4 3346676543
      3 345678776543
      2 3568767766543
      1 35687787667643
      1 36688778765641
      1 35677676655641
      1 24667656546751
      1 24565554467851
      2 2455443457761
      2 234543.456641
      3 22221..22221
    '''),
    # 12 Redstone dust
    paint('300a08 4e100d 681810 841c15 a12819 b73121 ce4127 dd542e 5b130e', 3, '''
      7 11
      6 1231
      5 134521
      4 12354321
      3 1344343210
      2 134543352310
      2 1245343224310
      2 1345532322310
      2 0134321323110
      3 01213222110
      4 00111110
      6 00000
    '''),
    # 13 Slimeball
    paint('334d2f 42673b 51864b 67a757 80ba69 96cc75 aadd86 c5ed9b dcf3b6 70aa60', 2, '''
      6 1221
      4 12455431
      3 1256676431
      3 25688764321
      2 246877653221
      2 246676554321
      2 245665665321
      2 236554563221
      3 23565654221
      3 1235544321
      4 112333321
      6 1111
    '''),
    # 14 Bread
    paint('503715 73521f 916829 ac7c2e c2903a d2a147 e4b15a eec775 b87b30', 1, '''
      9 22221
      7 22345521
      6 235678651
      5 2358556521
      4 23567765421
      3 235677875421
      2 2355567754321
      2 2357668754321
      1 235667654321
      1 23566765421
      1 2345675431
      1 2345554321
      1 122444321
      2 12233321
      3 1111
    '''),
    # 15 Cookie
    paint('50301d 754923 93602c b27837 cc8b42 dc9a4d e6ac62 f2c37e 673c27 965b38 ae7247', 2, '''
      5 333333
      3 3345656433
      2 345656658543
      1 34565565965543
      1 34865684565643
      1 45965699586963
      1 45659565665663
      1 46568655665963
      1 36565689965643
      1 34585656565843
      2 2345665665432
      3 23454554332
      5 222222
    '''),
    # 16 Golden apple
    paint('5b3617 80531b 9e691b bb841e d69c26 ecb833 f5cd48 f9e468 fff490 8e611f', 1, '''
      9 2
      8 43
      8 3
      5 3332333
      3 345873467433
      2 3456788765432
      2 3457887765432
      2 3456766656432
      2 2345665657432
      2 2345655546432
      3 234565565432
      3 23455666532
      4 2344554432
      5 12223321
    '''),
]


def save_sheet(images):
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
    sheet.save(HERE / 'evidence-icons.png')


if __name__ == '__main__':
    for i, sprite in enumerate(sprites, start=1):
        sprite.save(HERE / f'{i:02}.png')
    save_sheet(sprites)
