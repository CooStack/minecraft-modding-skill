"""检查 Java、Blockbench 和 Geo 的方盒与矩形面。重面、近面或覆盖缺口会阻断验收，画面另行复核。"""

import argparse
from bisect import bisect_right
from collections import Counter
import json
import math
from pathlib import Path

try:
    import numpy as np
    from shapely.geometry import Polygon
except ImportError as exc:
    raise SystemExit(f'模型检查需要 NumPy 和 Shapely，当前 Python 环境缺少 {exc.name}') from exc

if __package__:
    from .mc1211_build_kb import sha256
else:
    from mc1211_build_kb import sha256


SURFACE_RISKS = ('coplanar','near')
SIDES = ('-X','+X','-Y','+Y','-Z','+Z')
MIN_NEAR = 0.01
MANUAL_CHECKS = ('逐处确认相交部件是否外露，另查闪烁','局部透明、镜像或多个物体遮挡','控制器混合、运行时代码、帧间漏检')


def vector(value):
    v = np.asarray(value)
    if v.shape != (3,) or v.dtype.kind not in 'iuf' or any(isinstance(n,bool) for n in value) or not np.isfinite(v).all():
        raise ValueError(f'向量 [x, y, z] 需要三个有限数值，收到 {str(value)[:100]}；表达式或特殊轨道需人工复核')
    return v.astype(float)


def around(pivot, degrees, geo=True):
    # GeckoLib 4.8.4 先镜像 X，作 ZYX 旋转，再镜像回导出坐标系，保留文件中的面坐标。
    rad = np.radians(degrees * [-1, 1, -1] if geo else degrees)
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


