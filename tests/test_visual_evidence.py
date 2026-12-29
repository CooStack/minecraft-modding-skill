from hashlib import sha256
from itertools import product
import json
import subprocess
import sys
from zipfile import ZipFile

import pytest

from scripts import visual_evidence


def invoke(*args, code=0):
    result = subprocess.run([sys.executable, '-B', '-X', 'utf8', visual_evidence.__file__, *map(str, args)],
                            capture_output=True, encoding='utf8')
    assert result.returncode == code, result.stderr
    assert 'Traceback' not in result.stderr
    return result.stderr if code == 2 else json.loads(result.stdout)


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False), encoding='utf8')
    return path


@pytest.mark.parametrize('start', [0, 999.4])
def test_exact_rate_is_independent_of_clock_origin(start):
    gaps = []
    frames = [dict(index=i,render=i,ms=start+t) for i,t in enumerate([0,41.667,83.333,125])]
    visual_evidence.check_segment({'mode':'smooth'},frames,gaps)
    assert not gaps
    frames[-1]['ms'] += 0.001
    visual_evidence.check_segment({'mode':'smooth'},frames,gaps)
    assert any('24 FPS' in gap for gap in gaps)


def test_palette_final_composite_and_regions(tmp_path):
    Image = pytest.importorskip('PIL.Image')
    pytest.importorskip('numpy')
    path = tmp_path / '峰值.png'
    args = ('palette', path, '--colors', '000000', 'ffffff')
    image = Image.new('RGB', (4, 1))
    image.putdata([(0, 0, 0), (255, 255, 255), (32, 30, 48), (244, 233, 181)])
    image.save(path)
    assert invoke(*args, code=1)['other_fraction'] == 0.5
    assert invoke(*args, '--roi', 0, 0, 2, 1)['other'] == 0
    assert invoke(*args, '--roi', 0, 0, 1, 1, code=1)['missing'] == ['FFFFFF']
    assert invoke('palette', path, '--colors', '201E30', 'F4E9B5', '--roi', 2, 0, 4, 1)['other'] == 0
    assert invoke(*args, '--tolerance', 48, '--max-other', 0.25)['other'] == 1
    assert '重叠' in invoke(*args, '--tolerance', 128, code=2)
    assert '选区' in invoke(*args, '--roi', 0, 0, 5, 1, code=2)
    Image.new('RGBA', (1, 1)).save(path)
    assert '不透明' in invoke(*args, code=2)


def test_trace_reversal_gaps_and_contraction(tmp_path):
    def check(values, direction='increase', code=0):
        frames = [dict(frame=i, time=t, value=v) for i, t, v in values]
        data = dict(source='fixture', direction=direction, tolerance=0, frames=frames)
        return invoke('trace', write_json(tmp_path / 'segment.json', data), code=code)

    assert check([(1, 10.95, 4), (2, 10.05, 3), (3, 11.2, 7)], code=1)['examples'][0]['frames'] == [1, 2]
    assert check([(1, 0, 1), (2, 1, 3), (3, 2, 2)], code=1)['flagged'] == 1
    assert check([(1, 0, 8), (2, 1, 6), (3, 2, 5)], 'decrease')['flagged'] == 0
    assert check([(1, 0, 1), (2, 1, 1), (3, 2, 1)], code=1)['no_progress']
    assert check([(1, 0, 1), (4, 1, 3), (5, 2, 4)], code=1)['gaps'] == [[1, 4]]
    assert '帧号' in check([(1, 0, 1), (2, 1, 3), (2, 2, 4)], code=2)

    # 单调轨迹中分别定位最大时间前跳和最大位移，保留不同帧段，允许瞬时爆发。
    report = check([(1, 0, 1), (2, 8, 2), (3, 9, 9)])
    assert report['flagged'] == 0
    assert report['largest_steps'] == {'time': {'frames': [1, 2], 'step': 8},
                                       'value': {'frames': [2, 3], 'step': 7}}
    report = check([(1, 0, 100), (5, 50, 9), (6, 51, 2)], 'decrease', code=1)
    assert report['largest_steps']['value'] == {'frames': [5, 6], 'step': 7}
    assert report['largest_steps']['time']['step'] == 1


