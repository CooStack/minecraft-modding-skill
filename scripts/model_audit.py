"""检查 GeckoLib 4 导出方盒的重面和单片段运动风险，数值仅用于定位。"""

import argparse
from collections import Counter
import json
import math
from pathlib import Path

try:
    import numpy as np
    from shapely.geometry import Polygon
except ImportError as exc:
    raise SystemExit(f'未检查模型，缺少 {exc.name}，需要 NumPy 和 Shapely') from exc

if __package__:
    from .mc1211_build_kb import sha256
else:
    from mc1211_build_kb import sha256


def vector(value):
    v = np.asarray(value)
    if v.shape != (3,) or v.dtype.kind not in 'iuf' or any(isinstance(n,bool) for n in value) or not np.isfinite(v).all():
        raise ValueError(f'需要三个有限数值，表达式或特殊轨道需人工复核 {str(value)[:100]}')
    return v.astype(float)


def around(pivot, degrees):
    # GeckoLib 4.8.4 先镜像 X，作 ZYX 旋转，再镜像回导出坐标系，保留文件中的面坐标。
    rad = np.radians(degrees * [-1, 1, -1])
    x, y, z = np.cos(rad)
    a, b, c = np.sin(rad)
    axes = np.array([[z*y, z*b*a-c*x, z*b*x+c*a], [c*y, c*b*a+z*x, c*b*x-z*a], [-b, y*a, y*x]])
    return axes, pivot - axes @ pivot


def face_alpha(cube, atlas, face):
    uv = cube.get('uv')
    if isinstance(uv, dict) and face not in uv:
        return 'absent'
    if atlas is None or uv is None or cube.get('mirror'):
        return 'unknown'
    if isinstance(uv, dict):
        u, v = uv[face]['uv']
        w, h = uv[face]['uv_size']
    else:
        u, v = uv
        x, y, z = np.floor(cube['size'])
        du, dv, w, h = {'east': (0, z, z, y), 'west': (x+z, z, z, y),
                        'up': (z, 0, x, z), 'down': (z+x, 0, x, z),
                        'north': (z, z, x, y), 'south': (2*z+x, z, x, y)}[face]
        u, v = u+du, v+dv
    left, right = sorted((u, u+w))
    top, bottom = sorted((v, v+h))
    if not (0 <= left < right <= atlas.width and 0 <= top < bottom <= atlas.height):
        return 'unknown'
    low, high = atlas.crop((math.floor(left), math.floor(top), math.ceil(right), math.ceil(bottom))).getextrema()
    return 'opaque' if low == 255 else 'mixed' if high else 'transparent'