def face_states(cube, atlas, half, geo, mirror):
    # 只裁剪切向两轴都有长度的面，薄片保留原厚度和正反朝向。
    flat = not half.all()
    surface = dict(cube,mirror=mirror)
    x = ('east','west') if geo else ('west','east')
    alpha = [face_alpha(surface,atlas,f) if not flat or half[k//2]==0 else 'absent'
             for k,f in enumerate((*x,'down','up','north','south'))]
    if geo and mirror and isinstance(cube.get('uv'),dict):
        # GeckoLib 的 verticesForQuad 对镜像逐面 UV 交换东西、上下顶点。
        # 只有骨级 mirror 时各版本的继承行为不同，缺一面的轴保留两侧待查。
        for k in (0,2):
            if alpha[k]!=alpha[k+1]:
                alpha[k:k+2] = alpha[k:k+2][::-1] if 'mirror' in cube else ['unknown','unknown']
    if all(a=='absent' for a in alpha):
        return None
    # Geo 实体保留缺面诊断；薄片与编辑器禁用面跳过缺面候选。封闭包覆要求六面全不透明。
    if flat or not geo:
        return [None if a=='absent' else a for a in alpha]
    return alpha


def element_geometry(data, name, bb):
    notes = set()
    if data.get('loader') or data.get('neoforge:loader'):
        notes.add('自定义加载器的最终几何未展开')
        elements = data.get('elements', [])
    else:
        elements = data['elements']
    bones = [dict(name='root', cubes=[])]
    owners = {}
    groups = {g['uuid']:g for g in data.get('groups', [])} if bb else {}

    def visit(nodes, parent):
        for node in nodes:
            if isinstance(node, str):
                if node in owners:
                    raise ValueError(f'重复的元素引用 {node}')
                owners[node] = parent
                continue
            group = groups.get(node.get('uuid'), {}) | node
            if not group.get('export', True) or group.get('scale', [1]*3) != [1]*3:
                raise ValueError(f"组 {group.get('name', group.get('uuid'))} 未导出或含缩放，需核对展开后的导出几何")
            bone = dict(name=f"{group.get('name','group')}@{len(bones)}", parent=parent['name'],
                        locked=parent.get('locked') or group.get('locked'),
                        pivot=group.get('origin',[0]*3), rotation=group.get('rotation',[0]*3), cubes=[])
            bones.append(bone)
            visit(node['children'], bone)

    if bb:
        visit(data.get('outliner', []), bones[0])
    for index, element in enumerate(elements, 1):
        owner = owners.pop(element['uuid']) if bb and data.get('outliner') else bones[0]
        if element.get('type','cube') != 'cube' or not element.get('export',True):
            notes.add(f"/elements/{index-1} {element.get('type','cube')} 非方盒或未导出")
            continue
        start, end = vector(element['from']), vector(element['to'])
        pivot = vector(element.get('origin',[0]*3))
        angles = np.zeros(3)
        if bb:
            angles = vector(element.get('rotation',[0]*3))
            rescale = element.get('rescale',False)
        else:
            rotation = element.get('rotation',{})
            rescale = rotation.get('rescale',False)
            if rotation:
                pivot = vector(rotation['origin'])
                if set(rotation)-{'origin','axis','angle','rescale'}:
                    raise ValueError(f'/elements/{index-1}/rotation 含未覆盖字段，扫描器仅解析 origin、axis、angle 和 rescale')
                angles[('x','y','z').index(rotation['axis'])] = float(rotation['angle'])
        inflate = float(element.get('inflate',0)) if bb else 0
        start, end = start-inflate, end+inflate
        if rescale and angles.any():
            if np.count_nonzero(angles)!=1 or abs(angles).max() not in (22.5,45):
                raise ValueError(f'/elements/{index-1} 的 rescale 非零旋转仅覆盖单轴 ±22.5°、±45°，其他角度需另查实际几何')
            scale = np.where(angles==0, 1/math.cos(math.radians(abs(angles).max())), 1)
            start, end = (pivot+(p-pivot)*scale for p in (start,end))
        faces = element.get('faces')
        if faces is None and bb and element.get('box_uv',data.get('meta',{}).get('box_uv')):
            enabled = None
        else:
            enabled = {key:{} for key,face in faces.items() if not bb or face.get('texture',False) is not None}
            if not enabled or set(enabled)-set('west east down up north south'.split()):
                raise ValueError(f'/elements/{index-1}/faces 至少需启用一面，方向名限 west、east、down、up、north、south')
        owner['cubes'].append(dict(origin=start,size=end-start,pivot=pivot,rotation=angles,uv=enabled,
                                   element=index, name=element.get('name')))
    if owners:
        raise ValueError(f'outliner 引用了 elements 中缺失的元素：{next(iter(owners))}')
    return dict(description=dict(identifier=name),bones=bones,notes=notes)


def eased(u, easing):
    if easing=='linear':
        return u
    def base(x):
        if easing.endswith('sine'):
            return 1-math.cos(x*math.pi/2)
        return x*x if easing.endswith('quad') else x*x*x
    if easing.startswith('easeinout'):
        return base(2*u)/2 if u<0.5 else 1-base(2*(1-u))/2
    return 1-base(1-u) if easing.startswith('easeout') else base(u)


class Rig:
    def __init__(self, geometry, atlas=None, geo=True):
        self.geo = geo
        self.name = geometry['description']['identifier']
        self.bones = {}
        self.notes = set() if geo else set(geometry.get('notes', ()))
        self.names, self.owners, self.alpha = [], [], []
        self.parts = {}
        centers, axes, halves = [], [], []
        remaining = list(geometry['bones'])
        bone_ids = {id(b):i for i,b in enumerate(remaining)}
        while remaining:
            bone = next((b for b in remaining if b.get('parent') is None or b['parent'] in self.bones), None)
            if bone is None:
                raise ValueError(f"父骨骼缺失或循环，请沿 {remaining[0].get('name')} 的 parent 链核对骨骼名")
            remaining.remove(bone)
            name = bone['name']
            if not isinstance(name,str) or not name or name in self.bones:
                raise ValueError(f'bones[{bone_ids[id(bone)]}].name={name!r}，骨名须为非空且唯一的字符串')
            self.bones[name] = (bone.get('parent'), vector(bone.get('pivot', [0]*3)),
                                vector(bone.get('rotation', [0]*3)))
            for key in ('poly_mesh', 'texture_meshes', 'neverRender', 'bind_pose_rotation'):
                if bone.get(key) or (key=='poly_mesh' and bone.get(key) is not None):
                    self.notes.add(f'{name} /minecraft:geometry/0/bones/{bone_ids[id(bone)]}/{key}')
            for index, cube in enumerate(bone.get('cubes', []), 1):
                label = f'{name}#{index}'
                size = vector(cube['size'])
                inflate = cube.get('inflate', bone.get('inflate', 0))
                if type(inflate) not in (int,float):
                    raise ValueError(f'{label} 的膨胀量 inflate 须为数值（模型单位）')
                half = size/2 + float(inflate)
                if not np.isfinite(half).all() or (size < 0).any() or (half < 0).any():
                    raise ValueError(f'{label} 的 size 和膨胀后尺寸 size + 2 × inflate 各轴须为有限非负值（模型单位）')
                if np.count_nonzero(half) < 2:
                    self.notes.add(f'{label} 退化为线或点，无有效矩形')
                    continue
                mirror = cube.get('mirror',bone.get('mirror',False))
                alpha = face_states(cube,atlas,half,geo,mirror)
                if alpha is None:
                    self.notes.add(f'{label} 未启用任何有面积的面')
                    continue
                rot, offset = around(vector(cube.get('pivot', [0]*3)), vector(cube.get('rotation', [0]*3)), geo)
                centers.append(rot @ (vector(cube['origin']) + size/2) + offset)
                axes.append(rot)
                halves.append(half)
                self.names.append(label)
                self.owners.append(name)
                self.alpha.append(alpha)
                self.parts[label] = dict(uv=cube.get('uv'),mirror=mirror,half=half.tolist())
                if not half.all():
                    self.parts[label]['plane'] = {side:a for side,a in zip(SIDES,alpha) if a}
                if geo:
                    path = f"/minecraft:geometry/0/bones/{bone_ids[id(bone)]}/cubes/{index-1}"
                else:
                    path = f"/elements/{cube['element']-1}"
                    self.parts[label].update(element=cube['element'])
                self.parts[label].update(path=path,locked=bool(bone.get('locked')))
        if not centers and not self.notes:
            raise ValueError('没有可检查的方盒或矩形面')
        self.centers, self.axes = np.array(centers), np.array(axes)
        self.half = np.array(halves).reshape(-1,3)
        self.i, self.j = np.triu_indices(len(centers), 1)
        self.rest = self.pose({})
        for label,center,axes in zip(self.names,*self.rest):
            self.parts[label].update(center=center.tolist(),axes=axes.tolist())

    def pose(self, tracks, time=0):
        if not self.owners:
            return np.empty((0,3)), np.empty((0,3,3))
        world = {None: (np.eye(3), np.zeros(3))}
        for name, (parent, pivot, initial) in self.bones.items():
            values = {}
            for key, (times, vectors, easings) in tracks.get(name, {}).items():
                i = bisect_right(times,time)
                if i==0 or i==len(times):
                    values[key] = vectors[0 if i==0 else -1]
                else:
                    # GeckoLib 4.9.6 用区间终点帧的缓动处理从上一帧到本帧的插值。
                    u = eased((time-times[i-1])/(times[i]-times[i-1]),easings[i])
                    values[key] = vectors[i-1]+u*(vectors[i]-vectors[i-1])
            local, shift = around(pivot, initial + values.get('rotation', 0), self.geo)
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

    def faces(self, near, pose=None):
        pose = self.rest if pose is None else pose
        centers, axes = pose
        signs = np.array([[-1,-1], [1,-1], [1,1], [-1,1]])
        normals = (axes.transpose(0,2,1)[:,:,None,:] * np.array([-1,1])[:,None]).reshape(-1,6,3)
        points = centers[:,None,:] + normals * self.half.repeat(2, axis=1)[:,:,None]
        for i, j in zip(*self.nearby(pose, near+1e-8)):
            dots = normals[i] @ normals[j].T
            for f, g in zip(*np.where(abs(dots) > 1-1e-10)):
                if self.alpha[i][f] is None or self.alpha[j][g] is None:
                    continue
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
                           faces=[SIDES[f],SIDES[g]], normal=normal.round(8).tolist(),
                           gap=round(distance,8), area=round(common.area,8), polygon=corners.round(7).tolist(),
                           alpha=alpha, cover=cover)

    def _inside(self, pose, inner, outer):
        # 将内盒投影到外盒的三根局部轴，最远的角也须严格在内。
        centers, axes = pose
        basis = axes[outer].T
        radius = abs(basis @ axes[inner]) @ self.half[inner]
        return (abs(basis @ (centers[inner]-centers[outer])) + radius < self.half[outer]-1e-8).all()

    def _review_rest(self, pairs, manual):
        nested = []
        for i,j in pairs:
            for inner,outer in ((i,j),(j,i)):
                if set(self.alpha[outer]) == {'opaque'} and self._inside(self.rest,inner,outer):
                    if self.owners[inner] != self.owners[outer]:
                        nested.append((inner,outer))
                    break
            else:
                manual.append(f'静止相交候选 {self.names[i]} / {self.names[j]}')
        return nested

    def intersections(self, pose, all_pairs=False):
        centers, axes = pose
        i, j = self.nearby(pose)
        if not all_pairs:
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
    end = animation['animation_length']
    if type(end) not in (int, float) or not 0 < end <= 1000 or any(not 0 <= t <= end for t in hits):
        raise ValueError('animation_length 须在 (0, 1000] 秒内，--hit 须在 0 到 animation_length 秒之间，含两端')
    keys, fast, tracks = set(), set(), {}
    for bone, channels in animation['bones'].items():
        if bone not in rig.bones:
            raise ValueError(f'动画引用了模型中缺失的骨骼 {bone}，请核对导出骨名')
        tracks[bone] = {}
        for key, values in channels.items():
            if key not in ('position', 'rotation'):
                raise ValueError(f'{bone}.{key} 需另行验证；扫描器仅覆盖 position 和 rotation 轨道')
            if isinstance(values, list) or 'vector' in values:
                values = {'0':values}
            pairs = []
            for t, frame in values.items():
                easing = 'linear'
                if isinstance(frame, dict):
                    easing = frame.get('easing','linear').lower()
                    if easing!='linear' and not any(easing==prefix+family for prefix in ('easein','easeout','easeinout')
                                                     for family in ('sine','quad','cubic')):
                        raise ValueError(f'{bone}.{key} 在 {t} 秒使用了扫描器未覆盖的缓动 {frame["easing"]}')
                    if frame.get('easingArgs',[])!=[]:
                        raise ValueError(f'{bone}.{key} 在 {t} 秒使用了扫描器未覆盖的 easingArgs，需另行核对缓动参数')
                    if set(frame)-{'vector','easing','easingArgs'}:
                        raise ValueError(f'{bone}.{key} 在 {t} 秒含扫描器未覆盖的插值字段：{frame.get("lerp_mode") or str(frame)[:100]}')
                    frame = frame['vector']
                pairs.append((float(t),vector(frame),easing))
            pairs.sort(key=lambda entry:entry[0])
            if not pairs or pairs[0][0] != 0:
                raise ValueError(f'{bone}.{key} 缺少关键帧' if not pairs else
                                 f'{bone}.{key} 首键在 {pairs[0][0]} 秒，扫描器只覆盖从 0 秒起的轨道；请在目标后端核对首键前状态和完整轨道')
            for (a, start, _), (b, stop, easing) in zip(pairs, pairs[1:]):
                if not a < b <= end:
                    raise ValueError(f'{bone}.{key} 在 {a}、{b} 秒的键时间重复或越界，须满足 0 ≤ 前键 < 后键 ≤ {end} 秒')
                # 每个区间至少一次内部采样，按角度或位移继续细分，防止高速掠过。
                # 缓动曲线最大斜率不超过 3，保留中点并限制每步变化量。
                steps = max(2, math.ceil(max(abs(stop-start)) / (5 if key=='rotation' else 1)))
                if easing!='linear':
                    steps *= 3
                    steps += steps%2
                if steps > 10000:
                    raise ValueError(f'{bone}.{key} 在 {a}–{b} 秒需细分 {steps} 步，超过单区间 10000 步的扫描上限，请分段核对')
                fast.update(a+(b-a)*n/steps for n in range(1,steps))
            times, vectors, easings = zip(*pairs)
            if times[-1] < end:
                fast.add((times[-1]+end)/2)
            keys.update(times)
            tracks[bone][key] = (times,vectors,easings)
    base = {i/fps for i in range(math.ceil(end*fps))} | {end}
    def rounded(times):
        return {round(t,9) for t in times}
    render = rounded(base | keys | set(hits))
    samples = sorted(render | rounded(fast))
    return tracks, samples, sorted(render), sorted(rounded(keys))


