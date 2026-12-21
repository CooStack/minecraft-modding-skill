import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

from scripts.mc1211_build_kb import write_json

pytest.importorskip('numpy')
pytest.importorskip('shapely.geometry')
from scripts import model_audit


def cube(origin, size, **options):
    return dict(origin=origin, size=size, uv=[0, 0]) | options


def geometry(*bones):
    description = dict(identifier='geometry.sample', texture_width=32, texture_height=32)
    return dict(description=description, bones=list(bones))


def faces(*cubes, atlas=None, near=0.01):
    rig = model_audit.Rig(geometry(dict(name='body', cubes=cubes)), atlas)
    return list(rig.faces(near))


@pytest.fixture
def panels():
    return [cube([0, 0, 0], [2, 2, 2]), cube([1, 1, 0], [2, 2, 1])]


def test_coplanar_reports_actual_shared_polygon(panels):
    face, = faces(*panels)
    assert face['kind'] == 'coplanar' and face['pair'] == ['body#1', 'body#2']
    assert face['faces'] == ['-Z', '-Z'] and face['normal'] == [0, 0, -1]
    assert face['gap'] == 0 and face['area'] == 1
    assert {tuple(p) for p in face['polygon']} == {(1, 1, 0), (1, 2, 0), (2, 1, 0), (2, 2, 0)}


def test_rotated_faces_clip_to_octagon():
    a = cube([-1, -1, 0], [2, 2, 2])
    b = cube([-1, -1, 0], [2, 2, 1], rotation=[0, 0, 45])
    face, = faces(a, b)
    assert len(face['polygon']) == 8
    assert face['area'] == pytest.approx(8 * (math.sqrt(2) - 1))


@pytest.mark.parametrize('origin', [[2, 2, 0], [2, 2, 2]])
def test_edge_and_point_have_no_area(panels, origin):
    assert faces(panels[0], cube(origin, [1, 1, 1])) == []


def test_opposing_contact_is_not_a_same_direction_overlap(panels):
    face, = faces(panels[0], cube([1, 1, 2], [2, 2, 1]))
    assert face['kind'] == 'opposed' and face['faces'] == ['+Z', '-Z']
    assert face['area'] == 1 and face['gap'] == 0


def test_near_threshold_is_inclusive(panels):
    panels[1]['origin'][2] = 0.005
    face, = faces(*panels, near=0.005)
    assert face['kind'] == 'near' and face['gap'] == 0.005
    assert faces(*panels, near=0.004) == []


@pytest.fixture
def atlas():
    return pytest.importorskip('PIL.Image').new('L', (32, 32), 255)


@pytest.mark.parametrize('options, alpha, kind', [
    ({}, 'transparent', 'transparent'),
    (dict(uv={'north': dict(uv=[4, 4], uv_size=[-2, -2])}), 'transparent', 'transparent'),
    (dict(uv={'north': dict(uv=[3, 3], uv_size=[2, 2])}), 'mixed', 'coplanar'),
    (dict(uv={'south': dict(uv=[2, 2], uv_size=[2, 2])}), 'absent', 'transparent'),
    (dict(mirror=True), 'unknown', 'coplanar'),
    (dict(uv=[32, 32]), 'unknown', 'coplanar'),
])
def test_alpha_follows_box_or_face_uv(panels, atlas, options, alpha, kind):
    panels[0].update(options)
    panels[1]['uv'] = [10, 0]
    atlas.paste(0, (2, 2, 4, 4))
    face, = faces(*panels, atlas=atlas)
    assert face['alpha'] == [alpha, 'opaque'] and face['kind'] == kind


def test_mirror_inheritance_and_explicit_override(panels, atlas):
    panels[1]['mirror'] = False
    rig = model_audit.Rig(geometry(dict(name='body', mirror=True, cubes=panels)), atlas)
    face, = rig.faces(0)
    assert face['alpha'] == ['unknown', 'opaque'] and face['kind'] == 'coplanar'


@pytest.mark.parametrize('size,direction,side,u,v', [
    ([0,2,2], 'east', '-X', 0,2), ([0,2,2], 'west', '+X', 2,2),
    ([2,0,2], 'down', '-Y', 4,0), ([2,0,2], 'up', '+Y', 2,0),
    ([2,2,0], 'north', '-Z', 0,0), ([2,2,0], 'south', '+Z', 2,0),
])
def test_geo_plane_keeps_real_sides_separate_and_checks_their_uv(atlas,size,direction,side,u,v):
    sheet = cube([0]*3,size)
    one_side = cube([0]*3,size,uv={direction:dict(uv=[10,10],uv_size=[2,2])})
    atlas.paste(0,(u,v,u+2,v+2))
    matches = {f['kind']:f for f in faces(sheet,one_side,atlas=atlas)}
    assert set(matches)=={'transparent','opposed'}
    assert matches['transparent']['faces']==[side,side] and matches['transparent']['area']==4
    assert matches['transparent']['alpha']==['transparent','opaque']
    assert matches['opposed']['alpha']==['opaque','opaque']
    atlas.putpixel((u,v),255)
    risk, = [f for f in faces(sheet,one_side,atlas=atlas) if f['kind']=='coplanar']
    assert risk['faces']==[side,side] and risk['alpha']==['mixed','opaque']


def test_rotated_single_sided_geo_planes_use_world_normals():
    sheet = cube([-1,-1,0],[2,2,0],uv={'north':dict(uv=[0,0],uv_size=[2,2])})
    flipped = sheet | dict(rotation=[180,0,0])
    contact, = faces(sheet,flipped)
    assert contact['kind']=='opposed' and contact['faces']==['-Z','-Z']
    near, = faces(sheet,flipped | dict(uv={'south':dict(uv=[0,0],uv_size=[2,2])},origin=[-1,-1,.01]))
    assert near['kind']=='near' and near['faces']==['-Z','+Z'] and near['gap']==.01
    assert not faces(sheet,sheet | dict(origin=[1,-1,0]))


@pytest.mark.parametrize('size,front,back,side', [
    ([0,2,2],'east','west','+X'), ([2,0,2],'up','down','-Y'), ([2,2,0],'north','north','-Z'),
])
def test_mirrored_geo_plane_uses_vertex_side_not_uv_name(atlas,size,front,back,side):
    atlas.paste(0,(0,0,2,2))
    a = cube([0]*3,size,mirror=True,uv={front:dict(uv=[0,0],uv_size=[2,2])})
    b = cube([0]*3,size,mirror=False,uv={back:dict(uv=[4,4],uv_size=[2,2])})
    hit, = faces(a,b,atlas=atlas)
    assert hit['kind']=='coplanar' and hit['faces']==[side,side] and hit['alpha']==['unknown','opaque']
    del a['mirror']
    rig = model_audit.Rig(geometry(dict(name='body',mirror=True,cubes=[a,b])),atlas)
    assert any(f['kind']=='coplanar' for f in rig.faces(0))


