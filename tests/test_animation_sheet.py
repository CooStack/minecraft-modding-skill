import hashlib
import json
import subprocess
import sys

import pytest

from scripts import animation_sheet

Image = pytest.importorskip('PIL.Image', minversion='10.1')


def run(*args, fails=False):
    result = subprocess.run([sys.executable, '-B', '-X', 'utf8', animation_sheet.__file__, *map(str, args)],
                            capture_output=True, encoding='utf-8')
    assert result.returncode == (2 if fails else 0), result.stderr
    assert 'Traceback' not in result.stderr
    return result.stderr if fails else result.stdout


def sample(folder, revision='a', count=5, views=('front', 'side', 'rear'), loop=False):
    folder.mkdir()
    frames = []
    for i in range(count):
        images = {}
        for j, view in enumerate(views):
            name = f'{view}-{i}.png'
            image = Image.new('RGB', (32, 32), (i, 30 + j, 40))
            image.paste((100 + i, 60 + j, ord(revision)), (0, 0, 12, 12))
            image.save(folder / name)
            images[view] = name
        frames.append(dict(time=i / 20, key=i == 0, hit=i == 2, images=images,
                           risks=['wing#2 → hull#1'] if i == 2 else []))
    clip = dict(model='geometry.glider', revision=revision, clip='animation.glider.turn', fps=20, loop=loop,
                cameras={view: dict(yaw=90 * i) for i, view in enumerate(views)}, frames=frames[::-1])
    path = folder / 'manifest.json'
    path.write_text(json.dumps(clip, ensure_ascii=False), encoding='utf8')
    return path


def read(path):
    return json.loads(path.read_text(encoding='utf8'))


def test_zoom_compare_and_trace(tmp_path):
    before, after = sample(tmp_path / '前'), sample(tmp_path / '后', 'b')
    out = tmp_path / 'review'
    run(before, '--out', out, '--after', after, '--crop', 'front', 0, 0, 12, 12)
    index = read(out / 'index.json')
    assert [p['kind'] for p in index['pages']] == ['sequence'] * 3 + ['zoom', 'compare']
    zoom, compare = index['pages'][-2:]
    assert zoom['views'] == ['front', 'side', 'rear'] and zoom['frames'] == list(range(5))
    assert zoom['focus'] == compare['focus'] == 2
    assert index['sources'][0]['frames'][2]['risks'] == ['wing#2 → hull#1']
    assert (out / index['sources'][1]['manifest']).resolve() == after
    with Image.open(out / compare['file']) as page:
        assert list(page.size) == compare['size']
        assert page.getpixel((130, 190)) == (2, 30, 40)
        for i in range(5):
            x = 130 + (i + 1) * 262
            assert page.getpixel((x, 190)) == (100 + i, 60, ord('a'))
            assert page.getpixel((x, 480)) == (100 + i, 60, ord('b'))
            assert page.getpixel((x, 770)) == (i, 31, 40)
    run(out / 'index.json', '--reviewed', 4, 5)
    assert read(out / 'index.json')['coverage']['reviewed'] == 0


def test_compare_risk_marks_are_source_specific(tmp_path):
    before = sample(tmp_path / '前', views=('front',))
    after = sample(tmp_path / '后', 'b', views=('front',))
    data = read(after)
    data['frames'][2]['risks'] = []
    data['frames'][1]['risks'] = ['flap#1 → hull#1']
    after.write_text(json.dumps(data, ensure_ascii=False), encoding='utf8')
    out = tmp_path / 'review'
    run(before, '--out', out, '--after', after)
    compare = read(out / 'index.json')['pages'][-1]
    with Image.open(out / compare['file']) as page:
        header = page.crop((0, 0, page.width, 70))
        for x, before_risk, after_risk in [(792, True, False), (1054, False, True)]:
            for y, risk in [(326, before_risk), (616, after_risk)]:
                caption = page.crop((x, y, x + 256, y + 28))
                assert any(rgb == (255, 210, 117) for _, rgb in caption.getcolors(256 * 28)) == risk
    data['frames'][2]['risks'] = ['probe#1 → hull#1']
    after.write_text(json.dumps(data, ensure_ascii=False), encoding='utf8')
    run(before, '--out', tmp_path / 'changed', '--after', after)
    with Image.open(tmp_path / 'changed' / compare['file']) as page:
        mid = page.width // 2
        for box, same in [((0, 0, mid, 70), True), ((mid, 0, page.width, 70), False)]:
            assert (header.crop(box).tobytes() == page.crop(box).tobytes()) == same


def test_blind_pixels_independent_of_names_and_marks(tmp_path):
    path = sample(tmp_path / 'clip', views=('side',), loop=True)
    out = tmp_path / 'blind'
    output = run(path, '--out', out, '--blind')
    assert 'glider' not in output and 'wing' not in output and 'side' not in output
    assert len(read(out / 'index.json')['pages']) == 1
    clip = read(path)
    clip.update(clip='other', model='other', revision='c')
    for frame in clip['frames']:
        frame.update(risks=[], hit=False, key=False)
    path.write_text(json.dumps(clip), encoding='utf8')
    run(path, '--out', tmp_path / 'changed', '--blind')
    assert (out / 'p0001.png').read_bytes() == (tmp_path / 'changed/p0001.png').read_bytes()