def probe_positions(pose, probes):
    centers, axes = pose
    with np.errstate(over='ignore', invalid='ignore'):
        return np.array([centers[index] + axes[index] @ offset for index, offset in probes])


def point_motion(path, seam, dt):
    def number(value):
        return round(float(value), 6) if math.isfinite(value) else None

    with np.errstate(over='ignore', invalid='ignore'):
        result = dict(positions=[list(map(number, row)) for row in path],
                      span=list(map(number, np.ptp(path, axis=0))),
                      distance=number(sum(math.dist(a, b) for a, b in zip(path, path[1:]))))
        if dt:
            start, after, before, end = seam
            incoming, outgoing = (end-before)/dt, (after-start)/dt
            result['seam'] = dict(dt=dt, gap=number(math.dist(start, end)),
                                  velocity_in=list(map(number, incoming)), velocity_out=list(map(number, outgoing)),
                                  velocity_delta=number(math.dist(incoming, outgoing)))
    return result


def work_face(rig, part, side, *xyz):
    if part not in rig.parts or side.upper()[::-1] not in SIDES:
        raise ValueError('--work-face 需要 parts 中的骨名#序号和局部面 X-、X+、Y-、Y+、Z- 或 Z+')
    index = rig.names.index(part)
    face = SIDES.index(side.upper()[::-1])
    if rig.alpha[index][face] in (None, 'absent', 'transparent'):
        raise ValueError(f'{part} {side} 无有效工作面，请核对几何、启用面和透明度')
    target = vector([float(value) for value in xyz])
    scale = max(abs(target))
    if not scale:
        raise ValueError('--work-face 参照方向不能为零向量')
    target /= scale
    return index, face, target / np.linalg.norm(target)