def test_missing_solid_face_cannot_hide_plane_risk(atlas):
    sheet = cube([0]*3,[2,2,0])
    shell = cube([-1]*3,[4]*3,uv={side:dict(uv=[0,0],uv_size=[2,2])
                                   for side in ('east','west','north','south','up')})
    matches = faces(sheet,sheet,shell,atlas=atlas)
    assert [f['faces'] for f in matches if f['kind']=='coplanar']==[['-Z','-Z'],['+Z','+Z']]
    assert not any(f['cover'] for f in matches)
    assert not faces(sheet,atlas=atlas)


def test_only_fully_opaque_enclosure_downgrades_risk(panels, atlas):
    shell = cube([-1, -1, -1], [5, 5, 5], uv=[0, 10])
    face, = faces(*panels, shell, atlas=atlas)
    assert face['kind'] == 'enclosed' and face['cover'] == ['body#3']
    atlas.putpixel((5, 15), 0)
    face, = faces(*panels, shell, atlas=atlas)
    assert face['kind'] == 'coplanar' and not face['cover']


@pytest.mark.parametrize('origin, size, gap', [
    ([0, 0, -1], [1.75, 3, 2], 0),
    ([-1, -1, -2.001], [5, 5, 2], 0.005),
])
def test_partial_or_detached_cover_does_not_hide_pair(panels, atlas, origin, size, gap):
    panels[1]['origin'][2] = gap
    shell = cube(origin, size, uv=[0, 10])
    face, = [f for f in faces(*panels, shell, atlas=atlas) if f['pair'] == ['body#1', 'body#2']]
    assert face['kind'] == ('near' if gap else 'coplanar') and not face['cover']


@pytest.mark.parametrize('rotation, center', [
    ([90, 0, 0], [3, 2, 1]), ([0, 90, 0], [5, 1, 2]), ([0, 0, 90], [4, -2, 6]),
])
def test_export_axes_and_animation_rotation(rotation, center):
    body = dict(name='body', pivot=[2, -1, 3], cubes=[cube([2, 0, 5], [2, 2, 2])])
    rig = model_audit.Rig(geometry(body))
    clip = dict(animation_length=1, bones=dict(body=dict(rotation=rotation)))
    tracks, *_ = model_audit.schedule(rig, clip, 1, [])
    assert rig.pose(tracks)[0][0] == pytest.approx(center)


def test_child_translation_is_in_parent_space():
    arm = dict(name='arm', rotation=[0, 0, 90])
    tip = dict(name='tip', parent='arm', rotation=[90, 0, 0], cubes=[cube([-1, -1, -1], [2, 2, 2])])
    rig = model_audit.Rig(geometry(arm, tip))
    clip = dict(animation_length=1, bones=dict(arm=dict(position=[5, 0, 0]), tip=dict(position=[1, 2, 3])))
    tracks, *_ = model_audit.schedule(rig, clip, 1, [])
    assert rig.pose(tracks)[0][0] == pytest.approx([7, -1, 3])


@pytest.mark.parametrize('family,expected',[
    ('Quad',[1/16,7/16,1/8]),('Cubic',[1/64,37/64,1/16]),
    ('Sine',[1-math.cos(math.pi/8),math.sin(math.pi/8),(1-math.cos(math.pi/4))/2]),
])
def test_destination_easing_and_sampling(family,expected):
    rig = model_audit.Rig(geometry(dict(name='body',cubes=[cube([-1]*3,[2]*3)])))
    for mode,quarter in zip(('In','Out','InOut'),expected):
        easing = 'ease'+mode+family
        track = {'0':[0]*3,'1':dict(vector=[8,0,0],easing=easing),'2':[0]*3}
        clip = dict(animation_length=2,bones=dict(body=dict(position=track)))
        tracks,times,*_ = model_audit.schedule(rig,clip,1,[])
        def x(t):
            return rig.pose(tracks,t)[0][0,0]
        assert x(0.25)==pytest.approx(8*quarter)
        assert x(1.25)==pytest.approx(6)
        assert all(abs(x(b)-x(a))<=1+1e-8 for a,b in zip(times,times[1:]))


@pytest.mark.skipif(not shutil.which('node'),reason='缺少 Node，回放插值未测')
def test_scan_matches_replay_easing(tmp_path):
    rig = model_audit.Rig(geometry(dict(name='body',cubes=[cube([-1]*3,[2]*3)])))
    track = {'0':[0]*3,'1':dict(vector=[0,8,0],easing='easeInOutQuad')}
    clip = dict(animation_length=1,bones=dict(body=dict(position=track)))
    motion = model_audit.scan_clip(rig,clip,4,[],{})
    assert motion['curves']['body']['position'][1][2]=='easeinoutquad'
    write_json(tmp_path/'scan.json',dict(model=rig.name,parts=rig.parts,clips=dict(turn=motion)))
    probe = r"""
const render = eval(require('fs').readFileSync(process.argv[1],'utf8'))
const positions = [], actor = {displayPosition(v){positions.push(v[1])},keyframes:[0,1].map(time=>({
    time,channel:'position',interpolation:'linear',easing:time?'easeInOutQuad':'linear',data_points:[{x:0,y:8*time,z:0}]
}))}
const turn={name:'turn',length:1,animators:{body:actor}},Animation={all:[turn],selected:turn}
const cube={visibility:true,export:true,mesh:{geometry:{computeBoundingBox(){}},matrixWorld:{elements:[]}}}
const Project={model_identifier:'sample',elements:[cube]},Format={id:'geckolib_model'},Modes={animate:true}
const Plugins={all:[{id:'geckolib',installed:true}]},Cube={all:[cube]},Texture={all:[{canvas:{toDataURL(){}}}]}
const Group={all:[{name:'body',uuid:'body',children:[],mesh:{fix_rotation:[]},visibility:true,export:true}]}
const Blockbench={},Outliner={selected:[]},settings={brightness:{},shading:{}},Codecs={project:{compile:()=>({})}}
const Timeline={selected:[],time:0,setTime(t){this.time=t}},Animator={showDefaultPose(){},preview(){}}
const Canvas={scene:{children:[],updateMatrixWorld(){}},withoutGizmos(){}},THREE={WebGLRenderer:class{},
    OrthographicCamera:class{position={fromArray:()=>({normalize:()=>({multiplyScalar(){}})})};lookAt(){} updateMatrixWorld(){}},
    Box3:class{union(){if(positions.length===5)throw Error('done')}},Matrix4:class{multiplyMatrices(){}}}
cube.mesh.geometry.boundingBox={clone(){return this},applyMatrix4(){return this}}
require('assert').throws(()=>render({model:'geometry.sample',clip:'turn',fps:4,scan:'scan.json',out:require('path').resolve('frames')}),/done/)
console.log(JSON.stringify(positions))
"""
    script = Path(model_audit.__file__).with_name('blockbench_frames.js')
    result = subprocess.check_output(['node','-e',probe,script],cwd=tmp_path)
    assert json.loads(result)==pytest.approx([0,1,4,7,8])


