"""用字符网格绘制原尺寸像素图；检查独立静态 PNG 的轮廓、明度或平铺。"""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageColor, ImageDraw, ImageOps, ImageStat


def draw(rows, palette):
    """每字符一格，点号为透明；其余字符按色表映射。"""
    if not rows or not rows[0] or any(len(row)!=len(rows[0]) for row in rows):
        raise ValueError('rows 至少需要一行像素，每行字符数须相同且大于 0')
    colors = {key:ImageColor.getcolor(value,'RGBA') for key,value in palette.items()}
    if '.' in colors:
        raise ValueError("字符 '.' 表示透明像素，请从 palette 中移除该键")
    colors['.'] = (0,0,0,0)
    image = Image.new('RGBA',(len(rows[0]),len(rows)))
    image.putdata([colors[c] for row in rows for c in row])
    return image


def study(image):
    image = image.convert('RGBA')
    alpha = image.getchannel('A')
    gray = image.convert('L')
    visible = image.width*image.height-alpha.histogram()[0]
    result = dict(size=image.size,visible=visible,bounds=alpha.getbbox(),
                  colors=sum(c[3]>0 for _,c in image.getcolors(maxcolors=image.width*image.height)),
                  luma=ImageStat.Stat(gray,alpha).extrema[0] if visible else None)
    if visible:
        # 保留原画布坐标；外接框只反映占位，不判断主体和设计锚点。
        left, top, end_x, end_y = result['bounds']
        right, bottom = image.width-end_x, image.height-end_y
        result.update(margins_ltrb=(left, top, right, bottom),
                      bounds_offset=((left-right)/2, (top-bottom)/2))
    if visible and visible<image.width*image.height and max(image.size)<=64:
        # 从透明外圈四向填充，只列出未连到画布外部的全透明格。
        mask = ImageOps.expand(alpha,border=1,fill=0)
        ImageDraw.floodfill(mask,(0,0),255)
        holes = [(x,y) for y in range(image.height) for x in range(image.width)
                 if mask.getpixel((x+1,y+1))==0]
        result.update(enclosed_count=len(holes),enclosed_xy=holes[:16])
    if alpha.getextrema()==(255,255):
        for axis,step in [('x',(1,0)),('y',(0,1))]:
            delta = ImageChops.difference(gray,ImageChops.offset(gray,*step))
            seam = delta.crop((0,0,1,image.height) if axis=='x' else (0,0,image.width,1))
            result[axis] = dict(mean=ImageStat.Stat(delta).mean[0],seam=ImageStat.Stat(seam).mean[0])
    return result


def proof(image, tile=False):
    image = image.convert('RGBA')
    w,h = image.size
    if tile:
        sheet = Image.new('RGBA',(3*w,3*h))
        for x in range(3):
            for y in range(3):
                sheet.paste(image,(x*w,y*h))
    else:
        sheet = Image.new('RGBA',(4*w,h),'#282633')
        sheet.paste('#ede8dc',(0,0,w,h))
        alpha = image.getchannel('A')
        for i,layer in enumerate((image,image,ImageOps.grayscale(image),'white')):
            sheet.paste(layer,(i*w,0,(i+1)*w,h),alpha)
        sheet = sheet.convert('RGB')
    scale = max(1,min(8,2048//max(sheet.size)))
    return sheet.resize((sheet.width*scale,sheet.height*scale),Image.Resampling.NEAREST)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path,help='独立静态 PNG 文件，无配套 .png.mcmeta；输出 JSON 统计')
    parser.add_argument('--preview',type=Path,help='新建 PNG：浅底、深底、灰阶、剪影')
    parser.add_argument('--tile',action='store_true',help='预览改为九宫格平铺')
    args = parser.parse_args()
    if args.tile and not args.preview:
        parser.error('--tile 需要 --preview 指定新建的平铺预览 PNG 路径')
    with Image.open(args.source,formats=['PNG']) as image:
        if image.is_animated or Path(str(args.source)+'.mcmeta').exists():
            parser.error(f'{args.source} 含动画或附有 .mcmeta；请提取并核实单帧，再传入独立静态 PNG')
        print(json.dumps(study(image)))
        if args.preview:
            preview = proof(image,args.tile)
            with args.preview.open('xb') as out:
                preview.save(out,format='PNG')


if __name__=='__main__':
    main()
