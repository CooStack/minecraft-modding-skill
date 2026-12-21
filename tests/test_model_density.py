import base64
from io import BytesIO
import json
import subprocess
import sys

import pytest

from scripts.mc1211_build_kb import write_json

Image = pytest.importorskip('PIL.Image')
pytest.importorskip('numpy')
pytest.importorskip('shapely')
from scripts import model_density


def compare(tmp_path,a,b,code,pixels=(32,16)):
    paths = tmp_path/'a.json',tmp_path/'b.json'
    args = [sys.executable,'-B','-X','utf8',model_density.__file__,*paths]
    for key,path,data,size in zip('ab',paths,[a,b],[(32,16),pixels]):
        write_json(path,data)
        texture = path.with_suffix('.png')
        Image.new('RGBA',size).save(texture)
        args.extend(['--texture-'+key,texture])
    result = subprocess.run(args,encoding='utf8',capture_output=True)
    assert result.returncode==code, (result.stdout,result.stderr)
    assert 'Traceback' not in result.stderr
    return result.stdout+result.stderr


def geo(uv):
    return {'minecraft:geometry':[dict(description=dict(identifier='sample',texture_width=16,texture_height=16),
                                       bones=[dict(name='root',cubes=[dict(origin=[0]*3,size=[2,4,1],uv=uv)])])]}


def java(*widths):
    return dict(elements=[{'from':[0]*3,'to':[2,4,1],'faces':{'north':dict(texture='#a',uv=[0,0,w,4])}} for w in widths])


def test_box_and_rotated_bb_face(tmp_path):
    bb = java(2)
    bb.update(resolution=dict(width=16,height=16),outliner=[])
    bb['elements'][0]['faces']['north'].update(uv=[4,0,0,2],texture=0,rotation=90)
    text = compare(tmp_path,geo([0,0]),bb,0)
    assert 'faces=6 U=2/2/2 V=1/1/1' in text and 'faces=1 U=2/2/2 V=1/1/1' in text


def test_geo_signed_uv(tmp_path):
    compare(tmp_path,geo(dict(north=dict(uv=[2,4],uv_size=[-2,-4]))),java(2),0)


@pytest.mark.parametrize('size', [[2,4,0], [2,0,4], [0,4,2]])
def test_flat_box_density_uses_only_real_surfaces(tmp_path, size):
    plane = geo([0,0])
    plane['minecraft:geometry'][0]['bones'][0]['cubes'][0]['size'] = size
    assert 'faces=2 U=2/2/2 V=1/1/1' in compare(tmp_path, plane, java(2), 0)
    # 隐式盒式 UV 可计算密度，逐面像素统计仍需核对实际展开。
    report = face_report(tmp_path, plane, '--texture', tmp_path/'a.png', code=2)
    assert not report['faces'] and len(report['gaps']) == 2


def test_same_median_different_distribution(tmp_path):
    assert '联合分布' in compare(tmp_path,java(1,2,3),java(2),1)


def test_canvas_and_pixels_independent_of_density(tmp_path):
    b = geo([0,0])
    b['minecraft:geometry'][0]['description']['texture_width']=32
    assert '逻辑画布 实际像素' in compare(tmp_path,java(2),b,1,(64,16))


def test_resolution_lock_checks_every_face_axis_and_rotation(tmp_path):
    path,texture = tmp_path/'model.json',tmp_path/'atlas.png'
    def check(data,x,code,size=(256,256)):
        write_json(path,data)
        Image.new('RGBA',size).save(texture)
        result = subprocess.run([sys.executable,'-B','-X','utf8',model_density.__file__,path,
                                 '--expect-x',str(x),'--texture',texture],capture_output=True,encoding='utf8')
        assert result.returncode==code, (result.stdout,result.stderr)
        return result.stdout
    data = java(0.125,0.125,0.125)
    for element in data['elements']:
        element['faces']['north']['uv'][3] = 0.25
    check(data,16,0)
    data['elements'][1]['faces']['north']['uv'][2] = 0.25
    assert 'U=32x V=16x' in check(data,16,1)
    turned = java(2)
    turned['elements'][0]['faces']['north'].update(rotation=90,uv=[3,0,0,3])
    check(turned,24,0,(32,16))
    check(turned,32,1,(32,16))
    check({'parent':'item/generated'},16,2)
    meta = texture.with_suffix('.png.mcmeta')
    write_json(meta,{'texture':{'blur':False}})
    check(turned,24,0,(32,16))
    write_json(meta,{'animation':{}})
    check(turned,24,2,(32,16))


@pytest.mark.parametrize('bad',[geo([15,15]),geo(dict(north=dict(uv=[0,0]))),java(0),dict(parent='item/generated')])
def test_unknown_never_passes(tmp_path,bad):
    assert '无法比较' in compare(tmp_path,java(2),bad,2)