@pytest.mark.parametrize('bone_inflate, override', [(0.25, {}), (1, dict(inflate=0.25))])
def test_cube_then_parent_rotation_and_inflate(bone_inflate, override):
    # 方盒先绕自身枢轴转到 (2,-2,0)，父骨再把它转到 (0,-2,0)，长边沿 Z。
    part = cube([2.5, -0.5, -0.5], [1, 3, 1], pivot=[1, 0, 0], rotation=[0, 0, 90], **override)
    child = dict(name='part', parent='arm', inflate=bone_inflate, cubes=[part])
    arm = dict(name='arm', pivot=[1, 0, 1], rotation=[0, 90, 0])
    target = dict(name='target', cubes=[cube([-0.75, -2.75, -1.75], [1.5, 1.5, 3.5])])
    rig = model_audit.Rig(geometry(child, arm, target))
    matches = list(rig.faces(0))
    assert [f['kind'] for f in matches] == ['coplanar'] * 6
    assert sorted(f['area'] for f in matches) == pytest.approx([2.25] * 2 + [5.25] * 4)


def test_same_bone_overlap_and_touching_neighbor_are_not_penetrations(panels):
    neighbor = dict(name='tip', cubes=[cube([1, 1, 2], [2, 2, 1])])
    rig = model_audit.Rig(geometry(dict(name='body', cubes=panels), neighbor))
    assert not rig.intersections(rig.rest)


def test_cross_product_axis_separates_skew_boxes():
    # 六个面法线的投影都有重叠，只有长边的叉积方向能分开这两个盒子。
    a = cube([-3, -0.25, -0.25], [6, 0.5, 0.5])
    b = cube([-3, 0.75, 0.75], [6, 0.5, 0.5], pivot=[0, 1, 1], rotation=[0, 45, -45])
    rig = model_audit.Rig(geometry(dict(name='base', cubes=[a]), dict(name='tip', cubes=[b])))
    assert not rig.intersections(rig.rest)


def test_obb_detects_mid_interval_crossing_without_center_entry():
    base = dict(name='base', cubes=[cube([-3, -0.5, -0.5], [6, 1, 1])])
    tip = dict(name='tip', cubes=[cube([1.5, -1, -3.5], [1, 6, 1])])
    rig = model_audit.Rig(geometry(base, tip))
    motion = dict(position={'0': [0, 0, 0], '1': [0, 0, 6]})
    clip = dict(animation_length=1, bones=dict(tip=motion))
    result = model_audit.scan_clip(rig, clip, 1, [], rig.intersections(rig.rest))
    assert result['frames'] == [0, 1] and 0.5 in result['samples']
    risk, = result['risks']
    assert risk['kind'] == 'obb' and risk['pair'] == ['base#1', 'tip#1']
    assert risk['rest'] == 0 and risk['depth'] == 1 and not risk['joint']
    assert 0 < risk['start'] <= risk['peak'] == 0.5 <= risk['end'] < 1


def test_fast_rotation_separates_two_crossings():
    base = dict(name='base', cubes=[cube([-0.5, -4.5, -0.5], [1, 1, 1])])
    arm = dict(name='arm', cubes=[cube([3.5, -0.5, -0.5], [1, 1, 1])])
    rig = model_audit.Rig(geometry(base, arm))
    rotation = {'0': [0, 0, 0], '0.5': [0, 0, 180], '1': [0, 0, 0]}
    clip = dict(animation_length=1, bones=dict(arm=dict(rotation=rotation)))
    result = model_audit.scan_clip(rig, clip, 2, [], rig.intersections(rig.rest))
    first, second = [e for e in result['risks'] if e['kind'] == 'obb']
    assert 0 < first['start'] < first['peak'] == 0.25 < first['end'] < 0.5
    assert 0.5 < second['start'] < second['peak'] == 0.75 < second['end'] < 1


def test_nested_joint_only_reports_deeper_entry():
    base = dict(name='base', cubes=[cube([-2, -2, -2], [4, 4, 4])])
    inner = dict(name='inner', parent='base', cubes=[cube([0.5, -0.5, -0.5], [1, 1, 1])])
    rig = model_audit.Rig(geometry(base, inner))
    rest = rig.intersections(rig.rest)
    motion = dict(position={'0': [0, 0, 0], '1': [0.5, 0, 0]})
    clip = dict(animation_length=1, bones=dict(inner=motion))
    assert model_audit.scan_clip(rig, clip, 2, [], rest)['risks'] == []
    motion['position']['1'] = [-1, 0, 0]
    risks = model_audit.scan_clip(rig, clip, 2, [], rest)['risks']
    event, = [e for e in risks if e['kind'] == 'center' and e['pair'] == ['inner#1', 'base#1']]
    assert event['joint'] and event['rest'] == 1 and event['depth'] == 2 and event['peak'] == 1


@pytest.mark.parametrize('bones', [
    [dict(name='arm', parent='missing')],
    [dict(name='arm', parent='tip'), dict(name='tip', parent='arm')],
    [dict(name='body')],
    [dict(name='')],
])
def test_bad_bone_hierarchy_is_rejected(panels, bones):
    with pytest.raises(ValueError):
        model_audit.Rig(geometry(dict(name='body', cubes=panels), *bones))


@pytest.mark.parametrize('bad', [
    dict(origin=[True, 0, 0]), dict(rotation=[0, math.inf, 0]), dict(pivot=[1, 2]),
    dict(size=[1, -1, 1]), dict(inflate=-2), dict(inflate=math.nan), dict(inflate=True),
    dict(size=[0,1,1],inflate=-.1), dict(size=[0,1,math.inf]),
])
def test_bad_cube_is_rejected(panels, bad):
    with pytest.raises(ValueError):
        faces(panels[0], panels[1] | bad)


