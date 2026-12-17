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