def review(tmp_path, cases, rows, code=1, source='fixture'):
    plan = dict(source='fixture', build='candidate', cases=cases)
    evidence = dict(source=source, records=rows)
    return invoke('review', write_json(tmp_path / 'plan.json', plan),
                  write_json(tmp_path / 'evidence.json', evidence), code=code)


@pytest.fixture
def segment():
    case = dict(id='axis', track='main_screen', condition='side', mode='smooth',
                relation='出射轴与芯线', metric='angle', tolerance=1)
    frames = [dict(index=i, render=i*3, ms=i*40, expected=[2, 0], actual=[1, 0]) for i in range(5)]
    row = dict(id='axis', track='main_screen', condition='side', build='candidate', frames=frames,
               media='合成台架', covered=True, continuous=True, bad='反向能报', boundary='同向缩短',
               observed='在同一方向上', verdict='accept', reviewer='夹具')
    return case, row


def test_direction_is_not_contact_or_hit(tmp_path, segment):
    case, row = segment
    assert review(tmp_path, [case], [row], 0)['results'][0]['fps'] == 25
    row['frames'][1]['actual'] = [1, -1]
    row['frames'][3]['actual'] = [-1, 0]
    result = review(tmp_path, [case], [row])['results'][0]
    assert result['status'] == '待复核'
    assert result['first_alert'] == dict(index=1, error=-45)
    assert abs(result['peak']['error']) == 180
    row['verdict'] = 'reject'
    row['first'] = 1
    row['frames'][4]['ms'] = 700
    report = review(tmp_path, [case, dict(case, id='contact')], [row])
    assert report['status'] == '退回' and report['missing'] == 2
    assert report['results'][0]['longest'] == dict(indices=[3, 4], ms=580)
    assert report['results'][1]['status'] == '缺证'


def test_anchor_reversal_and_released_boundary(tmp_path, segment):
    case, row = segment
    case.update(metric='offset', tolerance=0, relation='移动平台上的标记')
    for f, x, stale in zip(row['frames'], [0, 4, 4, 0, 0], [0, 0, 4, 4, 0]):
        f.update(expected=[x, 2], actual=[stale, 2])
    assert review(tmp_path, [case], [row])['results'][0]['first_alert']['vector'] == [-4, 0]
    # 解除约束后改用货物自身的世界轨迹，此处平台返回，货物停在释放点。
    for f in row['frames']:
        f.update(expected=[4, 2], actual=[4, 2])
    assert review(tmp_path, [case], [row], 0)['flagged'] == 0


def test_wrong_capture_cannot_clear_or_condemn(tmp_path, segment):
    case, row = segment
    for changes in (dict(track='independent_rig'), dict(build='old'), dict(condition='plain'), dict(covered=False),
                    dict(frames=[]), dict(observed=''), dict(media='')):
        for verdict in ('accept', 'reject'):
            assert review(tmp_path, [case], [dict(row, **changes, verdict=verdict, first=1)])['status'] == '缺证'
    assert review(tmp_path, [case], [row], source='offline')['status'] == '缺证'
    for changes in (dict(continuous=False), dict(bad=''), dict(reviewer=None), dict(verdict='unknown')):
        assert review(tmp_path, [case], [dict(row, **changes)])['missing']
    assert '重复编号' in review(tmp_path, [case], [row, row], 2)
    assert '计划外' in review(tmp_path, [case], [dict(row, id='other')], 2)


def test_motion_gaps_turn_and_capture_clock(tmp_path, segment):
    case, row = segment
    case.update(turn=-360, driver='actor')
    for f in row['frames']:
        f['yaw'] = -90 * f['index']
    for verdict in ('accept', 'reject'):
        assert review(tmp_path, [case], [dict(row, driver='rig', verdict=verdict, first=1)])['status'] == '缺证'
    row['driver'] = 'actor'
    assert review(tmp_path, [case], [row], 0)['results'][0]['turn'] == -360
    for change in (dict(render=0), dict(index=6), dict(ms=None), dict(yaw=0), dict(actual=[0, 0]), dict(ms=167)):
        altered = row['frames'][:-1] + [dict(row['frames'][-1], **change)]
        assert review(tmp_path, [case], [dict(row, frames=altered)])['missing'], change
    row['frames'][0]['ms'] = False
    assert '有限数值' in review(tmp_path, [case], [row], 2)