def invoke(geo, out, *args, code=0):
    command = [sys.executable, '-B', '-X', 'utf8', model_audit.__file__, geo.name, '--out', out.name]
    result = subprocess.run([*command, *map(str, args)], cwd=geo.parent, capture_output=True, encoding='utf8')
    assert result.returncode == code, (result.stdout, result.stderr)
    assert 'Traceback' not in result.stderr
    return result.stderr if code == 2 else result.stdout


@pytest.fixture
def resources(tmp_path, panels):
    geo, animations, out = (tmp_path / name for name in ('模型 A.geo.json', '动作.json', '结果.json'))
    body = geometry(dict(name='body', cubes=panels))
    write_json(geo, {'format_version': '1.12.0', 'minecraft:geometry': [body]})
    track = {'0.3': dict(vector=[0, 15, 0], easing='linear'), '0': [0, 0, 0]}
    turn = dict(animation_length=1, loop=True, bones=dict(body=dict(rotation=track)))
    write_json(animations, dict(animations=dict(turn=turn, idle=dict(animation_length=1, bones={}))))
    return geo, animations, out


def test_oblique_same_bone_crossing_is_a_review_candidate_not_a_flicker_error(resources):
    geo, _, out = resources
    base = cube([-1,-1,-1], [2,2,2])
    blade = cube([-2,-.05,-.4], [4,.1,.8], rotation=[0,0,37])
    body = geometry(dict(name='body', cubes=[base,blade,cube([1,1,1],[1,1,1])]))
    write_json(geo, {'minecraft:geometry':[body]})
    text = invoke(geo, out)
    report = json.loads(out.read_bytes())
    assert not report['faces'] and not report['blocked']
    assert [s for s in report['manual'] if '候选' in s] == ['静止相交候选 body#1 / body#2']
    assert '原件穿模待复核 1' in text and '所查几何通过' not in text


def test_embedded_clips_cannot_disappear_in_export_review(tmp_path):
    from scripts.visual_evidence import check_review

    model, out = tmp_path / 'fixture.json', tmp_path / 'audit.json'
    names = ['wave', 'hold', 'hold', '', '/animations/2']
    write_json(model, dict(elements=[{'from': [0, 0, 0], 'to': [1, 1, 1], 'box_uv': True, 'uuid': 'a'}], outliner=['a'],
                           animations=[dict(name=name) for name in names]))
    invoke(model, out, code=1)
    audit = json.loads(out.read_bytes())
    clips = ['wave', '/animations/1', '/animations/2', '/animations/3', '/animations/4']
    assert list(audit['skipped']) == clips and not audit['clips']
    case = dict(id='export', track='model_audit', condition='original', mode='audit', relation='内嵌动画',
                inputs={'geo': hashlib.sha256(model.read_bytes()).hexdigest()}, clips=clips)
    plan, evidence = tmp_path / 'plan.json', tmp_path / 'evidence.json'
    write_json(plan, dict(source='fixture', build='sample', cases=[case]))
    resolved = {f'manual/{i}': '装配复核:1' for i in range(len(audit['manual']))}
    row = dict(id='export', track='model_audit', condition='original', build='sample', covered=True,
               media=out.name, audit_sha256=hashlib.sha256(out.read_bytes()).hexdigest(), resolved=resolved,
               observed='合成轨道复核', verdict='accept')
    write_json(evidence, dict(source='fixture', records=[row]))
    assert check_review(plan, evidence)['results'][0]['pending'] == len(clips)
    for clip in clips:
        resolved['skipped/' + clip] = dict(geometry='几何:' + clip, render='渲染:' + clip)
    write_json(evidence, dict(source='fixture', records=[row]))
    assert check_review(plan, evidence)['blocking_ids'] == []


def test_nested_part_emerges_as_depth_decreases_and_returns(resources, atlas):
    geo, animations, out = resources
    shell = cube([-2]*3,[4]*3)
    pin = cube([-.5]*3,[1]*3,rotation=[0,0,45])
    body = geometry(dict(name='shell',cubes=[shell]),dict(name='pin',parent='shell',cubes=[pin]))
    write_json(geo, {'minecraft:geometry':[body]})
    texture = geo.with_name('atlas.png')
    atlas.convert('RGBA').save(texture)
    slide = dict(animation_length=1,bones=dict(pin=dict(position={'0':[0,0,0],'.5':[1.45,0,0],'1':[0,0,0]})))
    write_json(animations, dict(animations=dict(slide=slide, idle=dict(animation_length=1,bones={}))))
    invoke(geo,out,'--texture',texture.name,'--animations',animations.name,'--fps',2)
    report = json.loads(out.read_bytes())
    assert not report['clips']['slide']['risks'] and not report['blocked']
    assert [s for s in report['manual'] if '候选' in s] == ['失去包覆候选 slide 0.5s pin#1 / shell#1']
    # 缺材质或外壳有透明孔时，保留内件的相交候选。
    atlas.putpixel((5,5),0)
    perforated = atlas.convert('RGBA')
    perforated.putalpha(atlas)
    perforated.save(texture)
    for n, opts in enumerate([[],['--texture',texture.name]]):
        target = out.with_name(f'review{n}.json')
        invoke(geo,target,*opts)
        assert '静止相交候选 shell#1 / pin#1' in json.loads(target.read_bytes())['manual']


def test_cli_selects_clip_hashes_inputs_and_keeps_hit_times(resources, atlas):
    geo, animations, out = resources
    texture = geo.with_name('贴图.png')
    atlas.convert('RGBA').save(texture)
    inputs = dict(geo=geo, animations=animations, texture=texture)
    digests = {key: hashlib.sha256(path.read_bytes()).hexdigest() for key, path in inputs.items()}
    text = invoke(geo, out, '--texture', texture.name, '--animations', animations.name, '--clip', 'turn',
                  '--fps', 2, '--near', 0.02, '--hit', 0.4, '--hit', 0.5, code=1)
    report = json.loads(out.read_text(encoding='utf8'))
    assert report['model'] == 'geometry.sample' and report['sha256'] == digests
    assert report['near'] == 0.02 and report['fps'] == 2 and report['manual']
    assert 'coplanar' in text and report['faces'][0]['alpha'] == ['opaque', 'opaque']
    assert report['parts']['body#1']['center'] == [1, 1, 1]
    assert list(report['clips']) == ['turn'] and not report['skipped']
    turn = report['clips']['turn']
    assert turn['loop'] and turn['keys'] == [0, 0.3] and turn['hits'] == [0.4, 0.5]
    assert turn['curves']['body']['rotation'] == [[0, [0, 0, 0]], [0.3, [0, 15, 0]]]
    assert turn['frames'] == [0, 0.3, 0.4, 0.5, 1]
    assert set(turn['frames']) < set(turn['samples']) and not turn['risks']