def face_sample(pose, half, index, face, target):
    centers, axes = pose
    axis, positive = divmod(face, 2)
    normal = axes[index, :, axis] * (1 if positive else -1)
    center = centers[index] + normal * half[index, axis]
    # 保持局部角点顺序，法向不变时也能沿同一条边检查扭转。
    u, v = np.delete((axes[index] * half[index]).T, axis, axis=0)
    corners = np.array([center-u-v, center+u-v, center+u+v, center-u+v])
    if not np.isfinite(corners).all():
        raise ValueError('工作面坐标超出数值范围，请核对几何和父链')
    angle = math.degrees(math.acos(np.clip(normal @ target, -1, 1)))
    return dict(center=center.tolist(), normal=normal.tolist(), corners=corners.tolist(), angle_deg=angle)


def scan_clip(rig, animation, fps, hits, rest, near=MIN_NEAR, points=(), relative_to=None,
              *, work_faces=(), _nested=(), _review=None):
    if not rig.names:
        raise ValueError('没有可扫描的几何，须用实际几何复核动作')
    tracks, times, frames, keys = schedule(rig, animation, fps, hits)
    events, active, surfaces, opposed = [], {}, {}, {}
    probes = [*points, relative_to] if relative_to else points
    paths = np.empty((len(probes), len(times), 3))
    surfaces_tracked = [dict(part=rig.names[i], side=SIDES[f][::-1], reference=target.tolist(), poses=[])
                        for i, f, target in work_faces]
    hidden = list(_nested) if _review is not None else []
    for sample, t in enumerate(times):
        current = {}
        pose = rig.pose(tracks,t)
        for entry, spec in zip(surfaces_tracked, work_faces):
            entry['poses'].append(face_sample(pose, rig.half, *spec))
        # 抽出时重叠通常变浅，独立记录首次失去包覆的采样。
        for i,j in hidden.copy():
            if not rig._inside(pose,i,j):
                _review.append(f'{t:g}s {rig.names[i]} / {rig.names[j]}')
                hidden.remove((i,j))
        if probes:
            paths[:, sample] = probe_positions(pose, probes)
            valid = np.isfinite(paths[:, sample]).all(axis=1)
            if not valid.all():
                index, _ = probes[valid.argmin()]
                raise ValueError(f'测点 {rig.names[index]} 在 {t:g} 秒变换后超出数值范围，请核对局部偏移和骨骼变换')
        for face in rig.faces(near, pose):
            if face['kind'] in SURFACE_RISKS:
                key = (*face['pair'],*face['faces'],face['kind'])
                surfaces.setdefault(key,dict(**face,times=[]))['times'].append(t)
            elif face['kind']=='opposed' and any('plane' in rig.parts[k] for k in face['pair']):
                # 单列薄片反向接触，双面材质需按实际剔除状态复核。
                key = (*face['pair'],*face['faces'],face['gap'])
                opposed.setdefault(key,dict(**face,times=[]))['times'].append(t)
        for pair, (margin, forward, reverse) in rig.intersections(pose).items():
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
    curves = {name:{key:[[t,v.tolist()] if e=='linear' else [t,v.tolist(),e] for t,v,e in zip(*track)]
                  for key,track in channels.items()}
              for name,channels in tracks.items() if channels}
    loop = animation.get('loop')
    result = dict(animation_length=animation['animation_length'], loop=loop is True or loop in ('loop', 'true'),
                  hold_on_last_frame=loop=='hold_on_last_frame',
                  samples=times, frames=frames, keys=keys, hits=hits, curves=curves, risks=events,
                  faces=list(surfaces.values()), opposed=list(opposed.values()))
    if surfaces_tracked:
        result['work_faces'] = surfaces_tracked
    if points:
        end = result['animation_length']
        dt = min(1/fps, end/2) if result['loop'] else 0
        # 自适应采样和 --hit 会改变首尾间隔；测速单独取等距姿态，保留原几何审计帧。
        edges = (0, dt, end-dt, end) if dt else ()
        seams = np.empty((len(probes), len(edges), 3))
        for sample, t in enumerate(edges):
            seams[:, sample] = probe_positions(rig.pose(tracks, t), probes)
        if relative_to:
            index, offset = relative_to
            result['relative_to'] = dict(part=rig.names[index], offset=offset.tolist())
        result['points'] = []
        for n, (index, offset) in enumerate(points):
            path, seam = paths[n], seams[n]
            point = dict(part=rig.names[index], offset=offset.tolist(), **point_motion(path, seam, dt))
            if relative_to:
                with np.errstate(over='ignore', invalid='ignore'):
                    point['relative'] = point_motion(path-paths[-1], seam-seams[-1], dt)
            result['points'].append(point)
    return result