def test_one_frame_is_not_an_entire_motion_or_an_art_judge(tmp_path, segment):
    case, row = segment
    case.update(metric='delta', tolerance=0, mode='still')
    row['frames'] = [dict(index=12, expected=0.25, actual=0.5)]
    assert review(tmp_path, [case], [row])['results'][0]['peak']['error'] == 0.25
    del case['metric']
    assert review(tmp_path, [case], [dict(row, verdict='unknown')])['missing']
    assert review(tmp_path, [case], [row], 0)['status'] == '复核记录齐全'
    case['mode'] = 'motion'
    assert review(tmp_path, [case], [row])['missing']


def client_review(tmp_path, cases, rows, code=1, author='maker', digest=None):
    # 只模拟验收记录的传递，不产生或声称有游戏实测证据。
    plan = write_json(tmp_path / 'plan.json', dict(source='client', build='candidate', author=author, cases=cases))
    evidence = dict(source='client', records=rows,
                    plan_sha256=sha256(plan.read_bytes()).hexdigest() if digest is None else digest)
    return invoke('review', plan, write_json(tmp_path / 'evidence.json', evidence), code=code)


def test_crouch_needs_the_actual_pose_and_action_phase(tmp_path, segment):
    case, row = segment
    pose = dict(scene='world', trigger='举盾', view='侧面', pose='站转蹲', phase='保持')
    case.update(requires=pose, relation='盾面朝向')
    row.update(trace='原帧 0–4', capture=pose)
    assert client_review(tmp_path, [case], [row], 0)['status'] == '复核记录齐全'
    for change in (dict(pose='站立'), dict(pose='蹲稳'), dict(phase='起手')):
        report = client_review(tmp_path, [case], [dict(row, capture=dict(pose, **change))])
        assert report['status'] == '缺证'
        assert any('capture.' + next(iter(change)) in gap for gap in report['results'][0]['gaps'])


def test_motion_windows_need_original_full_and_matching_critical_samples(tmp_path, segment):
    case, row = segment
    capture = dict(scene='world', trigger='release', view='side')
    case.update(requires=capture)
    row.update(trace='side:0-4', capture=capture, blind='rope pulls, then stops', original=True, coverage='complete')
    cases = [dict(case, window='full'), dict(case, id='release', criticalOf='axis')]
    rows = [row, dict(row, id='release', frames=row['frames'][1:4])]
    assert client_review(tmp_path, cases, rows, 0)['motion_ids'] == ['axis', 'release']
    stage = dict(capture, phase='满拉', pose='蹲下')
    client_review(tmp_path, [cases[0], dict(cases[1], requires=stage)], [row, dict(rows[1], capture=stage)], 0)
    wrong = dict(stage, view='front')
    assert client_review(tmp_path, [cases[0], dict(cases[1], requires=wrong)],
                         [row, dict(rows[1], capture=wrong)])['blocking_ids'] == ['release']
    assert client_review(tmp_path, cases[:1], rows[:1])['blocking_ids'] == ['axis']
    for change in (dict(coverage='incomplete'), dict(original=False), dict(media='other'), dict(continuous=False)):
        assert client_review(tmp_path, cases, [row, dict(rows[1], **change)])['blocking_ids'] == ['release']
    assert client_review(tmp_path, cases, [dict(row, blind=''), rows[1]])['blocking_ids'] == ['axis']
    for field, value in [('ms', None), ('render', 3), ('ms', 75)]:
        alt = [dict(f) for f in rows[1]['frames']]
        alt[1][field] = value
        assert 'release' in client_review(tmp_path, cases, [row, dict(rows[1], frames=alt)])['blocking_ids']
    # 全段 25 FPS；中间的释放段只有 16.7 FPS。已证失败仍优先于缺证。
    for f, t in zip(row['frames'], [0, 20, 80, 140, 160]):
        f['ms'] = t
    assert client_review(tmp_path, cases, rows)['blocking_ids'] == ['release']
    assert client_review(tmp_path, cases, [row, dict(rows[1], verdict='reject', first=2)])['status'] == '退回'