def test_cli_distinguishes_exported_loop_aliases_from_one_shots(resources):
    geo, animations, out = resources
    modes = ['loop', 'true', 'false', 'play_once', False, 1]
    clips = {str(i): dict(animation_length=1, loop=mode, bones={}) for i, mode in enumerate(modes)}
    write_json(animations, dict(animations=clips))
    invoke(geo, out, '--animations', animations.name, code=1)
    scanned = json.loads(out.read_bytes())['clips']
    assert [scanned[name]['loop'] for name in clips] == [True, True, False, False, False, False]
    assert not any(clip['hold_on_last_frame'] for clip in scanned.values())


def test_cli_tracks_offset_through_parent_transform_and_marks_held_end(resources):
    geo, animations, out = resources
    body = geometry(dict(name='root'), dict(name='tip', parent='root', cubes=[cube([0, 0, 0], [2, 2, 2])]))
    write_json(geo, {'minecraft:geometry': [body]})
    hold = dict(animation_length=1, loop='hold_on_last_frame', bones={
        'root': dict(rotation={'0': [0, 0, 0], '1': [0, 90, 0]}),
        'tip': dict(position=[1, 0, 0]),
    })
    write_json(animations, dict(animations=dict(hold=hold)))
    invoke(geo, out, '--animations', animations.name, '--clip', 'hold', '--fps', 2,
           '--point', 'tip#1', 0, -1, 0)
    report = json.loads(out.read_bytes())
    clip = report['clips']['hold']
    assert clip['hold_on_last_frame'] and not clip['loop']
    point, = clip['points']
    assert point['part'] == 'tip#1' and point['offset'] == [0, -1, 0]
    assert len(point['positions']) == len(clip['samples'])
    assert point['positions'][0] == [2, 0, 1]
    assert point['positions'][-1] == [1, 0, -2]
    assert 'seam' not in point and 'relative' not in point
    assert point['span'][1:] == [0, 3]
    assert point['distance'] > math.dist(point['positions'][0], point['positions'][-1])


def test_work_face_separates_fixed_contact_point_from_normal_and_roll(resources):
    geo, animations, out = resources
    pad = cube([-2, 0, -1], [4, 2, 2])
    body = geometry(dict(name='arm'), dict(name='pad', parent='arm', cubes=[pad]))
    write_json(geo, {'minecraft:geometry': [body]})
    motion = dict(animation_length=1, bones={
        'arm': dict(rotation={'0': [0, 0, 0], '0.5': [180, 0, 0], '1': [180, 0, 0]}),
        'pad': dict(rotation={'0': [0, 0, 0], '0.5': [0, 0, 0], '1': [-180, 90, 0]})})
    write_json(animations, dict(animations=dict(press=motion)))
    invoke(geo, out, '--animations', animations.name, '--clip', 'press', '--hit', 0.25,
           '--point', 'pad#1', 0, -1, 0, '--work-face', 'pad#1', 'Y-', 0, -2, 0,
           '--work-face', 'pad#1', 'Y+', 0, -1, 0)
    clip = json.loads(out.read_bytes())['clips']['press']
    lower, upper = clip['work_faces']
    assert all(p == [0, 0, 0] for p in clip['points'][0]['positions'])
    assert len(lower['poses']) == len(clip['samples'])
    start, side, flipped, end = [lower['poses'][clip['samples'].index(t)] for t in (0, .25, .5, 1)]
    assert [p['angle_deg'] for p in (start, side, flipped, end)] == pytest.approx([0, 90, 180, 0])
    assert upper['poses'][0]['angle_deg'] == 180
    assert start['center'] == flipped['center'] == [0, 0, 0]
    assert start['corners'] != end['corners']
    assert sorted(c[1] for c in side['corners']) == pytest.approx([-1, -1, 1, 1])


@pytest.mark.parametrize('spec', [('pad#1', 'Y-', 0, 0, 0), ('pad#1', 'X+', 1, 0, 0),
                                  ('pad#1', 'bad', 1, 0, 0), ('missing#1', 'Y+', 0, 1, 0)])
def test_work_face_rejects_invalid_reference_or_missing_surface(spec):
    rig = model_audit.Rig(geometry(dict(name='pad', cubes=[cube([0, 0, 0], [2, 0, 2])])))
    with pytest.raises(ValueError):
        model_audit.work_face(rig, *spec)


def test_cli_relative_motion_and_seam_use_equal_windows_without_changing_geometry(resources):
    geo, animations, out = resources
    body = geometry(dict(name='base', cubes=[cube([-1, -1, -1], [2, 2, 2])]),
                    dict(name='tip', parent='base', cubes=[cube([5, -1, -1], [2, 2, 2])]))
    write_json(geo, {'minecraft:geometry': [body]})
    flap = dict(animation_length=1.1, loop=True, bones={
        'base': dict(position={'0': [0, 0, 0], '1.1': [0, 11, 0]}),
        'tip': dict(position={'0': [0, 0, 0], '0.55': [0, 0, 5.5], '1.1': [0, 0, 0]}),
    })
    write_json(animations, dict(animations=dict(flap=flap)))
    args = ('--animations', animations.name, '--clip', 'flap', '--fps', 4, '--hit', 0.01, '--hit', 1.09)
    baseline = out.with_name('baseline.json')
    invoke(geo, baseline, *args)
    invoke(geo, out, *args, '--point', 'tip#1', 0, 0, 1, '--point', 'base#1', 0, 1, 0,
           '--relative-to', 'base#1', 0, 1, 0)
    report = json.loads(out.read_bytes())
    clip = report['clips']['flap']
    assert clip.pop('relative_to') == dict(part='base#1', offset=[0, 1, 0])
    tip, base = clip.pop('points')
    assert report == json.loads(baseline.read_bytes())
    assert tip['span'] == [0, 11, 5.5] and tip['seam']['gap'] == 11
    assert tip['distance'] == pytest.approx(11*math.sqrt(2))
    relative = tip['relative']
    assert relative['positions'][clip['samples'].index(0.55)] == [6, -1, 6.5]
    assert relative['span'] == [0, 0, 5.5] and relative['distance'] == 11
    assert relative['seam'] == dict(dt=0.25, gap=0, velocity_in=[0, 0, -10],
                                    velocity_out=[0, 0, 10], velocity_delta=20)
    assert base['relative']['distance'] == 0 and base['relative']['seam']['velocity_delta'] == 0


