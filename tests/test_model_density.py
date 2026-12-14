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


def test_same_median_different_distribution(tmp_path):
    assert '联合分布' in compare(tmp_path,java(1,2,3),java(2),1)


def test_canvas_and_pixels_independent_of_density(tmp_path):
    b = geo([0,0])
    b['minecraft:geometry'][0]['description']['texture_width']=32
    assert '逻辑画布 实际像素' in compare(tmp_path,java(2),b,1,(64,16))


@pytest.mark.parametrize('bad',[geo([15,15]),geo(dict(north=dict(uv=[0,0]))),java(0),dict(parent='item/generated')])
def test_unknown_never_passes(tmp_path,bad):
    assert '无法比较' in compare(tmp_path,java(2),bad,2)
