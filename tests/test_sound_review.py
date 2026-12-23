"""通过交付命令检查实际音频输入、对照关系和失败边界。"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import wave

import pytest

np = pytest.importorskip('numpy')
ROOT = Path(__file__).resolve().parents[1]


def command(name, *args, code=0):
    result = subprocess.run([sys.executable, '-B', '-X', 'utf8', ROOT/'scripts'/name, *args],
                            capture_output=True, encoding='utf8', timeout=40)
    assert result.returncode == code, (result.stdout, result.stderr)
    return result


def review(*args, code=0):
    result = command('sound_review.py', *args, code=code)
    return result.stderr if code == 2 else json.loads(result.stdout)


def wav(path, data, rate=8000, width=2):
    data = np.asarray(data)
    with wave.open(str(path), 'wb') as f:
        f.setparams((1 if data.ndim == 1 else data.shape[1], width, rate, 0, 'NONE', ''))
        f.writeframes(b''.join(int(n).to_bytes(width, 'little', signed=width != 1) for n in data.flat))
    return path


def read_preview(path):
    with wave.open(str(path), 'rb') as f:
        return np.frombuffer(f.readframes(f.getnframes()), dtype='<i2').reshape(-1, f.getnchannels())


@pytest.mark.parametrize('width', [1, 2, 3, 4])
def test_decoded_rails_and_windows(tmp_path, width):
    n = 2**(8*width-1)
    signal = np.array([0]*80 + [-n, n-1, -n//2] + [0]*77, dtype=np.int64)
    path = wav(tmp_path/'撞击.wav', signal + (128 if width == 1 else 0), width=width)
    data = review(path, '--cue-ms', '0', '10', '--cue-ms', '10', '11', '--peak-limit', '-1', code=1)
    clip, = data['clips']
    assert data['rate'] == 8000 and clip['channels'] == 1 and clip['frames'] == 160
    assert clip['peak_dbfs'] == 0 and clip['rail_frames'] == 2 and clip['first_rail_ms'] == 10
    assert clip['windows'][0]['peak_ms'] is None and clip['windows'][1]['peak_ms'] == 10
    assert len(clip['violations']) == 2 and '未试听' in data['listening']
    assert all(t in data['listening'] for t in ('橡皮筋弹响', '目标确需', '退回重做'))
    assert '--peak-limit' in clip['violations'][0] and 'dBFS' in clip['violations'][0]
    assert '--cue-ms' in clip['violations'][1] and '毫秒' in clip['violations'][1]


def test_mono_cancellation_and_loop(tmp_path):
    x = np.linspace(-12000, 12000, 800, dtype=int)
    path = wav(tmp_path/'cycle.wav', np.column_stack((x, -x)))
    out = tmp_path/'group'
    row = review(path, '--loop', '--count', '3', '--out', out)['clips'][0]
    assert row['mono_relative_db'] is None and not row['violations']
    assert any('相消' in s or '极性' in s for s in row['review'])
    assert any('接缝' in s for s in row['review'])
    loop = read_preview(out/'listen/A-sequence.wav')
    assert loop.shape == (2400, 2) and np.array_equal(loop[:800], loop[800:1600])
    assert not read_preview(out/'listen/A-mono.wav').any()
    assert not review(wav(tmp_path/'constant.wav', [4000]*80), '--loop')['clips'][0]['review']


def test_repeated_mix_keeps_relative_gain(tmp_path):
    path = wav(tmp_path/'tap.wav', [20000]*800)
    bed = wav(tmp_path/'背景.wav', [[5000, -5000]] * 1200)
    out = tmp_path/'stress'
    data = review(path, '--repeat-ms', '50', '--count', '2', '--bed', bed, '--out', out)
    row, = data['clips']
    assert row['peak_dbfs'] < 0 < row['sequence']['peak_dbfs'] < row['mix']['peak_dbfs']
    assert data['preview_gain_db'] < 0 and row['review'] and not row['violations']
    mix = read_preview(out/'listen/A-mix.wav')
    assert mix.shape == (1200, 2) and mix.max() == pytest.approx(32767*.95, abs=1)
    assert mix[0, 0]/mix[500, 0] == pytest.approx(25000/45000, abs=.001)
    assert mix[500, 1]/mix[500, 0] == pytest.approx(35000/45000, abs=.001)


@pytest.mark.parametrize('step,count', [(1, 8), (35, 3), (77, 15), (113, 4), (240, 2)])
def test_repeat_timeline_matches_direct_overlay(tmp_path, step, count):
    signal = np.arange(226).reshape(113, 2) * 5 - 640
    path = wav(tmp_path/'events.wav', signal)
    out = tmp_path/'sequence'
    review(path, '--repeat-ms', str(step/8), '--count', str(count), '--out', out)
    expected = np.zeros((len(signal) + (count-1)*step, 2))
    for start in range(0, count*step, step):
        expected[start:start+len(signal)] += signal
    actual = read_preview(out/'listen/A-sequence.wav')
    assert np.max(np.abs(actual-expected)) < 1


def test_comparison_preserves_source_and_compares_same_band(tmp_path):
    signal = np.rint(8000*np.sin(2*np.pi*400*np.arange(800)/8000)).astype(int)
    path = wav(tmp_path/'loud.wav', signal*2)
    quiet = wav(tmp_path/'quiet.wav', signal)
    bed = wav(tmp_path/'bed.wav', (3000*np.sin(2*np.pi*1600*np.arange(800)/8000)).astype(int))
    out = tmp_path/'blind'
    record = review(path, '--compare', quiet, '--match-ms', '0', '100', '--out', out,
                    '--cue-ms', '0', '100', '--band-hz', '300', '500', '--bed', bed)
    a, b = record['clips']
    assert {a['label'], b['label']} == {'A', 'B'} and a['match_gain_db'] == pytest.approx(-6.0206)
    assert a['mix']['peak_dbfs'] > b['mix']['peak_dbfs']
    window = a['windows'][0]
    assert window['bands'][0]['rms_dbfs'] == pytest.approx(window['rms_dbfs'], abs=.01)
    assert window['bed_bands'][0]['rms_dbfs'] < window['bands'][0]['rms_dbfs'] - 40
    assert json.loads((out/'report.json').read_text(encoding='utf8')) == record
    for name in ('solo', 'mix'):
        assert np.array_equal(*(read_preview(out/'listen'/f'{v}-{name}.wav') for v in 'AB'))
    assert not any('loud' in p.name or 'quiet' in p.name for p in (out/'listen').iterdir())


def test_invalid_conditions_and_no_overwrite(tmp_path):
    path = wav(tmp_path/'empty.wav', [0]*800)
    assert review(path)['clips'][0]['review']
    original = path.read_bytes()
    bad = wav(tmp_path/'bad.wav', [1]*500)
    bad.write_bytes(bad.read_bytes()[:-1])
    assert '截断' in review(bad, code=2)
    for flags in [('--out', tmp_path), ('--cue-ms', '70', '120'), ('--cue-ms', '80', '20'),
                  ('--repeat-ms', 'nan'), ('--repeat-ms', '-10'), ('--count', '2'),
                  ('--loop', '--count', '1000000000'), ('--band-hz', '30', '60'),
                  ('--bed', wav(tmp_path/'short.wav', [1]*500)),
                  ('--compare', wav(tmp_path/'other.wav', [1]*800, rate=16000)),
                  ('--compare', path, '--match-ms', '40', '60', '--out', tmp_path/'silent')]:
        error = review(path, *flags, code=2)
        assert 'error:' in error
        if flags[0] == '--out':
            assert '--out 指定新目录' in error
        elif flags[0] == '--cue-ms':
            assert '≤ 800 帧' in error and '8000 Hz' in error
        elif flags[0] == '--bed':
            assert '至少 800 帧' in error and '当前 500 帧' in error
    assert path.read_bytes() == original and not (tmp_path/'silent').exists()


def test_missing_numpy_is_not_audio_violation():
    # -S 禁止加载 site-packages；缺依赖退出 2，音频违例退出 1。
    result = subprocess.run([sys.executable, '-S', '-B', '-X', 'utf8', ROOT/'scripts/sound_review.py', 'unused.wav'],
                            capture_output=True, encoding='utf8', timeout=20)
    assert result.returncode == 2 and '需要 NumPy' in result.stderr and not result.stdout


def test_example_and_final_codec(tmp_path):
    sketch = tmp_path/'sketch'
    command('sound_example.py', sketch)
    source = sketch/'seal.wav'
    audio = read_preview(source)
    parts = sum(read_preview(sketch/f'{name}.wav').astype(int) for name in ('contact', 'ice', 'pull'))
    assert np.max(np.abs(audio - parts)) <= 2
    row = review(source, '--cue-ms', '460', '510', '--repeat-ms', '540', '--bed', sketch/'bed.wav')['clips'][0]
    assert 460 <= row['peak_ms'] < 510 and not row['review'] and row['mix']['peak_dbfs'] < 0
    # 先验证截尾检测，有解码器时再核对实际 Vorbis 解码结果。
    demo = ROOT/'research/one-line-demo/src/main/resources/assets/rainbell/sounds/chime_1.ogg'
    invalid = tmp_path/'cut.ogg'
    invalid.write_bytes(demo.read_bytes()[:-1])
    assert 'Ogg' in review(invalid, code=2)
    ffmpeg = os.environ.get('SOUND_REVIEW_FFMPEG') or shutil.which('ffmpeg')
    if ffmpeg:
        decoded = review(demo, '--ffmpeg', ffmpeg)['clips'][0]
        assert decoded['codec'] == 'Vorbis' and decoded['frames'] > 0 and decoded['peak_dbfs'] is not None


def test_stage_replays_markers_and_keeps_independent_attacks(tmp_path):
    src = wav(tmp_path/'气流.wav', np.arange(800) + 3000)
    before = src.read_bytes()
    pulse = tmp_path/'pulse.json'
    pulse.write_text(json.dumps([{'file': src.name, 'at_ms': ms, 'stop_ms': ms+10, 'fade_ms': 1}
                                 for ms in [0, 13.125, 37.5]]), encoding='utf8')
    hold = tmp_path/'hold.json'
    hold.write_text(json.dumps([{'file': src.name, 'stop_ms': 47.5, 'offset_ms': 10},
                                {'file': src.name, 'at_ms': 20, 'stop_ms': 25, 'gain': .5}]), encoding='utf8')
    out = tmp_path/'comparison'
    result = command('sound_stage.py', pulse, hold, src, '--focus-ms', '10', '40', '--out', out)
    assert src.read_bytes() == before and 'pulse' not in result.stdout
    report = json.loads((out/'report.json').read_text(encoding='utf8'))
    a, b, c = report['versions']
    assert {v['label'] for v in (a, b, c)} == {'01', '02', '03'}
    assert [e['start'] for e in a['events']] == [0, 105, 300]
    assert '未试听' in report['listening'] and report['preview_gain_db'] == 0
    assert all(t in report['listening'] for t in ('橡皮筋弹响', '目标确需', '退回重做'))
    for v in (a, b, c):
        path = out/'listen'/v['label']
        full = read_preview(str(path)+'-solo.wav')[:, 0]
        assert len(full) == 800
        assert np.array_equal(read_preview(str(path)+'-solo-focus.wav')[:, 0], full[80:320])
        if v == a:
            assert full[0] == full[105] == full[300] == 3000
            assert 0 < full[78] < full[72] and not full[79:105].any() and not full[379:].any()
        elif v == b:
            assert full[0] == 3080 and full[160] == 4740 and full[:380].all() and not full[380:].any()
    assert '新目录' in command('sound_stage.py', src, '--out', out, code=2).stderr


def test_stage_independent_source_and_steady_background(tmp_path):
    sketch = tmp_path/'sketch'
    command('sound_example.py', sketch)
    files = [sketch/(name+'.wav') for name in ('seal', 'without-ice', 'fracture')]
    layer = tmp_path/'layer-check'
    command('sound_stage.py', *files[:2], '--out', layer)
    a, b = [read_preview(f) for f in (layer/'listen').glob('*-solo.wav')]
    assert np.array_equal(a[:460*48], b[:460*48]) and not np.array_equal(a,b)
    out = tmp_path/'audition'
    command('sound_stage.py', *files, '--match-ms', '460', '580', '--bed', sketch/'bed.wav', '--out', out)
    report = json.loads((out/'report.json').read_text(encoding='utf8'))
    assert len({v['events'][0]['sha256'] for v in report['versions']}) == 3
    levels = []
    bed = read_preview(out/'listen/bed.wav').astype(float)
    for v in report['versions']:
        label = v['label']
        solo = read_preview(out/'listen'/f'{label}-solo.wav').astype(float)
        mix = read_preview(out/'listen'/f'{label}-mix.wav')
        assert np.abs(mix-solo-bed).max() <= 1
        levels.append(np.sqrt(np.mean(solo[460*48:580*48]**2)))
    assert min(levels) > 0 and np.ptp(levels) < 1


@pytest.mark.parametrize('length', [2, 3, 4, 11, 24])
def test_stage_loop_phase_stop_and_release(tmp_path, length):
    cycle = np.array([[2000,-1000], [1000,2000], [-3000,1000], [4000,-2000]])
    src = wav(tmp_path/'valve.wav', cycle)
    tail = wav(tmp_path/'release.wav', [700, 500, 100])
    scene = tmp_path/'close.json'
    scene.write_text(json.dumps([
        {'file':src.name, 'loop':True, 'at_ms':.125, 'offset_ms':.125,
         'stop_ms':(length+1)/8, 'fade_in_ms':.25, 'fade_ms':.25},
        {'file':tail.name, 'at_ms':length/8}]), encoding='utf8')
    out = tmp_path/'test'
    command('sound_stage.py', scene, '--out', out)
    log = json.loads((out/'report.json').read_text(encoding='utf8'))['versions'][0]['events']
    assert log[0]['wraps'] == length//4 and log[1]['wraps'] == 0
    expected = np.zeros((length+3,2))
    expected[1:length+1] = cycle[(np.arange(length)+1)%4]
    expected[1:3] *= [[0],[.5]]
    expected[length-1:length+1] *= [[.5],[0]]
    expected[length:] += [[700],[500],[100]]
    assert np.array_equal(read_preview(out/'listen/01-solo.wav'), expected)


def test_stage_refuses_ambiguous_edits(tmp_path):
    src = wav(tmp_path/'dry.wav', [1000]*80)
    scene = tmp_path/'scene.json'
    out = tmp_path/'invalid'
    for edit in [{'stop_ms': 11}, {'offset_ms': 10}, {'gain': '1'}, {'fade_ms': 11}, {'fade_in_ms': 11},
                 {'loop': True}, {'loop': 1, 'stop_ms': 20}, {'loop': True, 'offset_ms': 10, 'stop_ms': 20},
                 {'loop': True, 'stop_ms': 1000001}, {'loop': False, 'stop_ms': 11},
                 {'file': '../dry.wav'}, {'start_ms': 1}, {'at_ms': -5}, {'gain': float('nan')}]:
        scene.write_text(json.dumps([{'file': src.name, **edit}]), encoding='utf8')
        assert '未完成排演' in command('sound_stage.py', scene, '--out', out, code=2).stderr
    for flags in [('--focus-ms', '0', '20'), ('--bed', wav(tmp_path/'bed.wav', [0]*30)),
                  ('--bed', wav(tmp_path/'other.wav', [0]*80, rate=16000))]:
        assert '未完成排演' in command('sound_stage.py', src, *flags, '--out', out, code=2).stderr
    assert not out.exists()