class Rig:
    def __init__(self, geometry, atlas=None):
        self.name = geometry['description']['identifier']
        self.bones = {}
        self.notes = set()
        self.names, self.owners, self.alpha = [], [], []
        self.parts = {}
        centers, axes, halves = [], [], []
        remaining = list(geometry['bones'])
        while remaining:
            bone = next((b for b in remaining if b.get('parent') is None or b['parent'] in self.bones), None)
            if bone is None:
                raise ValueError('父骨骼缺失或循环')
            remaining.remove(bone)
            name = bone['name']
            if not isinstance(name,str) or not name or name in self.bones:
                raise ValueError(f'空骨名或重名 {name}')
            self.bones[name] = (bone.get('parent'), vector(bone.get('pivot', [0]*3)),
                                vector(bone.get('rotation', [0]*3)))
            if any(bone.get(k) for k in ('poly_mesh', 'texture_meshes', 'neverRender', 'bind_pose_rotation')):
                self.notes.add(f'{name} 含非方盒、显隐或绑定姿态，需复核')
            for index, cube in enumerate(bone.get('cubes', []), 1):
                label = f'{name}#{index}'
                size = vector(cube['size'])
                half = size/2 + float(cube.get('inflate', bone.get('inflate', 0)))
                if not np.isfinite(half).all() or (size < 0).any() or (half < 0).any():
                    raise ValueError(f'{label} 尺寸或膨胀量无效')
                if not half.all():
                    self.notes.add(f'{label} 零厚度面未覆盖')
                    continue
                rot, offset = around(vector(cube.get('pivot', [0]*3)), vector(cube.get('rotation', [0]*3)))
                centers.append(rot @ (vector(cube['origin']) + size/2) + offset)
                axes.append(rot)
                halves.append(half)
                self.names.append(label)
                self.owners.append(name)
                mirror = cube.get('mirror',bone.get('mirror',False))
                surface = dict(cube,mirror=mirror)
                self.alpha.append([face_alpha(surface, atlas, f) for f in ('east','west','down','up','north','south')])
                self.parts[label] = dict(uv=cube.get('uv'),mirror=mirror,half=half.tolist())
        if not centers:
            raise ValueError('没有可检查的方盒')
        self.centers, self.axes, self.half = map(np.array, (centers, axes, halves))
        self.i, self.j = np.triu_indices(len(centers), 1)
        self.rest = self.pose({})
        for label,center,axes in zip(self.names,*self.rest):
            self.parts[label].update(center=center.tolist(),axes=axes.tolist())

    def pose(self, tracks, time=0):
        world = {None: (np.eye(3), np.zeros(3))}
        for name, (parent, pivot, initial) in self.bones.items():
            values = {}
            for key, (times, components) in tracks.get(name, {}).items():
                values[key] = np.array([np.interp(time, times, xyz) for xyz in components])
            local, shift = around(pivot, initial + values.get('rotation', 0))
            axes, offset = world[parent]
            world[name] = axes @ local, offset + axes @ (shift + values.get('position', 0))
        matrices, offsets = map(np.array, zip(*(world[n] for n in self.owners)))
        return offsets + np.einsum('ijk,ik->ij', matrices, self.centers), matrices @ self.axes

    def nearby(self, pose, gap=0):
        centers, axes = pose
        extent = np.einsum('ijk,ik->ij', abs(axes), self.half)
        low, high = centers-extent, centers+extent+gap
        i, j = self.i, self.j
        keep = np.ones(len(i), dtype=bool)
        for l, h in zip(low.T, high.T):
            keep &= (l[i] <= h[j]) & (l[j] <= h[i])
        return i[keep], j[keep]

    def faces(self, near):
        centers, axes = self.rest
        signs = np.array([[-1,-1], [1,-1], [1,1], [-1,1]])
        normals = (axes.transpose(0,2,1)[:,:,None,:] * np.array([-1,1])[:,None]).reshape(-1,6,3)
        points = centers[:,None,:] + normals * self.half.repeat(2, axis=1)[:,:,None]
        for i, j in zip(*self.nearby(self.rest, near)):
            dots = normals[i] @ normals[j].T
            for f, g in zip(*np.where(abs(dots) > 1-1e-10)):
                normal, start = normals[i,f], points[i,f]
                delta = points[j,g]-start
                distance = abs(normal @ delta)
                if distance > near+1e-8:
                    continue
                def tangents(k, face):
                    return np.delete(axes[k]*self.half[k], face//2, axis=1)
                basis = np.delete(axes[i], f//2, axis=1)
                a = signs @ tangents(i,f).T @ basis
                b = (delta + signs @ tangents(j,g).T) @ basis
                common = Polygon(a).intersection(Polygon(b))
                if common.area <= 1e-8:
                    continue
                corners = start + np.asarray(common.exterior.coords)[:-1] @ basis.T
                # 凸盒包含交叠多边形的全部顶点和外侧微移点，才标记为确定的几何包覆。
                planes = np.vstack([corners, corners+normal*(normal@delta), corners+normal*(distance+1e-6)])
                rel = planes[:,None,:] - centers
                inside = (abs(np.einsum('pki,kij->pkj', rel, axes)) < self.half-1e-8).all(axis=(0,2))
                inside[[i,j]] = False
                cover = [self.names[k] for k in np.flatnonzero(inside) if set(self.alpha[k]) == {'opaque'}]
                alpha = [self.alpha[i][f], self.alpha[j][g]]
                if dots[f,g] < 0:
                    kind = 'opposed'
                elif {'transparent','absent'}.intersection(alpha):
                    kind = 'transparent'
                elif cover:
                    kind = 'enclosed'
                else:
                    kind = 'near' if distance > 1e-8 else 'coplanar'
                yield dict(kind=kind, pair=[self.names[i],self.names[j]],
                           faces=['-X +X -Y +Y -Z +Z'.split()[q] for q in (f,g)], normal=normal.round(8).tolist(),
                           gap=round(distance,8), area=round(common.area,8), polygon=corners.round(7).tolist(),
                           alpha=alpha, cover=cover)

    def intersections(self, pose):
        centers, axes = pose
        i, j = self.nearby(pose)
        moving = np.array(self.owners)
        keep = moving[i] != moving[j]
        i, j = i[keep], j[keep]
        if not len(i):
            return {}
        u, v = axes[i].transpose(0,2,1), axes[j].transpose(0,2,1)
        delta = centers[i]-centers[j]
        # 分离轴包含六个面法线和九个叉积。平行边的零向量不参与最小值。
        cross = np.cross(u[:,:,None], v[:,None]).reshape(-1,9,3)
        length = np.linalg.norm(cross, axis=2)
        directions = np.concatenate((u, v, cross/np.maximum(length[:,:,None], 1e-10)), axis=1)
        def radii(k):
            return np.einsum('ijk,ik->ij', abs(directions @ axes[k]), self.half[k])
        distances = abs(np.einsum('ijk,ik->ij', directions, delta))
        overlap = radii(i) + radii(j) - distances
        overlap[:,6:][length < 1e-10] = np.inf
        margin = overlap.min(axis=1)
        into_i = (self.half[i]-distances[:,:3]).min(axis=1)
        into_j = (self.half[j]-distances[:,3:6]).min(axis=1)
        return {(int(i[n]),int(j[n])): (float(margin[n]),float(into_j[n]),float(into_i[n]))
                for n in np.flatnonzero(margin > 1e-8)}


def schedule(rig, animation, fps, hits):
    end = float(animation['animation_length'])
    if not 0 < end <= 1000 or any(not 0 <= t <= end for t in hits):
        raise ValueError('无效时长或命中时刻')
    keys, fast, tracks = set(), set(), {}
    for bone, channels in animation['bones'].items():
        if bone not in rig.bones:
            raise ValueError(f'未知骨骼 {bone}')
        tracks[bone] = {}
        for key, values in channels.items():
            if key not in ('position', 'rotation'):
                raise ValueError(f'{bone} 未覆盖 {key}')
            if isinstance(values, list) or 'vector' in values:
                values = {'0':values}
            pairs = []
            for t, frame in values.items():
                if isinstance(frame, dict):
                    if frame.get('easing','linear') != 'linear' or set(frame)-{'vector','easing','easingArgs'}:
                        raise ValueError(f'{bone} {t} 未覆盖插值 {frame.get("easing",frame.get("lerp_mode"))}')
                    frame = frame['vector']
                pairs.append((float(t),vector(frame)))
            pairs.sort(key=lambda entry:entry[0])
            if not pairs or pairs[0][0] != 0:
                raise ValueError(f'{bone} {key} 缺起点')
            for (a, start), (b, stop) in zip(pairs, pairs[1:]):
                if not a < b <= end:
                    raise ValueError(f'{bone} {key} 时间重复或越界')
                # 每个区间至少一次内部采样，按角度或位移继续细分，防止高速掠过。
                steps = max(2, math.ceil(max(abs(stop-start)) / (5 if key=='rotation' else 1)))
                if steps > 10000:
                    raise ValueError('轨道变化过大，需分段核对')
                fast.update(a+(b-a)*n/steps for n in range(1,steps))
            times, vectors = zip(*pairs)
            keys.update(times)
            tracks[bone][key] = (times,np.array(vectors).T)
    base = {i/fps for i in range(math.ceil(end*fps))} | {end}
    def rounded(times):
        return {round(t,9) for t in times}
    render = rounded(base | keys | set(hits))
    samples = sorted(render | rounded(fast))
    return tracks, samples, sorted(render), sorted(rounded(keys))


def scan_clip(rig, animation, fps, hits, rest):
    tracks, times, frames, keys = schedule(rig, animation, fps, hits)
    events, active = [], {}
    for t in times:
        current = {}
        for pair, (margin, forward, reverse) in rig.intersections(rig.pose(tracks,t)).items():
            old = rest.get(pair,(0,0,0))
            for k, depth in enumerate((margin, forward, reverse)):
                if depth <= max(old[k],0)+1e-7:
                    continue
                i,j = pair if k != 2 else pair[::-1]
                owner, other = rig.owners[i], rig.owners[j]
                event = active.get((pair,k))
                if event is None:
                    event = dict(pair=[rig.names[i],rig.names[j]], kind='center' if k else 'obb',
                                 joint=rig.bones[owner][0]==other or rig.bones[other][0]==owner,
                                 rest=round(max(old[k],0),6), start=t, peak=t, depth=0)
                    events.append(event)
                event['end'] = t
                if round(depth,6) > event['depth']:
                    event.update(peak=t, depth=round(depth,6))
                current[pair,k] = event
        active = current
    events.sort(key=lambda r:(r['kind']!='center',r['rest']>0,r['joint'],-r['depth']))
    # 将逐轴插值所需的轨道随报告交给离屏预览，避免编辑器插件改写中间姿态。
    curves = {name:{key:list(zip(t,v.T.tolist())) for key,(t,v) in channels.items()}
              for name,channels in tracks.items() if channels}
    return dict(loop=animation.get('loop') is True, samples=times, frames=frames, keys=keys, hits=hits,
                curves=curves, risks=events)


def run(args):
    source = json.loads(args.geo.read_bytes())['minecraft:geometry']
    if len(source)!=1:
        raise ValueError('请提供单一几何体')
    geometry = source[0]
    atlas = None
    if args.texture:
        from PIL import Image
        with Image.open(args.texture) as image:
            atlas = image.convert('RGBA').getchannel('A')
        if atlas.size != tuple(geometry['description']['texture_'+d] for d in ('width','height')):
            raise ValueError('贴图与 UV 画布像素尺寸不一致')
    rig = Rig(geometry,atlas)
    results = sorted(rig.faces(args.near),key=lambda f:-f['area'])
    report = dict(model=rig.name, parts=rig.parts, sha256={k:sha256(v) for k,v in vars(args).items() if k in ('geo','texture','animations') and v},
                  near=args.near, fps=args.fps, faces=results, clips={}, skipped={}, notes=sorted(rig.notes),
                  manual=['可见性及闪烁','局部透明、镜像或多个物体遮挡','控制器混合、运行时代码、帧间漏检'])
    if args.animations:
        clips = json.loads(args.animations.read_bytes())['animations']
        if not isinstance(clips,dict) or not clips or args.clip and args.clip not in clips:
            raise ValueError('动画为空或找不到片段')
        rest = rig.intersections(rig.rest)
        for name, animation in clips.items():
            if args.clip and args.clip != name:
                continue
            try:
                report['clips'][name] = scan_clip(rig, animation, args.fps, args.hit, rest)
            except (KeyError,TypeError,ValueError,AttributeError,OverflowError,IndexError) as exc:
                report['skipped'][name] = str(exc)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('geo', type=Path)
    parser.add_argument('--texture', type=Path)
    parser.add_argument('--animations', type=Path)
    parser.add_argument('--clip')
    parser.add_argument('--hit', type=float, action='append', default=[], help='秒，指定单一片段')
    parser.add_argument('--fps', type=int, default=20)
    parser.add_argument('--near', type=float, default=0.01, help='近共面距离，模型单位')
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    if not 1 <= args.fps <= 240 or not 0 <= args.near < math.inf:
        parser.error('检查 fps 或近共面距离')
    if args.hit and not args.clip or args.clip and not args.animations:
        parser.error('--hit 需要 --clip 和 --animations')
    try:
        report = run(args)
        with args.out.open('x',encoding='utf8') as out:
            json.dump(report,out,ensure_ascii=False,allow_nan=False)
    except (ValueError,KeyError,TypeError,AttributeError,OverflowError,OSError,ImportError,IndexError) as exc:
        parser.error(f'检查未完成 {exc}')
    print(report['model'], dict(Counter(r['kind'] for r in report['faces'])), 'clips',len(report['clips']),
          'skipped', len(report['skipped']), 'notes',len(report['notes']), '→',args.out)
    for kind in ('coplanar','near'):
        for r in [f for f in report['faces'] if f['kind']==kind][:3]:
            print(kind,*r['pair'],*r['faces'],'area',r['area'],'gap',r['gap'])
    top = [(name,c['risks']) for name,c in report['clips'].items() if c['risks']]
    top.sort(key=lambda item:(item[1][0]['kind']!='center',item[1][0]['joint'],-item[1][0]['depth']))
    for name, risks in top[:5]:
        r = risks[0]
        print(name,len(risks),r['kind'],*r['pair'],r['start'],r['peak'],r['end'],'depth',r['depth'])
    if len(top)>5:
        print('其余有候选的片段见报告',len(top)-5)
    for name, reason in list(report['skipped'].items())[:3]:
        print('未覆盖',name,reason)
    print('需复核',*report['manual'])
    return int(bool(report['skipped'] or report['notes']))


if __name__ == '__main__':
    raise SystemExit(main())
