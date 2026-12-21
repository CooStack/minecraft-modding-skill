"""测量静态单图方盒与矩形面的 UV 密度。默认按启用面等权比较 A/B，遮挡、动画和观感另行复核。"""

import argparse
import base64
from collections import Counter
from hashlib import sha256
from io import BytesIO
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
        raise ValueError('UV 坐标、跨度和画布尺寸须为有限数值')
    return values


def face_pixels(image,logical,uv):
    coords = [n*size/span for n,size,span in zip(uv,image.size*2,logical*2)]
    if any(not n.is_integer() for n in coords):
        raise ValueError('UV 边界未对齐实际像素，请按原始采样方式核对该面')
    u,v,r,s = map(int,coords)
    rect = min(u,r),min(v,s),max(u,r),max(v,s)
    if u==r or v==s:
        raise ValueError('UV 区域宽或高为 0 像素')
    crop = image.crop(rect)
    # 透明像素的隐藏 RGB 不参与颜色、行列或重复图案比较。
    alpha = crop.getchannel('A')
    transparent = alpha.histogram()[0]
    if transparent:
        crop.paste((0,0,0,0),mask=alpha.point(lambda a: 0 if a else 255))
    visible = crop.width*crop.height-transparent
    colors = len(crop.getcolors(crop.width*crop.height))-bool(transparent)
    data = crop.tobytes()
    stride = 4*crop.width
    rows = len({data[i:i+stride] for i in range(0,len(data),stride)})
    columns = len({crop.crop((i,0,i+1,crop.height)).tobytes() for i in range(crop.width)})
    if not visible:
        pattern = 'transparent'
    elif colors==1:
        pattern = 'masked' if transparent else 'solid'
    elif min(crop.size)==1:
        pattern = 'line'
    elif rows==1:
        pattern = 'vertical'
    elif columns==1:
        pattern = 'horizontal'
    else:
        pattern = 'varied'
    digest = sha256(f'{crop.width}x{crop.height}:'.encode()+data).hexdigest()
    return dict(rect=rect,visible=visible,transparent=transparent,colors=colors,rows=rows,
                columns=columns,pattern=pattern,sha256=digest)