def test_crouch_arm_and_item_can_drift_together_despite_a_good_grip(tmp_path, segment):
    case, row = segment
    case.update(id='shoulder', relation='臂根对躯干肩位', metric='offset', tolerance=0)
    cases = [case, dict(case, id='grip', relation='掌心对握点')]
    shoulder, grip = dict(row, id='shoulder'), dict(row, id='grip', frames=[])
    # 同一侧视片段，下沉再回稳；中段整臂与盾同步抬离原位，掌柄始终贴合。
    for frame, y, drift in zip(shoulder['frames'], [0, 2, 4, 2, 0], [0, -2, -6, 0, 0]):
        frame.update(expected=[0, y], actual=[0, y + drift])
        palm = [5, y + drift + 3]
        grip['frames'].append(dict(frame, expected=palm, actual=palm))
    report = review(tmp_path, cases, [shoulder, grip])
    assert report['blocking_ids'] == ['shoulder']
    assert report['results'][0]['first_alert'] == dict(index=1, error=2, vector=[0, -2])
    assert report['results'][0]['peak']['index'] == 2
    assert review(tmp_path, cases, [dict(shoulder, verdict='reject', first=1), grip])['status'] == '退回'
    for frame, contact in zip(shoulder['frames'], grip['frames']):
        frame['actual'] = frame['expected']
        contact.update(expected=[5, frame['actual'][1]+3], actual=[5, frame['actual'][1]+3])
    assert review(tmp_path, cases, [shoulder, grip], 0)['flagged'] == 0


def test_real_trigger_and_visibility_are_separate_from_in_frame_corners(tmp_path, segment):
    case, row = segment
    case.update(relation='检视时能读出仪表刻度', requires=dict(scene='world', trigger='inspect', view='first_person'))
    row.update(trace='input:7', capture=dict(scene='title', trigger='probe', view='fixed'))
    for verdict in ('accept', 'reject'):
        report = client_review(tmp_path, [case], [dict(row, verdict=verdict, first=1)])
        assert report['status'] == '缺证' and report['blocking_ids'] == ['axis']
        assert all(f'capture.{key}' in str(report['results'][0]['gaps']) for key in case['requires'])
    # 目标恰好是标题页模型展示时，不强加玩家、世界或游戏内输入。
    title = dict(case, requires=row['capture'], relation='标题展示的刻度')
    assert client_review(tmp_path, [title], [row], 0)['blocking_ids'] == []
    row.update(capture=case['requires'], observed='掌心包柄，表盘可读')
    assert client_review(tmp_path, [case], [row], 0)['status'] == '复核记录齐全'
    for changes in (dict(trace=' '), dict(capture={}), dict(reviewer=' MAKER '), dict(continuous=False)):
        assert client_review(tmp_path, [case], [dict(row, **changes)])['status'] == '缺证'
    assert client_review(tmp_path, [case], [row], author=None)['missing']
    assert client_review(tmp_path, [case], [row], digest='old')['missing']
    assert client_review(tmp_path, [dict(case, requires={})], [row])['missing']
    offline = dict(case, id='preview', source='offline', track='standalone_opengl', requires={})
    preview = dict(row, id='preview', source='offline', track='standalone_opengl', reviewer='maker')
    assert client_review(tmp_path, [case, offline], [row, preview])['blocking_ids'] == ['preview']
    preview['reviewer'] = 'peer'
    assert not client_review(tmp_path, [case, offline], [row, preview], 0)['blocking_ids']
    # 真实可见的反例不能被零角度误差、另一项漏拍或尚未完成独立复核冲掉。
    row.update(observed='角点均在画内，袖层持续盖住刻度', verdict='reject', first=1, reviewer='')
    report = client_review(tmp_path, [case, dict(case, id='return')], [row])
    assert report['status'] == '退回' and report['blocking_ids'] == ['axis', 'return']
    assert report['results'][0]['peak']['error'] == 0