def source_cube(data, part):
    for key in part['path'].split('/')[1:]:
        data = data[int(key)] if isinstance(data,list) else data[key]
    return data


def read_geometry(model, data):
    geo = 'minecraft:geometry' in data
    bb = not geo and (model.suffix.lower()=='.bbmodel' or 'outliner' in data or 'meta' in data)
    if geo:
        geometry, = data['minecraft:geometry']
    else:
        geometry = element_geometry(data,model.name,bb)
    return geometry,geo,bb


def inspect_model(args, data):
    geometry,geo,bb = read_geometry(args.geo,data)
    if not geo and (args.animations or args.texture):
        raise ValueError('--animations 和 --texture 仅支持 Geo，请另查 Java 或 Blockbench 的最终导出')
    atlas = None
    if args.texture:
        from PIL import Image
        with Image.open(args.texture) as image:
            atlas = image.convert('RGBA').getchannel('A')
        width, height = (geometry['description']['texture_'+d] for d in ('width','height'))
        if atlas.size != (width, height):
            raise ValueError(f'--texture 为 {atlas.width}×{atlas.height} 像素，Geo 逻辑画布为 {width}×{height}。'
                             '本扫描器只支持 1:1 透明度取样；核对绑定后，若确有缩放，去掉 --texture 扫几何，按实际 UV 比例另验原图透明度与最终渲染')
    rig = Rig(geometry,atlas,geo)
    for part in rig.parts.values():
        item = source_cube(data,part)
        part.update(name=item.get('name'),uuid=item.get('uuid'),locked=bool(part['locked'] or item.get('locked')))
    embedded = data.get('animations') if not geo else None
    if not geo and (data.get('animation_controllers') or data.get('overrides') or
                    (embedded and not isinstance(embedded, (list, dict)))):
        rig.notes.add('内嵌动画、控制器或变体需另查最终导出')
    results = sorted(rig.faces(args.near),key=lambda f:-f['area'])
    report = dict(model=rig.name, parts=rig.parts, sha256={k:sha256(v) for k,v in vars(args).items() if k in ('geo','texture','animations') and v},
                  near=args.near, fps=args.fps, faces=results, clips={}, skipped={}, notes=sorted(rig.notes),
                  manual=list(MANUAL_CHECKS))
    rest = rig.intersections(rig.rest,all_pairs=True)
    nested = rig._review_rest(rest,report['manual'])
    if isinstance(embedded, (list, dict)):
        # 工程内的动画并未交给 Geo 扫描器。保留每个缺口，同名或未命名时按原位置区分。
        names = list(embedded) if isinstance(embedded, dict) else [
            item.get('name') if isinstance(item, dict) else None for item in embedded]
        counts = Counter(name for name in names if isinstance(name, str))
        for i, name in enumerate(names):
            unique = isinstance(name, str) and name.strip() and counts[name] == 1 and not name.startswith('/animations/')
            key = name if unique else f'/animations/{i}'
            report['skipped'][key] = f'内嵌动画 {i} 需按实际轨道另验最终导出'
    if args.animations:
        clips = json.loads(args.animations.read_bytes())['animations']
        if not isinstance(clips,dict) or not clips or args.clip and args.clip not in clips:
            raise ValueError('--animations 文件须含非空 animations 对象；指定 --clip 时使用其中的片段全名')
        def probe(part, *xyz):
            if part not in rig.parts:
                raise ValueError(f'未知测点方盒 {part}，请用报告 parts 中的“骨名#序号”，序号从 1 起')
            return rig.names.index(part), vector([float(value) for value in xyz])

        points = [probe(*entry) for entry in args.point or ()]
        work_faces = [work_face(rig, *entry) for entry in getattr(args, 'work_face', None) or ()]
        relative_to = probe(*args.relative_to) if getattr(args, 'relative_to', None) else None
        for name, animation in clips.items():
            if args.clip and args.clip != name:
                continue
            try:
                review = []
                report['clips'][name] = scan_clip(rig, animation, args.fps, args.hit, rest, args.near, points, relative_to,
                                                  work_faces=work_faces, _nested=nested, _review=review)
                report['manual'].extend(f'失去包覆候选 {name} {item}' for item in review)
            except (KeyError,TypeError,ValueError,AttributeError,OverflowError,IndexError) as exc:
                report['skipped'][name] = f'片段缺少必需字段：{exc}' if isinstance(exc, KeyError) else str(exc)
    report['format'] = 'geo' if geo else 'bbmodel' if bb else 'java'
    report['blockers'] = []
    if report['notes'] or report['skipped']:
        report['blockers'].append('coverage')
    if any(conflicts(report)):
        report['blockers'].append('surface')
    report['blocked'] = bool(report['blockers'])
    return report, rig


