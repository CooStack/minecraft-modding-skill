"""静态单图方盒 A/B：各启用面等权，不判断遮挡、透明度、动画、显示缩放或贴图内容。"""

import argparse
from collections import Counter
import json
import math
from pathlib import Path
from statistics import median

from PIL import Image

if __package__:
    from .model_audit import Rig, read_geometry, source_cube
else:
    from model_audit import Rig, read_geometry, source_cube


def numbers(values):
    if not all(type(n) in (int,float) and math.isfinite(n) for n in values):
        raise ValueError('需要有限数值')
    return values


def measure(model, texture):
    data = json.loads(model.read_bytes())
    geometry,geo,bb = read_geometry(model,data)
    if geo:
        desc = geometry['description']
        logical = desc['texture_width'],desc['texture_height']
    else:
        if data.get('overrides'):
            raise ValueError('须先展开变体')
        logical = (16,16)
        if bb:
            logical = data['resolution']['width'],data['resolution']['height']
            if data.get('textures'):
                entry, = data['textures']
                if (entry.get('uv_width',logical[0]),entry.get('uv_height',logical[1]))!=logical:
                    raise ValueError('分纹理 UV 画布不一致')
    if min(numbers(logical))<=0 or not all(float(n).is_integer() for n in logical):
        raise ValueError('无效 UV 画布')
    with Image.open(texture) as image:
        if getattr(image,'is_animated',False) or Path(str(texture)+'.mcmeta').exists():
            raise ValueError('请提供单帧静态贴图')
        image.load()
        pixels = image.size
    rig = Rig(geometry,geo=geo)
    if rig.notes:
        raise ValueError('; '.join(sorted(rig.notes)))
    samples, materials = [], set()
    for part in rig.parts.values():
        cube = source_cube(data,part)
        x,y,z = [2*h for h in part['half']]
        dims = dict(east=(z,y),west=(z,y),up=(x,z),down=(x,z),north=(x,y),south=(x,y))
        box = isinstance(cube.get('uv'),list) if geo else bb and cube.get('box_uv',data.get('meta',{}).get('box_uv'))
        faces = cube.get('uv') if geo else cube.get('faces')
        if box:
            u,v = numbers(cube['uv'] if geo else cube['uv_offset'])
            sizes = cube['size'] if geo else [b-a for a,b in zip(cube['from'],cube['to'])]
            if any(int(n)!=n for n in sizes):
                raise ValueError('小数盒式 UV 请展开成逐面 UV')
            w,h,d = sizes
            if min(u,v)<0 or u+2*(w+d)>logical[0] or v+d+h>logical[1]:
                raise ValueError('盒式 UV 越界')
            faces = dict.fromkeys(dims,{}) if geo or faces is None else faces
        if not faces:
            raise ValueError('缺失面 UV')
        for key,face in faces.items():
            if bb and 'texture' in face and face['texture'] is None:
                continue
            if not geo:
                ref = face.get('texture',0) if bb and box else face['texture']
                if bb and ref not in (0,'0') and not (data.get('textures') and ref==entry.get('uuid')):
                    raise ValueError('未知贴图索引')
                if not bb and (not isinstance(ref,str) or not ref):
                    raise ValueError('未知纹理引用')
                if not bb and isinstance(ref,str):
                    seen = set()
                    while ref.startswith('#') and ref[1:] in data.get('textures',{}):
                        if ref in seen:
                            raise ValueError('纹理引用循环')
                        seen.add(ref)
                        ref = data['textures'][ref[1:]]
                materials.add(ref)
            a,b = dims[key]
            angle = face.get('uv_rotation' if geo else 'rotation',0)
            if angle not in (0,90,180,270) or min(a,b)<=0:
                raise ValueError('无效面旋转或退化面')
            if box:
                if angle:
                    raise ValueError('盒式 UV 含逐面旋转')
                du,dv = (d,h) if key in ('east','west') else (w,d) if key in ('up','down') else (w,h)
            elif not geo and not bb and 'uv' not in face:
                if cube.get('rotation',{}).get('rescale') or min(cube['from'])<0 or max(cube['to'])>16:
                    raise ValueError('须展开隐式 UV')
                du,dv = a,b
            else:
                if geo:
                    u,v = numbers(face['uv'])
                    du,dv = numbers(face['uv_size'])
                else:
                    u,v,r,s = numbers(face['uv'])
                    du,dv = r-u,s-v
                if not (0<=u<=logical[0] and 0<=u+du<=logical[0] and 0<=v<=logical[1] and 0<=v+dv<=logical[1]):
                    raise ValueError('面 UV 越界')
            if angle%180:
                a,b = b,a
            samples.append((abs(du)*pixels[0]/logical[0]/a,abs(dv)*pixels[1]/logical[1]/b))
    if len(materials)>1 or not samples or any(not math.isfinite(n) or n<=0 for row in samples for n in row):
        raise ValueError('非单图、无有效面或 UV 退化')
    return logical,pixels,samples


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('a','b'):
        parser.add_argument(key,type=Path)
        parser.add_argument('--texture-'+key,type=Path,required=True)
    args = parser.parse_args()
    medians, groups = [], []
    for label,path,image in [('A',args.a,args.texture_a),('B',args.b,args.texture_b)]:
        try:
            logical,pixels,rows = measure(path,image)
        except (ValueError,TypeError,KeyError,AttributeError,IndexError,OverflowError,OSError) as exc:
            parser.error(f'{label} 无法比较：{exc}')
        axes = list(zip(*rows))
        groups.append((logical,pixels,Counter(tuple(round(n,10) for n in row) for row in rows)))
        medians.append(list(map(median,axes)))
        summary = ' '.join(f'{axis}={min(v):.5g}/{median(v):.5g}/{max(v):.5g}' for axis,v in zip('UV',axes))
        print(f'{label} UV={logical[0]}x{logical[1]} px={pixels[0]}x{pixels[1]} faces={len(rows)} {summary}')
    print('面密度 min/median/max (texel/模型单位)；B/A 中位比',
          *(f'{axis}={b/a:.5g}' for axis,a,b in zip('UV',*medians)))
    (la,pa,a),(lb,pb,b) = groups
    na,nb = a.total(),b.total()
    mismatch = [name for name,different in [('逻辑画布',la!=lb),('实际像素',pa!=pb),
                ('U/V 联合分布',any(a[k]*nb!=b[k]*na for k in a.keys()|b.keys()))] if different]
    if mismatch:
        print('可量化但不可控对照：',*mismatch)
        return 1
    print('画布、像素和面密度分布一致；不证明其他变量一致')
    return 0


if __name__=='__main__':
    raise SystemExit(main())