def test_mixed_plan_keeps_server_shader_and_player_results_separate(tmp_path, segment):
    case, row = segment
    setup = dict(scene='world', trigger='release', view='side')
    case.update(requires=dict(setup, medium='glass', order='front'))
    row.update(trace='frame:23', capture=dict(setup, medium='solid', order='front'))
    draw = dict(id='draw', condition='side', track='game_draw', mode='record', relation='实机提交', requires=setup)
    submission = dict(id='draw', condition='side', track='game_draw', build='candidate', capture=setup,
                      trace='frame:23', covered=True, media='draw log', observed='进入回调', verdict='accept')
    server = dict(id='hit', source='offline', condition='target', track='server', mode='record', relation='扣料')
    hit = dict(id='hit', source='offline', condition='target', track='server', build='candidate', media='test:2',
               observed='消耗一次', covered=True, verdict='accept')
    cases, rows = [server, draw, case], [hit, submission, row]
    report = client_review(tmp_path, cases, rows)
    assert report['blocking_ids'] == ['draw', 'axis']
    assert 'submission.call' in str(report['results'][1]['gaps'])
    assert 'capture.medium' in str(report['results'][2]['gaps'])
    missing = dict(submission, verdict='reject', observed='已触发，完整调用表内无应有的绘制')
    assert client_review(tmp_path, [draw], [missing])['status'] == '缺证'
    missing['submission'] = dict(frame='23', stage='scene', absence='frame:23 逐调用回读')
    assert client_review(tmp_path, [draw], [missing])['status'] == '退回'
    assert 'absence' in client_review(tmp_path, [draw], [dict(missing, verdict='accept')], 2)
    submission.update(observed='同帧绘制', submission=dict(frame='23', stage='scene', program='beam', target='color',
                                                        depth='read', blend='alpha', call='draw:2'))
    row['capture'] = dict(case['requires'], order='behind')
    assert client_review(tmp_path, cases, rows)['blocking_ids'] == ['axis']
    row['capture'] = case['requires']
    assert not client_review(tmp_path, cases, rows, 0)['blocking_ids']
    row['frames'][1]['actual'] = [0, 1]
    assert client_review(tmp_path, cases, rows)['status'] == '待复核'
    row.update(verdict='reject', first=1, observed='离弦偏转，结算仍命中')
    assert client_review(tmp_path, cases, rows)['status'] == '退回'
    assert '缺实机项' in client_review(tmp_path, [server], [hit], 2)
    assert '原帧' in client_review(tmp_path, [dict(case, mode='record')], [row], 2)


def test_audit_requires_all_pairs_and_both_kinds_of_equivalent_evidence(tmp_path):
    inputs = dict(geo='candidate-geo', animations='candidate-clips')
    case = dict(id='assembly', condition='export', track='model_audit', mode='audit', relation='装配复核',
                inputs=inputs, clips=['open', 'close'])
    audit = dict(sha256=inputs, manual=['静止相交候选 掌 / 柄', '静止相交候选 同骨1 / 同骨2'],
                 faces=[dict(kind='opposed')], clips={'open': dict(risks=[{}], opposed=[{}], faces=[])},
                 skipped={'close': '缩放'}, notes=['混合变体'], blocked=True, blockers=['coverage'])
    raw = write_json(tmp_path / 'report.json', audit)
    row = dict(id='assembly', condition='export', track='model_audit', build='candidate', media=raw.name,
               observed='合成报告', verdict='accept', covered=True, audit_sha256=sha256(raw.read_bytes()).hexdigest())
    result, = review(tmp_path, [case], [row])['results']
    assert result['status'] == '缺证' and result['pending'] == 7
    resolved = {k: '接合位于内层，见装配复核:5' for k in ('manual/0', 'manual/1', 'faces/0', 'risks/open/0', 'opposed/open/0')}
    proof = dict(geometry='几何:1', render='渲染:1')
    row['resolved'] = resolved | {'skipped/close': proof, 'notes/0': proof}
    assert review(tmp_path, [case], [row], 0)['results'][0]['blockers'] == ['coverage']
    for field, value in [('manual/1', ''), ('skipped/close', dict(geometry='部分扫描')), ('notes/0', dict(render='图'))]:
        bad = dict(row, resolved=row['resolved'] | {field: value})
        assert review(tmp_path, [case], [bad])['results'][0]['pending'] == 1
    assert review(tmp_path, [dict(case, clips=['open', 'close', 'lost'])], [row])['missing']
    stale = dict(case, inputs=dict(geo='old'))
    assert review(tmp_path, [stale], [dict(row, verdict='reject')])['status'] == '缺证'
    audit['blockers'].append('surface')
    audit['faces'].append(dict(kind='coplanar'))
    audit['clips']['open']['faces'].append(dict(kind='near', times=[0.3]))
    write_json(raw, audit)
    assert review(tmp_path, [case], [row])['status'] == '缺证'
    row.update(audit_sha256=sha256(raw.read_bytes()).hexdigest())
    assert review(tmp_path, [case], [row])['status'] == '退回'
    row['resolved']['faces/1'] = dict(proof, exclusion='mutually_exclusive')
    row['resolved']['faces/open/0'] = dict(proof, exclusion='看不见闪烁')
    assert review(tmp_path, [case], [row])['status'] == '退回'
    row['resolved']['faces/open/0']['exclusion'] = 'disjoint_fragments'
    assert 'surface' in review(tmp_path, [case], [row], 0)['results'][0]['blockers']
    assert review(tmp_path, [case], [dict(row, verdict='reject')])['status'] == '退回'