def conflicts(report):
    for face in report['faces']:
        if face['kind'] in SURFACE_RISKS:
            yield '', face
    for name, clip in report['clips'].items():
        for face in clip['faces']:
            yield name, face


def risk_keys(report):
    return {(name,*face['pair'],*face['faces'],t) for name,face in conflicts(report)
            for t in face.get('times',[None])}


def translations(report, data, face):
    parts = report['parts']
    # 工程与导出使用不同旋转结构，但 Java 方块的试修边界相同。
    java_export = report['format']=='java'
    java_block = java_export or (report['format']=='bbmodel' and data.get('meta',{}).get('model_format')=='java_block')
    def size(label):
        x,y,z = parts[label]['half']
        return x*y+y*z+x*z
    targets = sorted(zip(face['pair'],face['faces']),key=lambda pair:size(pair[0]))
    for label,side in targets:
        part = parts[label]
        item = source_cube(data,part)
        if part['locked'] or item.get('autouv') or item.get('rescale'):
            continue
        if java_export and item.get('rotation',{}).get('rescale'):
            continue
        if java_block and (not item.get('faces') or any(f.get('cullface') or 'uv' not in f for f in item['faces'].values())):
            continue
        axis = 'XYZ'.index(side[1])
        fields = ['origin'] if report['format']=='geo' else ['from','to']
        before = {k:item[k] for k in fields}
        for direction in (1,-1):
            delta = direction * (1 if side[0]=='+' else -1) * (report['near']+face['gap']+0.001)
            after = {k:list(v) for k,v in before.items()}
            for v in after.values():
                v[axis] = round(v[axis]+delta,9)
            if java_block and not -16 <= after['from'][axis] <= after['to'][axis] <= 32:
                continue
            yield dict(target=label,path=part['path'],uuid=part['uuid'],face=side,before=before,after=after)


def opposed_keys(report):
    return {(tuple(f['pair']),tuple(f['faces']),f['gap']) for f in report['faces'] if f['kind']=='opposed'}