def test_blind_cut_excludes_release_from_images_and_denominator(tmp_path):
    path = sample(tmp_path / 'clip', loop=True)
    out = tmp_path / 'early'
    run(path, '--out', out, '--blind', '--before', '0.1')
    index = read(out / 'index.json')
    source, = index['sources']
    assert (source['before'], source['source_frames']) == (0.1, 5)
    assert [f['time'] for f in source['frames']] == [0, 0.05]
    assert len(index['pages']) == 3 and all(p['frames'] == [0, 1] for p in index['pages'])
    assert index['coverage']['total'] == 6
    for cut in ('nan', '0', '0.21'):
        error = run(path, '--out', tmp_path / 'bad', '--blind', '--before', cut, fails=True)
        assert '--before' in error and ('有限秒数' if cut == 'nan' else '(0.0, 0.2] 秒') in error
    assert '--blind 同用' in run(path, '--out', tmp_path / 'bad', '--before', '0.1', fails=True)


def test_compare_rejects_mixed_playback(tmp_path):
    before, after = sample(tmp_path / 'before'), sample(tmp_path / 'after', 'b')
    for path, mode in [(before, 'editor'), (after, 'export-linear')]:
        path.write_text(json.dumps(read(path) | dict(playback=mode)), encoding='utf8')
    assert '回放方式' in run(before, '--out', tmp_path / 'out', '--after', after, fails=True)


def test_batches_and_recorded_coverage(tmp_path):
    path = sample(tmp_path / 'clip', count=81, views=('front', 'side'))
    out = tmp_path / 'blind'
    output = run(path, '--out', out, '--blind')
    assert 'p0005.png' in output and 'p0006.png' not in output
    index = out / 'index.json'
    assert read(index)['coverage']['reviewed'] == 0
    output = run(index, '--reviewed', 1, 2, 5, '--note', '看至第39帧，末帧另查', '--limit', 3)
    assert 'p0003.png' in output and 'p0005.png' not in output
    coverage = read(index)['coverage']
    assert coverage['percent'] == 50
    assert [g['frames'] for g in coverage['pending_ranges']] == [[40, 79], [40, 79], [80, 80]]
    assert '最多 5 页' in run(index, '--reviewed', 1, 2, 3, 4, 5, 6, fails=True)
    assert '1–6' in run(index, '--reviewed', 6, 7, fails=True)
    run(index, '--reviewed', 3, 4, 5, 6, '--visual-tokens', 213, '--seconds', 6)
    data = read(index)
    assert data['coverage']['percent'] == 100 and not data['coverage']['pending_ranges']
    first, second = data['rounds']
    assert first['visual_tokens'] is None and second['visual_tokens'] == 213 and second['seconds'] == 6


def test_digests_and_explicit_focus(tmp_path):
    path = sample(tmp_path / 'clip', views=('front',))
    data = read(path)
    frame = data['frames'][1]
    frame['time'] = 0.125
    file = path.parent / frame['images']['front']
    frame['digests'] = {'front': hashlib.sha256(file.read_bytes()).hexdigest()}
    path.write_text(json.dumps(data), encoding='utf8')
    out = tmp_path / 'review'
    run(path, '--out', out, '--focus', 0.125)
    index = out / 'index.json'
    assert read(index)['sources'][0]['frames'][3]['dense']
    assert read(index)['pages'][1]['focus'] == 3
    (out / 'p0001.png').write_bytes(file.read_bytes())
    run(index, '--reviewed', 1, fails=True)
    assert read(index)['coverage']['reviewed'] == 0
    file.write_bytes((path.parent / 'front-0.png').read_bytes())
    assert '摘要' in run(path, '--out', tmp_path / 'stale', fails=True)


def test_seam_and_boundary(tmp_path):
    for loop in (False, True):
        path = sample(tmp_path / str(loop), count=6, views=('side',), loop=loop)
        out = path.parent / 'pages'
        run(path, '--out', out, '--focus', 0)
        pages = read(out / 'index.json')['pages']
        assert pages[1]['frames'] == ([4, 5, 0, 1, 2] if loop else [0, 1, 2])
        if loop:
            assert pages[2]['frames'] == [3, 4, 5, 0, 1, 2]


@pytest.mark.parametrize('bad', ['camera', 'time', 'duplicate', 'missing', 'escape', 'corrupt', 'shape', 'crop'])
def test_rejects_bad_evidence(tmp_path, bad):
    before, after = sample(tmp_path / 'a'), sample(tmp_path / 'b', 'b')
    out = tmp_path / 'out'
    data = read(after)
    frame = data['frames'][0]
    image = after.parent / frame['images']['side']
    if bad == 'camera':
        data['cameras']['side']['yaw'] = 180
    elif bad == 'time':
        frame['time'] += 0.01
    elif bad == 'duplicate':
        frame['time'] = data['frames'][1]['time']
    elif bad == 'missing':
        frame['images'].pop('side')
    elif bad == 'escape':
        frame['images']['side'] = '../a/side-4.png'
    elif bad == 'corrupt':
        image.write_bytes(b'broken')
    elif bad == 'shape':
        Image.new('RGB', (16, 32)).save(image)
    after.write_text(json.dumps(data), encoding='utf8')
    crop = ['--crop', 'front', 1, 0, 18, 20] if bad == 'crop' else []
    run(before, '--out', out, '--after', after, *crop, fails=True)
    assert not (out / 'index.json').exists()