def jar(path, name, version='1'):
    with ZipFile(path, 'w') as archive:
        archive.writestr('fabric.mod.json', json.dumps(dict(id=name, version=version)))


@pytest.fixture
def folders(tmp_path):
    left, right = tmp_path / '南' / 'mods', tmp_path / '北' / 'mods'
    for folder in (left, right):
        folder.mkdir(parents=True)
    jar(left / 'iris-a.jar', 'iris_a')
    jar(right / 'iris-b.jar', 'iris_b')
    jar(left / 'common.jar', 'common')
    (right / 'common.jar').write_bytes((left / 'common.jar').read_bytes())
    return left, right


def test_mod_isolation_and_renamed_target(folders):
    left, right = folders
    args = ('mods', left, right, '--targets', 'iris-a.jar', 'iris-b.jar')
    assert list(invoke(*args)['common']) == ['common.jar']
    jar(left / 'renamed.jar', 'iris_b', '2')
    assert '混装' in invoke(*args, code=2)


def test_changed_dependency_with_same_filename(folders):
    jar(folders[1] / 'common.jar', 'common', '2')
    assert '前置' in invoke('mods', *folders, '--targets', 'iris-a.jar', 'iris-b.jar', code=2)


def test_transparency_and_encoded_percentiles(tmp_path):
    Image = pytest.importorskip('PIL.Image')
    pytest.importorskip('numpy')
    file = tmp_path / '样本.png'
    image = Image.new('RGBA', (3, 1))
    image.putdata([(255, 0, 0, 1), (0, 0, 0, 255), (255, 255, 255, 0)])
    image.save(file)
    stats, = invoke('texture', file)['images']
    assert stats['pixels'] == 2 and stats['mean_rgb'] == [127.5, 0, 0]
    assert stats['mean'] == stats['median'] == 27.1065
    assert (stats['p10'], stats['p90']) == (5.4213, 48.7917)
    Image.new('RGBA', (1, 2)).save(file)
    assert '全透明' in invoke('texture', file, code=2)
    file.write_bytes(b'broken')
    assert '未完成' in invoke('texture', file, code=2)


@pytest.fixture
def pair(folders):
    Image = pytest.importorskip('PIL.Image')
    pytest.importorskip('numpy')
    paths = []
    for folder, group, shades in zip(folders, ('a', 'b'), ((10, 45, 60, 60), (80, 47, 70, 66))):
        view = dict(baseline='arena', game='example', loader='test', weather='clear', camera='front',
                    lighting='moon', packs='none', phase='first', key='k', time=17000, tick=9, gamma=0.5,
                    distance=8, resolution=[4, 4], roi=[1, 1, 3, 3])
        stages = {}
        for stage, shade in zip(('texture', 'base', 'glow', 'post'), shades):
            image = Image.new('L', (4, 4), 255 if group == 'a' else 0)
            image.paste(shade, (1, 1, 3, 3))
            stages[stage] = stage + '.png'
            image.save(folder.parent / stages[stage])
        record = dict(source='fixture', target=f'iris-{group}.jar', copy=group, key_feedback='fixture',
                      load_evidence='fixture', view=view, stages=stages)
        paths.append(write_json(folder.parent / 'run.json', record))
    return paths