def repair(args, data, report, rig):
    plan = dict(steps=[],written=False)
    if report['notes'] or report['skipped'] or args.clip or args.near>0.025:
        plan['reason'] = '自动平移要求完整覆盖、全片段扫描且 --near ≤ 0.025 模型单位；请核对 notes、skipped、--clip 和 --near'
        return plan
    moved = set()
    pending = risk_keys(report)
    while pending:
        name,face = next(conflicts(report))
        contacts = set(rig.intersections(rig.rest,all_pairs=True))
        for step in translations(report,data,face):
            if step['target'] in moved:
                continue
            item = source_cube(data,step)
            item.update(step['after'])
            try:
                trial, candidate = inspect_model(args,data)
            finally:
                item.update(step['before'])
            remaining = risk_keys(trial)
            if trial['notes'] or trial['skipped'] or not remaining < pending:
                continue
            if any(key[:5]==(name,*face['pair'],*face['faces']) for key in remaining):
                continue
            if set(candidate.intersections(candidate.rest,all_pairs=True))!=contacts:
                continue
            if not set(trial['manual']).issubset(report['manual']):
                continue  # 修复重面时须保持内藏部件的包覆。
            if opposed_keys(trial)!=opposed_keys(report):
                continue
            if any(c['risks']!=report['clips'][n]['risks'] or c['opposed']!=report['clips'][n]['opposed']
                   for n,c in trial['clips'].items()):
                continue
            item.update(step['after'])
            moved.add(step['target'])
            plan['steps'].append(dict(step, pair=face['pair'],clip=name,remaining=len(remaining)))
            report,rig,pending = trial,candidate,remaining
            break
        else:
            plan.update(reason='无可验证的单轴平移，按原设计复核接缝、材质和运动',pair=face['pair'],clip=name)
            return plan
    if not moved:
        plan['reason'] = '未发现需试修的同向重面，另验反向接触和可见穿模'
    elif args.fix:
        with args.fix.open('x',encoding='utf8') as out:
            json.dump(data,out,ensure_ascii=False,allow_nan=False,indent=2)
        fixed_args = argparse.Namespace(**vars(args))
        fixed_args.geo = args.fix
        verified,_ = inspect_model(fixed_args,json.loads(args.fix.read_bytes()))
        plan.update(written=True,sha256=verified['sha256']['geo'],verified=not verified['blocked'])
        if verified['blocked']:
            plan['reason'] = '副本回读后仍有阻断项，禁止采用；请单独检查副本'
    return plan


