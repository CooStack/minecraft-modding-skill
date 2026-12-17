from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from PIL import Image
import json
import sys


def hand_shape(spec):
    rows = spec.strip().splitlines()
    return {(x,y) for y,row in enumerate(rows) for x,key in enumerate(row) if key != '.'}


def source_shape(image):
    return {(x,y) for y in range(16) for x in range(16) if image.getpixel((x,y))[3]}


def study(points):
    return ([sum((x,y) in points for x in range(16)) for y in range(16)],
            (min(x for x,y in points),min(y for x,y in points),max(x for x,y in points),max(y for x,y in points)))


def report(jar):
    # 无色起稿参考。斜书的左下是露出的页口，右上为封面远端。
    book = '''
.
........##
......######
....#########
..############
.##############
.##############
###############
.###############
.###############
..#############
...##########
....#######
.....####
......#
'''
    # 锅的金属支脚不是花盆部件；盆需有连续的收底。
    deep_pot = '''
.
.
.....######
...##########
..############
..############
..############
..############
...##########
...##########
....########
....########
.....######
.....######
........###
'''
    pot = '''
.
.
.
.....######
...##########
..############
..############
...##########
...##########
....########
....########
.....######
.....######
......####
'''
    # 从软果肉的厚主体出发，不按名称绘制飞散的碎片。
    fruit = '''
.
.
........##
......#####
....########
...##########
..############
..#############
..#############
..############
...###########
...##########
....########
.....######
......####
'''
    groups = [('斜视书脊与露页', 'book', [book]),
              ('成品软果长轴与厚主体', 'chorus_fruit', [fruit]),
              ('直立容器初稿与调整：压短外壁、拿掉凸足', 'cauldron', [deep_pot,pot])]
    here = Path(__file__).resolve().parent
    excludes = (here.parent/'ids.txt').read_text(encoding='utf-8').split()
    output = ['无色骨架；原画布，行宽按 y=0…15，边界为首尾非透明像素。']
    with ZipFile(jar) as bundle:
        assert json.loads(bundle.read('version.json'))['id'] == '26.4'
        for label,n,specs in groups:
            assert n not in excludes
            with Image.open(BytesIO(bundle.read(f'assets/minecraft/textures/item/{n}.png'))) as im:
                ref=source_shape(im.convert('RGBA'))
            outlines=[ref,*map(hand_shape,specs)]
            output.extend(['',label,n])
            for j,shape in enumerate(outlines):
                lens,box=study(shape)
                output.append(f'{j}: {len(shape)} 格 {box} 行宽 {lens}')
            for y in range(16):
                output.append('    '.join(''.join('#' if (x,y) in points else '.' for x in range(16)) for points in outlines))
            if n == 'cauldron':
                shifted={(x,y+1) for x,y in outlines[1]}
                inter=len(shifted & ref)
                output.append(f'将初稿整张下移 1 格对齐上口，不裁切：交集 {inter}、并集 {len(shifted | ref)}，仍有长外壁和偏脚。重画连续底部，保留较短的陶壁。')
    path=here/'shape-check.txt'
    path.write_text('\n'.join(output)+'\n',encoding='utf-8')


if __name__ == '__main__':
    report(sys.argv[1])