def test_first_screen_difference_uses_fixed_roi_and_excludes_atlas(pair):
    result = invoke('pair', *pair, '--delta', 10)
    assert result['source'] == 'fixture' and result['first_screen_difference'] == 'glow'
    assert result['repeated_files'] == ['left/post']
    assert result['mean_delta']['glow'] == 10 and result['mean_delta']['texture'] < -10
    full = invoke('pair', *pair, '--delta', 12, '--full')
    assert full['first_screen_difference'] is None
    assert full['stages']['texture']['left']['pixels'] == 16
    assert full['stages']['base']['right']['pixels'] == 4


def test_unmatched_view_missing_image_and_resolution(pair):
    left = visual_evidence.read_record(pair[0])
    args = ('pair', *pair, '--delta', 1)
    left['view']['weather'] = 'rain'
    write_json(pair[0], left)
    assert 'weather' in invoke(*args, code=2)
    left['view']['weather'] = 'clear'
    left['stages']['base'] = '../outside.png'
    write_json(pair[0], left)
    assert '相对路径' in invoke(*args, code=2)
    left['stages']['base'] = 'absent.png'
    write_json(pair[0], left)
    assert 'absent.png' in invoke(*args, code=2)
    left['stages']['base'] = 'base.png'
    write_json(pair[0], left)
    pytest.importorskip('PIL.Image').new('L', (5, 4)).save(pair[0].parent / 'base.png')
    assert '分辨率' in invoke(*args, code=2)


def test_client_records_check_loaded_versions_and_mixed_runtime(pair):
    for path, target in zip(pair, ('iris_a', 'iris_b')):
        record = visual_evidence.read_record(path)
        record.update(source='client', target_id=target, loaded={target: '1', 'common': '1'})
        write_json(path, record)
    args = ('pair', *pair, '--delta', 5)
    assert invoke(*args)['source'] == 'client'
    record['loaded']['iris_a'] = '1'
    write_json(path, record)
    assert '非目标' in invoke(*args, code=2)
    record['loaded']['common'] = '2'
    write_json(path, record)
    assert '版本' in invoke(*args, code=2)


def test_wave_coverage_and_missing_fallback(tmp_path):
    path = tmp_path / 'wave.json'
    scenes = ('flat', 'step', 'slope', 'wall', 'near', 'far')
    modes = ('resize', 'off', 'reload', 'on')
    rows = [dict(variant='out', scene=scene, mode=mode, tick=20, distance=10, height=-1,
                 resolution=[16, 8] if mode == 'resize' else [8, 8], server=10, center=9.75,
                 particles=10.25, expected_hit=True, hit=True, read='out', proof=f'{scene}-{mode}')
            for scene, mode in product(scenes, modes)]
    case = dict(source='fixture', variants=['out'], tolerance=0.25, rows=rows)
    assert invoke('wave', write_json(path, case))['rows'] == 24
    case['variants'].append('in')
    rows[1].update(hit=False, read='in', center=9, particles=None)
    report = invoke('wave', write_json(path, case), code=1)
    assert report['missing'] == 24 and len(report['next_missing']) == 5
    assert report['examples'] == [dict(row=2, case=['out', 'flat', 'off'],
                                      issues=['hit', 'read', 'center', 'particles'])]
    rows[0]['resolution'] = [8, 8]
    assert '分辨率' in invoke('wave', write_json(path, case), code=2)
    rows[0]['tick'] = 21
    assert '取样' in invoke('wave', write_json(path, case), code=2)
    rows[0]['tick'] = float('nan')
    assert '有限' in invoke('wave', write_json(path, case), code=2)