def test_short_loop_uses_composed_motion_before_point_statistics():
    rig = model_audit.Rig(geometry(dict(name='parent'), dict(name='child', parent='parent',
                                cubes=[cube([4, -1, -1], [2, 2, 2])])))
    clip = dict(animation_length=0.1, loop='loop', bones={
        'parent': dict(rotation={'0': [0, 0, 0], '0.1': [0, 90, 0]}),
        'child': dict(rotation={'0': [0, 0, 0], '0.1': [0, -90, 0]}),
    })
    result = model_audit.scan_clip(rig, clip, 1, [], {}, points=[(0, model_audit.vector([1, 0, 0]))])
    point, = result['points']
    assert point['span'] == [0, 0, 0] and point['distance'] == 0
    assert point['seam']['dt'] == 0.05 and point['seam']['velocity_delta'] == 0


@pytest.mark.parametrize('args', [(), ('--point', 'body#1', 0, 0, 0)])
def test_cli_rejects_missing_point_or_unknown_reference(resources, args):
    geo, animations, out = resources
    error = invoke(geo, out, '--animations', animations.name, '--clip', 'turn', *args,
                   '--relative-to', 'missing#1', 0, 0, 0, code=2)
    assert ('未知测点方盒' if args else '--relative-to 需要 --point') in error
    assert not out.exists()


def test_cli_samples_short_channel_tail_while_another_channel_keeps_moving(resources):
    geo, animations, out = resources
    body = geometry(dict(name='body', cubes=[cube([-1, -1, -1], [2, 2, 2])]))
    write_json(geo, {'minecraft:geometry': [body]})
    move = dict(animation_length=1, bones=dict(body=dict(
        position={'0': [0, 0, 0], '0.9': [0, 1, 0]}, rotation={'0': [0, 0, 0], '1': [0, 5, 0]})))
    write_json(animations, dict(animations=dict(move=move)))
    invoke(geo, out, '--animations', animations.name, '--clip', 'move', '--fps', 1,
           '--point', 'body#1', 1, 0, 0)
    clip = json.loads(out.read_bytes())['clips']['move']
    assert clip['animation_length'] == 1 and not clip['hold_on_last_frame']
    assert clip['curves']['body']['position'][-1] == [0.9, [0, 1, 0]]
    assert clip['frames'] == [0, 0.9, 1] and clip['samples'][-3:] == [0.9, 0.95, 1]
    points = clip['points'][0]['positions'][-3:]
    assert all(y == 1 for x, y, z in points) and points[0][2] > points[1][2] > points[2][2]


def test_cli_rejects_unbound_probe_without_writing_report(resources):
    geo, animations, out = resources
    error = invoke(geo, out, '--animations', animations.name, '--clip', 'turn',
                   '--point', 'unknown#1', 0, 0, 0, code=2)
    assert '未知测点方盒' in error
    assert not out.exists()


def test_cli_large_finite_probe_keeps_report_valid(resources):
    geo, animations, out = resources
    invoke(geo, out, '--animations', animations.name, '--clip', 'turn',
           '--point', 'body#1', 1.7e308, 0, 0, code=1)
    point, = json.loads(out.read_bytes())['clips']['turn']['points']
    assert point['positions'][0][0] == 1.7e308


def test_cli_skips_unsupported_clips_without_losing_valid_result(resources):
    geo, animations, out = resources
    clips = json.loads(animations.read_bytes())['animations']
    bad = dict(
        arguments={'0':dict(vector=[0,0,0],easing='easeInQuad',easingArgs=[2])},
        easing={'0': [0, 0, 0], '1': dict(vector=[0, 1, 0], easing='customEase')},
        spline={'0': dict(vector=[0, 1, 0], lerp_mode='catmullrom')},
        expression=['query.anim_time', 0, 0],
        duplicate={'0': [0, 0, 0], '0.0': [0, 1, 0]},
        late={'0': [0, 0, 0], '1.1': [0, 1, 0]},
        missing_start={'0.1': [0, 0, 0]},
    )
    for name, track in bad.items():
        clips[name] = dict(animation_length=1, bones=dict(body=dict(rotation=track)))
    clips['orphan'] = dict(animation_length=1, bones=dict(unknown=dict(position=[0, 0, 0])))
    clips['scale'] = dict(animation_length=1, bones=dict(body=dict(scale=[1, 1, 1])))
    clips['boolean_length'] = dict(animation_length=True, bones={})
    clips['string_length'] = dict(animation_length='1', bones={})
    write_json(animations, dict(animations=clips))
    text = invoke(geo, out, '--animations', animations.name, code=1)
    report = json.loads(out.read_bytes())
    assert set(report['clips']) == {'turn', 'idle'}
    assert set(report['skipped']) == set(bad) | {'orphan', 'scale', 'boolean_length', 'string_length'}
    assert '首键在 0.1 秒' in report['skipped']['missing_start'] and '目标后端' in report['skipped']['missing_start']
    assert 'customEase' in report['skipped']['easing'] and 'catmullrom' in report['skipped']['spline']
    assert '未覆盖' in text


def test_cli_scans_geo_plane_and_other_boxes_and_preserves_existing_report(resources):
    geo, _, out = resources
    data = json.loads(geo.read_bytes())
    data['minecraft:geometry'][0]['bones'][0]['cubes'].insert(0, cube([0, 0, 0], [0, 1, 1]))
    write_json(geo, data)
    invoke(geo, out, code=1)
    before = out.read_bytes()
    report = json.loads(before)
    assert not report['notes'] and report['blockers']==['surface']
    assert report['parts']['body#1']['plane']=={'-X':'unknown','+X':'unknown'}
    assert [r['pair'] for r in report['faces'] if r['kind']=='coplanar']==[
        ['body#1','body#2'],['body#2','body#3']]
    assert '新文件名' in invoke(geo, out, '--near', 1, code=2)
    assert out.read_bytes() == before


def test_crossing_planes_and_solid_require_review_not_thickening(resources):
    geo, _, out = resources
    parts = [cube([-1,-1,0],[2,2,0],rotation=[0,35,0]),cube([0,-1,-1],[0,2,2]),cube([-.5]*3,[1]*3)]
    write_json(geo,{'minecraft:geometry':[geometry(dict(name='body',cubes=parts))]})
    invoke(geo,out,'--suggest')
    report = json.loads(out.read_bytes())
    assert not report['blocked'] and not report['faces'] and not report['repair']['steps']
    assert [s for s in report['manual'] if '候选' in s]==[
        f'静止相交候选 body#{a} / body#{b}' for a,b in [(1,2),(1,3),(2,3)]]