def run(args):
    data = json.loads(args.geo.read_bytes())
    report,rig = inspect_model(args,data)
    if args.fix and (report['format']=='bbmodel' or args.fix.suffix.lower()=='.bbmodel'):
        # 只有调用方能核对会话工具目录，不能从工程格式或连接失败推断工具缺席。
        if args.blockbench_mcp == 'present':
            raise ValueError('已提供 Blockbench MCP，请用原生工具修改工程；离线可用 --check 或 --suggest')
        if args.blockbench_mcp != 'absent':
            raise ValueError('请核对会话工具目录：已提供 Blockbench MCP 时用原生工具；仅确认未提供且获准试修时传 --blockbench-mcp absent')
    if args.suggest or args.fix:
        report['repair'] = repair(args,data,report,rig)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('geo', type=Path, metavar='MODEL', help='含 elements 的 Java 模型、Blockbench 工程或仅含一套几何的 Geo JSON')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check',action='store_true',help='仅检查（默认）')
    mode.add_argument('--suggest',action='store_true',help='模拟修复，不写模型')
    mode.add_argument('--fix',type=Path,metavar='COPY',help='获准离线改写时试写同目录、同扩展名的新副本；Blockbench 工程另查 --blockbench-mcp')
    parser.add_argument('--blockbench-mcp',choices=('present','absent'),help='按会话工具目录声明；仅未提供（absent）时可离线试修 Blockbench 工程，断线或操作受阻仍属已提供（present）')
    parser.add_argument('--texture', type=Path, help='Geo 透明度检查，仅支持像素与逻辑 UV 单位 1:1；缩放贴图另按实际比例核验')
    parser.add_argument('--animations', type=Path, help='Geo 动画 JSON，默认扫描全部片段')
    parser.add_argument('--clip', help='按 --animations 中的片段全名定位；验收时扫描全部片段')
    parser.add_argument('--hit', type=float, action='append', default=[], help='--clip 内的命中时刻（秒），可重复')
    parser.add_argument('--point', action='append', nargs=4, metavar=('PART', 'X', 'Y', 'Z'),
                        help='用“骨名#序号”和从盒中心沿局部轴的偏移（模型单位）指定测点，可重复；仅用于 --clip 检查')
    parser.add_argument('--relative-to', nargs=4, metavar=('PART', 'X', 'Y', 'Z'),
                        help='另算各测点减去同一参照点的轨迹，保留模型轴向，需要 --point')
    parser.add_argument('--work-face', action='append', nargs=5, metavar=('PART', 'SIDE', 'NX', 'NY', 'NZ'),
                        help='按骨名#序号、局部面（如 Y-）及模型空间参照方向，逐样本记录面心、外法向、四角和夹角；可重复，仅用于 --clip 检查')
    parser.add_argument('--fps', type=int, default=20, help='动画基础采样率，整数 1–240 帧/秒，默认 20')
    parser.add_argument('--near', type=float, default=MIN_NEAR, help=f'近共面距离（模型单位），默认和最小值为 {MIN_NEAR}，超过 0.025 时仅检查')
    parser.add_argument('--out', type=Path, required=True, help='JSON 报告的新文件路径')
    args = parser.parse_args()
    if args.out.suffix.lower()=='.bbmodel':
        parser.error('--out 用于检查报告，不能指向 Blockbench 工程')
    if args.fix and (args.out.exists() or args.fix.resolve()==args.out.resolve() or
                     args.fix.resolve().parent!=args.geo.resolve().parent or
                     args.fix.suffix.lower()!=args.geo.suffix.lower()):
        parser.error('--fix 副本须与源文件同目录、同扩展名，--out 报告和 --fix 副本须使用不同的新路径')
    if not 1 <= args.fps <= 240 or not MIN_NEAR <= args.near < math.inf:
        parser.error(f'--fps 须为 1–240 的整数（帧/秒），--near 须为不小于 {MIN_NEAR} 的有限数值（模型单位）')
    if args.hit and not args.clip or args.clip and not args.animations:
        parser.error('--hit 需要 --clip，--clip 需要 --animations')
    if args.point and (not args.clip or args.fix or args.suggest):
        parser.error('--point 需要 --clip 和 --animations，只用于检查')
    if args.work_face and (not args.clip or args.fix or args.suggest):
        parser.error('--work-face 需要 --clip 和 --animations，只用于检查')
    if args.relative_to and not args.point:
        parser.error('--relative-to 需要 --point')
    try:
        report = run(args)
        with args.out.open('x',encoding='utf8') as out:
            json.dump(report,out,ensure_ascii=False,allow_nan=False)
    except (ValueError,KeyError,TypeError,AttributeError,OverflowError,OSError,ImportError,IndexError) as exc:
        if isinstance(exc, FileExistsError):
            parser.error(f'{exc.filename} 已存在，--out 和 --fix 须分别使用新文件名')
        parser.error(f'输入缺少必需字段或引用：{exc}' if isinstance(exc, KeyError) else f'检查 {args.geo.name} 失败：{exc}')
    print(report['model'], dict(Counter(r['kind'] for r in report['faces'])), 'clips',len(report['clips']),
          'skipped', len(report['skipped']), 'notes',len(report['notes']), '→',args.out)
    for note in report['notes'][:3]:
        print('未覆盖',note)
    if 'coverage' in report['blockers']:
        print('覆盖不全，保留目标造型和动作，补等效检查与独立渲染证据，见 references/model-audit.md')
    if any('plane' in part for part in report['parts'].values()):
        print('零厚度矩形已按启用面检查；另核对双面材质、背面剔除及反向接触（opposed）')
    for kind in SURFACE_RISKS:
        for r in [f for f in report['faces'] if f['kind']==kind][:3]:
            print(kind,*r['pair'],*r['faces'],'area',r['area'],'gap',r['gap'])
            for label in r['pair']:
                part = report['parts'][label]
                print(label,part['path'],part['name'] or '',part['uuid'] or '')
    top = [(name,c['risks']) for name,c in report['clips'].items() if c['risks']]
    top.sort(key=lambda item:(item[1][0]['kind']!='center',item[1][0]['joint'],-item[1][0]['depth']))
    for name, risks in top[:5]:
        r = risks[0]
        print(name,len(risks),r['kind'],*r['pair'],r['start'],r['peak'],r['end'],'depth',r['depth'])
    if len(top)>5:
        print('其余有候选的片段见报告',len(top)-5)
    for name, reason in list(report['skipped'].items())[:3]:
        print('未覆盖',name,reason)
    for name, clip in report['clips'].items():
        for face in clip.get('work_faces', ()):
            for t in clip['hits']:
                row = face['poses'][bisect_right(clip['samples'], round(t, 9))-1]
                print(name, t, '秒', face['part'], face['side'], '与参照方向夹角', round(row['angle_deg'], 4), '度')
        if clip['faces']:
            face = clip['faces'][0]
            print('动画重面',name,face['times'][0],*face['pair'],*face['faces'])
    plan = report.get('repair',{})
    if plan:
        print('试修',len(plan['steps']),plan.get('reason','已模拟消除全部重面'), '副本',args.fix if plan['written'] else '未写入')
    blocked = report['blocked'] and not plan.get('verified')
    print('阻断' if blocked else '副本重面复扫通过' if plan.get('verified') else '未发现阻断性重面','需复核',*MANUAL_CHECKS)
    candidates = report['manual'][len(MANUAL_CHECKS):]
    if candidates:
        print('原件穿模待复核',len(candidates),'项，候选部件见 manual')
        for item in candidates[:3]:
            print(item)
    return int(blocked)


if __name__ == '__main__':
    raise SystemExit(main())
