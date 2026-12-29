import pytest

pytest.importorskip('PIL')
from scripts.mc_pixels import draw, study


def test_enclosed_transparency():
    icon = draw(['.xxx..','x..xx.','xxxx..','x...xx'],{'x':'#ffaabb80'})
    original = icon.tobytes()
    result = study(icon)
    assert result['enclosed_count']==2
    assert result['enclosed_xy']==[(1,1),(2,1)]
    assert icon.tobytes()==original


def test_open_and_large_masks():
    assert study(draw(['xxx','x.x','x.x'],{'x':'red'}))['enclosed_count']==0
    large = draw(['x'*65,'x'+'.'*63+'x','x'*65],{'x':'red'})
    assert 'enclosed_count' not in study(large)


def test_enclosed_output_is_bounded():
    result = study(draw(['x'*20,'x'+'.'*18+'x','x'*20],{'x':'black'}))
    assert result['enclosed_count']==18 and len(result['enclosed_xy'])==16


@pytest.mark.parametrize('rows,margins,offset', [
    (['.x..','xxx.','.x..','....'], (0,0,1,1), (-0.5,-0.5)),
    (['..xx..','.xxxx.','..xx..'], (1,0,1,0), (0,0)),
    (['......','..xxx.','..xxx.'], (2,1,1,0), (0.5,0.5)),
    (['xxxxx','xxxxx'], (0,0,0,0), (0,0)),
])
def test_original_canvas_placement(rows,margins,offset):
    icon=draw(rows,{'x':'#72c9da60'})
    result=study(icon)
    assert result['margins_ltrb']==margins
    assert result['bounds_offset']==offset
    assert 'verdict' not in result


def test_transparent_canvas_has_no_position():
    result=study(draw(['...','...'],{}))
    assert result['bounds'] is None and 'bounds_offset' not in result and 'margins_ltrb' not in result