@pytest.mark.parametrize('direction,code', [('north',1),('south',0)])
def test_geo_plane_motion_checks_between_frames_and_distinguishes_opposed(resources,direction,code):
    geo, animations, out = resources
    sheet = cube([-1,-1,-1],[2,2,0],uv={direction:dict(uv=[0,0],uv_size=[2,2])})
    body = geometry(dict(name='box',cubes=[cube([-2,-2,0],[4,4,2])]),dict(name='wing',cubes=[sheet]))
    write_json(geo,{'minecraft:geometry':[body]})
    clip = dict(animation_length=1,bones=dict(wing=dict(position={'0':[0,0,0],'1':[0,0,2]})))
    write_json(animations,dict(animations=dict(move=clip)))
    invoke(geo,out,'--animations',animations.name,'--fps',1,code=code)
    report = json.loads(out.read_bytes())
    motion = report['clips']['move']
    assert not report['faces'] and not report['notes'] and report['blocked']==bool(code)
    assert bool(motion['faces'])==bool(code) and bool(motion['opposed'])!=bool(code)
    hit, = motion['faces'] or motion['opposed']
    assert hit['times']==[.5] and hit['pair']==['box#1','wing#1'] and motion['frames']==[0,1]
    assert {r['kind'] for r in motion['risks']}=={'center','obb'}


def test_ineffective_plane_geometry_does_not_silently_pass(resources):
    geo, _, out = resources
    parts = [cube([0]*3,[1,0,0]),cube([0]*3,[0]*3),cube([0]*3,[2,2,0],uv={'up':{}}),
             cube([0]*3,[1,1,1],inflate=-.5),cube([0]*3,[1,2,2],inflate=-.5),cube([0]*3,[1]*3,uv={})]
    write_json(geo,{'minecraft:geometry':[geometry(dict(name='body',cubes=parts))]})
    invoke(geo,out,code=1)
    report = json.loads(out.read_bytes())
    assert report['blocked'] and report['blockers']==['coverage'] and len(report['notes'])==5
    assert list(report['parts'])==['body#5'] and report['parts']['body#5']['half']==[0,.5,.5]


@pytest.mark.parametrize('data,source', [
    (dict(elements=[dict(type='mesh',uuid='a')],outliner=['a']),'/elements/0'),
    ({'minecraft:geometry':[geometry(dict(name='body',poly_mesh={'polys':[]}))]},'poly_mesh'),
    ({'minecraft:geometry':[geometry(dict(name='body',poly_mesh={}))]},'poly_mesh'),
    (dict(loader='example:mesh'),'加载器'),
])
def test_uncovered_only_is_blocked_not_a_spurious_clean_scan(tmp_path,data,source):
    model, out = tmp_path/'model.json',tmp_path/'scan.json'
    write_json(model,data)
    text = invoke(model,out,'--suggest',code=1)
    report = json.loads(out.read_bytes())
    assert report['blocked'] and report['blockers']==['coverage'] and not report['parts']
    assert source in report['notes'][0] and source in text and '等效检查与独立渲染' in text
    assert not report['repair']['steps'] and '未发现阻断性重面' not in text


def test_mesh_does_not_hide_other_risks_or_allow_partial_fix(tmp_path):
    model, out, fixed = tmp_path/'item.bbmodel',tmp_path/'scan.json',tmp_path/'copy.bbmodel'
    panel = {'from':[0,0,0],'to':[1,1,0],'faces':{'north':{'texture':0}}}
    data = dict(elements=[panel | dict(uuid='a'),dict(type='mesh',uuid='m'),panel | dict(uuid='b')],
                outliner=['a','m','b'])
    write_json(model,data)
    original = model.read_bytes()
    invoke(model,out,'--blockbench-mcp','absent','--fix',fixed.name,code=1)
    report = json.loads(out.read_bytes())
    assert report['blocked'] and set(report['blockers'])=={'coverage','surface'}
    assert '/elements/1' in report['notes'][0] and report['faces'][0]['kind']=='coplanar'
    assert {p['path'] for p in report['parts'].values()}=={'/elements/0','/elements/2'}
    assert not report['repair']['steps'] and model.read_bytes()==original and not fixed.exists()


def test_repair_must_not_move_relative_resources_out_of_directory(resources):
    geo, _, out = resources
    fixed = geo.parent/'other'/'fixed.json'
    fixed.parent.mkdir()
    assert '同目录' in invoke(geo,out,'--fix',fixed,code=2)
    assert not fixed.exists() and not out.exists()


@pytest.mark.parametrize('args', [('--hit', 0.2), ('--clip', 'turn'), ('--fps', 0), ('--near', 'nan'), ('--near',0)])
def test_cli_rejects_invalid_options(resources, args):
    geo, _, out = resources
    error = invoke(geo, out, *args, code=2)
    if args[0] in ('--fps', '--near'):
        assert '--fps 须为 1–240' in error and '--near' in error and '0.01' in error and '模型单位' in error
    else:
        assert '--clip 需要 --animations' in error
    assert not out.exists()


@pytest.mark.parametrize('gap,code', [(0,1),(0.005,1),(0.1,0)])
def test_java_rotated_flat_face_gate(tmp_path, gap, code):
    model, out = tmp_path/'block.json', tmp_path/'report.json'
    rotation = dict(axis='z',angle=45,origin=[0,0,0],rescale=True)
    elements = [{'from':[0,0,z],'to':[1,1,z],'faces':{'north':{'texture':'#a'}},'rotation':rotation}
                for z in (0,gap)]
    write_json(model,dict(elements=elements))
    invoke(model,out,code=code)
    report = json.loads(out.read_bytes())
    assert report['blocked'] == bool(code) and report['format']=='java'
    if code:
        assert report['faces'][0]['area']==pytest.approx(2)


@pytest.mark.parametrize('texture,code', [(0,1),(None,0)])
def test_bbmodel_group_rotation_and_disabled_face(tmp_path,texture,code):
    model, out = tmp_path/'item.bbmodel', tmp_path/'report.json'
    a = {'uuid':'a','from':[0,0,0],'to':[1,1,1],'faces':{'east':{'texture':0}}}
    b = {'uuid':'b','from':[0,-1,0],'to':[1,0,1],'faces':{'down':{'texture':texture},'north':{'texture':0}}}
    write_json(model,dict(elements=[a,b],groups=[dict(uuid='g',rotation=[0,0,90])],
                          outliner=['a',dict(uuid='g',children=['b'])]))
    invoke(model,out,code=code)
    report = json.loads(out.read_bytes())
    assert report['blocked']==bool(code) and report['format']=='bbmodel'