def test_bad_uv_reports_affected_face_and_canvas(tmp_path):
    text = compare(tmp_path,java(2),java(2,17),2)
    assert 'root#2.north' in text and '16×16' in text
    text = compare(tmp_path,java(2),geo(dict(north=dict(uv=[0,0]))),2)
    assert '缺少必需字段' in text and 'uv_size' in text


def face_report(tmp_path,data,*args,code=0):
    model = tmp_path/('sample.bbmodel' if 'resolution' in data else 'sample.json')
    write_json(model,data)
    result = subprocess.run([sys.executable,'-B','-X','utf8',model_density.__file__,'--faces',model,*args],
                            encoding='utf8',capture_output=True)
    assert result.returncode==code, (result.stdout,result.stderr)
    return json.loads(result.stdout)


def test_saved_box_faces_and_embedded_pixels(tmp_path):
    image = Image.new('RGBA',(32,16),'black')
    image.paste('red',(4,3,6,6))
    image.paste('blue',(6,3,8,6))
    image.paste('white',(0,0,4,1))
    buf = BytesIO()
    image.save(buf,format='PNG')
    texture = dict(source='data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode())
    bb = dict(resolution=dict(width=16,height=16),textures=[texture],outliner=[],meta=dict(box_uv=True),
              elements=[{'name':'shell','from':[0,0,0],'to':[2.5,3,1], 'faces':{
                  'north':dict(texture=0,uv=[4,3,2,6],rotation=90),
                  'south':dict(texture=0,uv=[0,0,2,3]),'east':dict(texture=None)}}])
    report = face_report(tmp_path,bb)
    assert report['pixels']==[32,16] and report['logical']==[16,16] and not report['gaps']
    first,second = report['faces']
    assert first['name']=='shell' and first['rotation']==90 and first['uv']==[4,3,2,6]
    assert first['surface_uv']==[3,2.5] and first['reverse_uv']==[True,False]
    assert first['density']==pytest.approx([4/3,3/2.5])
    assert second['density']==pytest.approx([4/2.5,1])
    assert first['rect']==[4,3,8,6] and first['visible']==12 and first['transparent']==0
    assert first['pattern']=='vertical' and first['rows']==1 and first['columns']==first['colors']==2
    assert second['pattern']=='horizontal' and second['rows']==2 and second['columns']==1
    assert 'faces=2' in compare(tmp_path,bb,bb,0)


def test_unbound_preview_does_not_hide_visible_faces_or_pass_lock(tmp_path):
    texture = tmp_path/'actual.png'
    Image.new('RGBA',(16,16),'red').save(texture)
    bb = java(1,2)
    bb.update(resolution=dict(width=16,height=16),outliner=[])
    preview, sleeve = bb['elements']
    preview['name'] = sleeve['name'] = 'arm'
    preview['faces'] = dict(north=dict(texture=False),south=dict(texture=False),east=dict(texture=None))
    sleeve['faces']['north']['texture'] = 0
    report = face_report(tmp_path,bb,'--texture',texture,code=2)
    gap, = report['gaps']
    assert gap['path']=='/elements/0' and '未绑定' in gap['reason']
    face, = report['faces']
    assert face['path']=='/elements/1' and face['density']==[1,1]
    with pytest.raises(ValueError,match='texture'):
        model_density.measure(tmp_path/'sample.bbmodel',texture)


def test_hidden_rgb_and_exact_repeats(tmp_path):
    texture = tmp_path/'actual.png'
    image = Image.new('RGBA',(16,16))
    image.paste((255,0,0,0),(0,0,2,4))
    for x in (0,2,4):
        image.putpixel((x,0),(0,255,0,128))
    image.paste('green',(6,0,8,4))
    image.save(texture)
    model = java(2,2,2,2,2)
    for e,x in zip(model['elements'],(0,2,4,6,8)):
        e['faces']['north']['uv']=[x,0,x+2,4 if x!=4 else 3]
    a,b,c,d,e = face_report(tmp_path,model,'--texture',texture)['faces']
    assert a['sha256']==b['sha256']!=c['sha256'] and a['repeats']==b['repeats']==2
    assert a['visible']==1 and a['transparent']==7 and a['colors']==1 and a['pattern']=='masked'
    assert d['pattern']=='solid' and e['pattern']=='transparent' and not e['colors']


def test_face_mapping_gaps(tmp_path):
    texture = tmp_path/'actual.png'
    Image.new('RGBA',(32,16),'red').save(texture)
    report = face_report(tmp_path,java(2,1.25),'--texture',texture,code=2)
    assert len(report['faces'])==1 and '实际像素' in report['gaps'][0]['reason']
    assert report['gaps'][0]['path']=='/elements/1'
    assert '--texture' in face_report(tmp_path,java(2),code=2)['gaps'][0]['reason']
    report = face_report(tmp_path,geo(dict(north=dict(uv=[2,4],uv_size=[-2,-4]))),'--texture',texture)
    assert report['faces'][0]['rect']==[0,0,4,4]
    assert report['faces'][0]['reverse_uv']==[True,True] and report['faces'][0]['density']==[2,1]