def measure(model, texture, report=None):
    data = json.loads(model.read_bytes())
    geometry,geo,bb = read_geometry(model,data)
    if geo:
        desc = geometry['description']
        logical = desc['texture_width'],desc['texture_height']
    else:
        if data.get('overrides'):
            raise ValueError('模型含 overrides，请展开变体后逐个测量')
        logical = (16,16)
        if bb:
            logical = data['resolution']['width'],data['resolution']['height']
            if data.get('textures'):
                entry, = data['textures']
                if (entry.get('uv_width',logical[0]),entry.get('uv_height',logical[1]))!=logical:
                    raise ValueError('纹理 uv_width、uv_height 与工程 resolution 不一致，请按实际 UV 画布另测')
    if min(numbers(logical))<=0 or not all(float(n).is_integer() for n in logical):
        raise ValueError(f'逻辑 UV 画布宽高须为正整数，当前为 {logical}')
    embedded = texture is None
    if embedded:
        if not bb or not data.get('textures'):
            raise ValueError('须用 --texture 指定实际贴图')
        prefix,_,encoded = entry.get('source','').partition(',')
        if prefix!='data:image/png;base64' or not encoded:
            raise ValueError('无内嵌 PNG，请用 --texture 指定实际贴图')
        texture = BytesIO(base64.b64decode(encoded,validate=True))
    else:
        sidecar = Path(str(texture)+'.mcmeta')
        if sidecar.exists():
            metadata = json.loads(sidecar.read_bytes())
            if not isinstance(metadata,dict) or 'animation' in metadata:
                raise ValueError(f'{sidecar.name} 须为无 animation 字段的 JSON 对象；动画贴图按实际单帧尺寸另测')
    with Image.open(texture,formats=['PNG'] if embedded else None) as image:
        if getattr(image,'is_animated',False):
            raise ValueError('当前贴图包含多帧，请按实际绑定和单帧尺寸另测')
        image.load()
        pixels = image.size
        if report is not None:
            report.update(logical=logical,pixels=pixels)
            atlas = image.convert('RGBA')
    rig = Rig(geometry,geo=geo)
    if rig.notes:
        raise ValueError('; '.join(sorted(rig.notes)))
    samples, materials = [], set()
    for label,part in rig.parts.items():
        cube = source_cube(data,part)
        x,y,z = [2*h for h in part['half']]
        dims = dict(east=(z,y),west=(z,y),up=(x,z),down=(x,z),north=(x,y),south=(x,y))
        box = isinstance(cube.get('uv'),list) if geo else bb and cube.get('box_uv',data.get('meta',{}).get('box_uv'))
        faces = cube.get('uv') if geo else cube.get('faces')
        bb_box = bb and box
        if report is not None and bb and faces:
            # False 是未绑定，None 是禁用，索引 0 仍是有效绑定；缺字段不推断。
            refs = [face.get('texture',0) for face in faces.values() if face.get('texture',0) is not None]
            if refs and all(ref is False for ref in refs):
                report['gaps'].append(dict(part=label,name=cube.get('name'),path=part['path'],
                                           reason='方盒未绑定贴图，核对是否仅作映射；成品可见面须补查绑定'))
                continue
        if bb_box and faces and any('uv' in face for face in faces.values()):
            box = False
        if box:
            u,v = numbers(cube['uv'] if geo else cube.get('uv_offset',[0,0]))
            sizes = cube['size'] if geo else [b-a for a,b in zip(cube['from'],cube['to'])]
            if any(int(n)!=n for n in sizes):
                raise ValueError(f'{label} 使用盒式 UV 且边长含小数，请核对实际逐面展开')
            w,h,d = sizes
            if min(u,v)<0 or u+2*(w+d)>logical[0] or v+d+h>logical[1]:
                raise ValueError(f'{label} 盒式 UV 越出 {logical[0]}×{logical[1]} 逻辑画布')
            if geo or faces is None:
                # 隐式盒式 UV 会列出六个方向，零厚矩形仅有正反两面可量。
                faces = {key: {} for key, spans in dims.items() if min(spans)>0}
        if not faces:
            raise ValueError(f'{label} 缺少可测的面 UV，请核对实际展开')
        for key,face in faces.items():
            if bb and 'texture' in face and face['texture'] is None:
                continue
            if not geo:
                ref = face.get('texture',0) if bb_box else face['texture']
                if bb and (isinstance(ref,bool) or ref not in (0,'0') and not (data.get('textures') and ref==entry.get('uuid'))):
                    raise ValueError(f'{label}.{key} 的 texture 须指向单张贴图（索引 0 或该贴图的 UUID）')
                if not bb and (not isinstance(ref,str) or not ref):
                    raise ValueError(f'{label}.{key} 的 texture 须为非空纹理引用字符串')
                if not bb and isinstance(ref,str):
                    seen = set()
                    while ref.startswith('#') and ref[1:] in data.get('textures',{}):
                        if ref in seen:
                            raise ValueError(f'{label}.{key} 在 {ref} 处循环引用纹理，请核对 textures')
                        seen.add(ref)
                        ref = data['textures'][ref[1:]]
                materials.add(0 if bb else ref)
            a,b = dims[key]
            angle = face.get('uv_rotation' if geo else 'rotation',0)
            if isinstance(angle,bool) or angle not in (0,90,180,270) or min(a,b)<=0:
                raise ValueError(f'{label}.{key} 需有两条正边长，面旋转仅支持 0°、90°、180° 或 270°')
            if box:
                if angle:
                    raise ValueError(f'{label}.{key} 盒式 UV 含逐面旋转，请按实际逐面映射另测')
                du,dv = (d,h) if key in ('east','west') else (w,d) if key in ('up','down') else (w,h)
            elif not geo and not bb and 'uv' not in face:
                if cube.get('rotation',{}).get('rescale') or min(cube['from'])<0 or max(cube['to'])>16:
                    raise ValueError(f'{label}.{key} 使用 rescale 或超出 0–16 模型单位，须先核对隐式 UV 的实际展开')
                du,dv = a,b
            else:
                if geo:
                    u,v = numbers(face['uv'])
                    du,dv = numbers(face['uv_size'])
                else:
                    u,v,r,s = numbers(face['uv'])
                    du,dv = r-u,s-v
                if not (0<=u<=logical[0] and 0<=u+du<=logical[0] and 0<=v<=logical[1] and 0<=v+dv<=logical[1]):
                    raise ValueError(f'{label}.{key} 的 UV 越出 {logical[0]}×{logical[1]} 逻辑画布')
            if angle%180:
                a,b = b,a
            samples.append((abs(du)*pixels[0]/logical[0]/a,abs(dv)*pixels[1]/logical[1]/b))
            if report is not None:
                row = dict(part=label,name=cube.get('name'),path=part['path'],face=key,rotation=angle,
                           surface_uv=(a,b),density=samples[-1],reverse_uv=(du<0,dv<0))
                try:
                    if box or 'uv' not in face or (geo and part['mirror']):
                        raise ValueError('逐面像素统计需核实镜像方向和实际展开的 UV 边界')
                    row['uv'] = [u,v,u+du,v+dv] if geo else face['uv']
                    row.update(face_pixels(atlas,logical,row['uv']))
                    report['faces'].append(row)
                except ValueError as exc:
                    report['gaps'].append(dict(row,reason=str(exc)))
    if len(materials)>1 or not samples or any(not math.isfinite(n) or n<=0 for row in samples for n in row):
        raise ValueError('单图测量要求启用面引用同一材质、至少有一个有效面且各面 U/V 密度均为正的有限数值')
    return logical,pixels,samples


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('a',type=Path,help='待测模型或对照组 A（Java JSON、Geo JSON 或 Blockbench 工程）')
    parser.add_argument('b',type=Path,nargs='?',help='仅 A/B 比较时传入的模型 B')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--faces',action='store_true',help='单模型逐面 JSON，按图集行列统计；有覆盖缺口时退出 2')
    mode.add_argument('--expect-x',type=int,help='每 16 模型单位的目标纹素数（正整数）；任一启用面任一轴不符退出 1，无法测量退出 2')
    parser.add_argument('--texture',type=Path,help='单模型实际贴图，省略时读取工程内嵌 PNG')
    parser.add_argument('--texture-a',type=Path,help='A/B 比较必填，模型 A 实际使用的静态贴图')
    parser.add_argument('--texture-b',type=Path,help='A/B 比较必填，模型 B 实际使用的静态贴图')
    args = parser.parse_args()
    errors = (ValueError,TypeError,KeyError,AttributeError,IndexError,OverflowError,OSError,Image.DecompressionBombError)

    def reason(exc):
        return f'缺少必需字段或引用：{exc}' if isinstance(exc, KeyError) else str(exc)

    if args.expect_x is not None:
        if args.expect_x <= 0 or args.b or args.texture_a or args.texture_b:
            parser.error('--expect-x 需要正整数、一个模型及可选 --texture')
        try:
            _,_,samples = measure(args.a,args.texture)
        except errors as exc:
            parser.error(f'无法测量：{reason(exc)}')
        wrong = Counter((u*16,v*16) for u,v in samples if any(
            not math.isclose(n*16,args.expect_x,rel_tol=1e-9) for n in (u,v)))
        print(f'目标 {args.expect_x}x，检测 {len(samples)} 面，不符 {wrong.total()} 面')
        for (u,v),count in wrong.most_common(5):
            print(f'U={u:.12g}x V={v:.12g}x：{count} 面')
        return int(bool(wrong))
    if args.faces:
        if args.b or args.texture_a or args.texture_b:
            parser.error('--faces 只接受一个模型及可选 --texture')
        report = dict(faces=[],gaps=[])
        try:
            measure(args.a,args.texture,report)
        except errors as exc:
            report['faces'].clear()
            report['gaps'].append(dict(reason=reason(exc)))
        counts = Counter(row['sha256'] for row in report['faces'])
        for row in report['faces']:
            row['repeats'] = counts[row['sha256']]
        print(json.dumps(report,ensure_ascii=False,allow_nan=False))
        return 2 if report['gaps'] else 0
    if not (args.b and args.texture_a and args.texture_b) or args.texture:
        parser.error('A/B 需要两个模型及 --texture-a 和 --texture-b；单模型请用 --faces 或 --expect-x，可配 --texture')
    medians, groups = [], []
    for label,path,image in [('A',args.a,args.texture_a),('B',args.b,args.texture_b)]:
        try:
            logical,pixels,rows = measure(path,image)
        except errors as exc:
            parser.error(f'{label} 无法比较：{reason(exc)}')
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
        print('以下对照条件不同，请对齐后重测：',*mismatch)
        return 1
    print('逻辑画布、位图尺寸和启用面的 U/V 联合密度分布一致；另查对应部位的密度和显示比例')
    return 0


if __name__=='__main__':
    raise SystemExit(main())