def test_motion_only_overlap_blocks_delivery(resources):
    geo, animations, out = resources
    body = geometry(dict(name='base',cubes=[cube([0,0,0],[1,1,1])]),
                    dict(name='tip',cubes=[cube([2,0,0],[1,1,1])]))
    write_json(geo,{'minecraft:geometry':[body]})
    clip = dict(animation_length=1,bones=dict(tip=dict(position={'0':[0,0,0],'1':[-4,0,0]})))
    write_json(animations,dict(animations=dict(move=clip)))
    invoke(geo,out,'--animations',animations.name,code=1)
    report = json.loads(out.read_bytes())
    assert not report['faces'] and report['blocked']
    assert any(0.5 in f['times'] for f in report['clips']['move']['faces'])


@pytest.mark.parametrize('suffix,bb',[('.bbmodel',True),('.json',True),('.json',False)])
def test_offline_repair_preserves_source_and_identifies_duplicate_names(tmp_path,suffix,bb):
    model, out, fixed = tmp_path/('item'+suffix), tmp_path/'scan.json', tmp_path/('fixed'+suffix)
    a = {'from':[0,0,0],'to':[2,2,2],'name':'同名','faces':{'north':{'uv':[0,0,2,2],'texture':'#a'}}}
    b = a | {'from':[1,1,0],'to':[3,3,1]}
    data = dict(elements=[a,b])
    if bb:
        a.update(uuid='base')
        b.update(uuid='detail')
        data.update(outliner=['detail','base'])
    write_json(model,data)
    original = model.read_bytes()
    if bb:
        for flags in ([], ['--blockbench-mcp','present']):
            assert '原生工具' in invoke(model,out,*flags,'--fix',fixed.name,code=2)
            assert not out.exists() and not fixed.exists() and model.read_bytes()==original
        preview = tmp_path/'suggestion.json'
        invoke(model,preview,'--blockbench-mcp','present','--suggest',code=1)
        plan = json.loads(preview.read_bytes())['repair']
        assert plan['steps'] and not plan['written'] and model.read_bytes()==original
    flags = ['--blockbench-mcp','absent'] if bb else []
    invoke(model,out,*flags,'--fix',fixed.name)
    report = json.loads(out.read_bytes())
    step, = report['repair']['steps']
    assert step['path']=='/elements/1' and step['uuid']==b.get('uuid')
    assert report['parts'][step['target']]['name']=='同名'
    assert model.read_bytes()==original
    if bb:
        assert report['repair']['steps']==plan['steps']
    assert report['repair']['written'] and report['repair']['verified']
    assert json.loads(fixed.read_bytes())==data | {'elements':[a,b | step['after']]}
    invoke(fixed,tmp_path/'recheck.json','--check')


def test_trial_respects_java_block_project_constraints_without_limiting_free():
    panel = {'from':[31,0,0],'to':[32,1,1],'rotation':[0,0,0],
             'faces':{'east':dict(uv=[0,0,1,1],texture=0)}}
    data = dict(meta=dict(model_format='java_block'),elements=[panel])
    part = dict(path='/elements/0',uuid='a',half=[0.5]*3,locked=False)
    report = dict(format='bbmodel',near=0.01,parts={'a':part})
    face = dict(pair=['a'],faces=['+X'],gap=0)

    def positions():
        return [s['after']['to'][0] for s in model_audit.translations(report,data,face)]

    assert positions()==[31.989]
    panel['faces']['east']['cullface']='east'
    assert positions()==[]
    panel['faces']['east']=dict(texture=0)
    assert positions()==[]
    del panel['faces']
    panel['box_uv']=True
    assert positions()==[]
    data['meta']['model_format']='free'
    assert positions()==[32.011,31.989]


def test_geo_suggestion_matches_verified_copy_with_all_clips(resources):
    geo,animations,out = resources
    args = ['--animations',animations.name]
    invoke(geo,out,*args,'--suggest',code=1)
    plan = json.loads(out.read_bytes())['repair']
    assert not plan['written'] and plan['steps'][0]['path']=='/minecraft:geometry/0/bones/0/cubes/1'
    fixed, result = geo.with_name('fixed.geo.json'),geo.with_name('verified.json')
    invoke(geo,result,*args,'--fix',fixed.name)
    repair = json.loads(result.read_bytes())['repair']
    assert repair['steps']==plan['steps'] and repair['sha256']==hashlib.sha256(fixed.read_bytes()).hexdigest()
    invoke(geo,geo.with_name('again.json'),'--fix',fixed.name,code=2)
    assert repair['sha256']==hashlib.sha256(fixed.read_bytes()).hexdigest()


def test_report_cannot_write_a_blockbench_project(resources):
    geo,_,out = resources
    project = out.with_suffix('.BBMODEL')
    assert '检查报告' in invoke(geo,project,code=2)
    assert not project.exists()


def test_no_partial_copy_when_locked_group_blocks_second_repair(tmp_path):
    model,out,fixed = tmp_path/'item.bbmodel',tmp_path/'scan.json',tmp_path/'fixed.bbmodel'
    elements = [{'from':[x,0,0],'to':[x+1,1,1],'uuid':key,'faces':{'north':{'texture':0}}}
                for x,key in zip([0,0,4,4],'abcd')]
    write_json(model,dict(elements=elements,outliner=['a','b',dict(locked=True,children=['c','d'])]))
    invoke(model,out,'--blockbench-mcp','absent','--fix',fixed.name,code=1)
    plan = json.loads(out.read_bytes())['repair']
    assert plan['steps'] and plan['reason'] and not fixed.exists()


def test_trial_rejects_new_near_face_and_tries_reverse(resources):
    geo,_,out = resources
    data = json.loads(geo.read_bytes())
    cubes = data['minecraft:geometry'][0]['bones'][0]['cubes']
    cubes.append(cube([1.5,1.5,-0.015],[1,1,1.4]))
    write_json(geo,data)
    invoke(geo,out,'--suggest',code=1)
    step, = json.loads(out.read_bytes())['repair']['steps']
    assert step['target']=='body#2' and step['after']['origin'][2]>0


@pytest.mark.parametrize('bad', ['broken_geo', 'multiple', 'clip', 'texture'])
def test_cli_rejects_invalid_resources(resources, bad):
    geo, animations, out = resources
    args = []
    if bad == 'broken_geo':
        geo.write_bytes(b'{')
    elif bad == 'multiple':
        data = json.loads(geo.read_bytes())
        data['minecraft:geometry'] *= 2
        write_json(geo, data)
    elif bad == 'clip':
        args = ['--animations', animations.name, '--clip', 'missing']
    else:
        texture = geo.with_name('size.png')
        pytest.importorskip('PIL.Image').new('RGBA', (16, 16)).save(texture)
        args = ['--texture', texture.name]
    message = invoke(geo, out, *args, code=2)
    if bad == 'texture':
        assert all(s in message for s in ('16×16', '32×32', '1:1', '另验原图透明度'))
    assert not out.exists()
