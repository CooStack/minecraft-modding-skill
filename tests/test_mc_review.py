import json
import pytest
from scripts import mc_review as review


@pytest.fixture
def task(tmp_path):
    root = tmp_path / 'work'
    root.mkdir()
    state = tmp_path / 'review'
    def run(action, *args):
        return review.main([action, '--state', str(state), *args])
    run('init', '--root', str(root), '--prompt', '核对交付')
    return root, state, run


def submit(run, state, report, rows):
    source = state / 'input.json'
    source.write_text(json.dumps({'revision': report['revision'], 'results': rows}), encoding='utf8')
    return run('record', '--input', str(source))


def test_union_and_change_detection(task):
    root, state, run = task
    assert run('gate')[1] == 1
    base, _ = run('sync','--prompt','做一把持续放冰束的法杖','--add','origin=检查束根')
    assert {'item','held_animation','vfx'} <= base['scope'].keys()
    assert 'vfx.bloom' in base['checks'] and 'extra.origin' in base['checks']
    (root / 'FX.java').write_text('String fx = "#version 330";')
    report, code = run('gate')
    assert code and 'shader' in report['scope']
    assert all('shader.' + m + '_' + side in report['checks'] for m in ['glass','water','cloud'] for side in ['front','back'])
    (root / 'FX.java').write_text('class FX {}')
    assert 'shader' in run('status')[0]['scope']
    with pytest.raises(ValueError):
        submit(run, state, base, [{'id':'core.scope','status':'FAIL','note':'漏测'}])


def test_evidence_and_regression(task):
    root, state, run = task
    report, _ = run('status')
    proof = state / 'comparison.txt'
    proof.write_text('A/B: verified')
    rows = [dict(id=k,status='PASS',note='A/B inspected',evidence=[proof.name]) for k in report['checks']]
    submit(run,state,report,rows)
    assert run('gate')[1] == 0
    proof.write_text('replaced')
    stale, code = run('gate')
    assert code == 1 and stale['counts'] == {'STALE':len(rows)}
    submit(run,state,report,rows)
    (root / 'added.ogg').write_bytes(b'demo')
    stale, code = run('gate')
    assert code and stale['counts']['STALE'] == len(rows) and stale['counts']['PENDING']
    assert run('sync','--invalidate')[0]['revision'] != stale['revision']


def test_reject_silent_exemptions(task):
    root, state, run = task
    report, _ = run('sync','--category','shader')
    (state / 'scope.txt').write_text('HUD')
    for key, status, paths in [('core.scope','N/A',['scope.txt']),('shader.water_front','N/A',[]),
                                ('core.scope','PASS',[]),('core.scope','PASS',['missing']),
                                ('unknown','PASS',['scope.txt']),('core.scope','PASS',['review.json'])]:
        with pytest.raises(ValueError):
            submit(run,state,report,[dict(id=key,status=status,note='reason',evidence=paths)])
    submit(run,state,report,[dict(id='shader.water_front',status='N/A',note='HUD only',evidence=['scope.txt']),
                             dict(id='core.scope',status='FAIL',note='missing UI'),
                             dict(id='core.delivery',status='BLOCKED',note='no player')])
    result, code = run('gate')
    assert code and all(result['counts'][s] == 1 for s in ['FAIL','BLOCKED','N/A'])
    with pytest.raises(ValueError):
        run('init','--root',str(root),'--prompt','reset')
    with pytest.raises(ValueError):
        run('sync','--category','typo')


def test_explicit_output_and_tamper(task):
    root, state, run = task
    (root/'build').mkdir()
    output = root/'build/beam.fsh'
    output.write_text('void main(){}')
    assert 'shader' in run('sync','--file','build/beam.fsh')[0]['scope']
    output.rename(root/'build/new.fsh')
    assert run('gate')[0]['missing'] == ['build/beam.fsh']
    updated, _ = run('sync','--replace-file','build/beam.fsh','build/new.fsh','renamed')
    assert not updated['missing'] and updated['replacements'] and 'shader' in updated['scope']
    path = state/'review.json'
    doc = json.loads(path.read_bytes())
    doc['scope'].pop('shader')
    path.write_text(json.dumps(doc))
    with pytest.raises(ValueError):
        run('gate')


def test_combined_assets():
    report, _ = review.main(['list','--category','held_animation,vfx'])
    assert {'core','animation','held_animation','vfx'} == set(report['guides'])
    assert {'model','vfx'} <= review.detect('只做模型和冰束特效', []).keys()
    assert {'model','vfx','animation','held_animation'} <= review.detect('只做带冰束特效的挥剑动画模型', []).keys()
    assert set(review.detect('只做法杖施法特效', [])) == {'core','vfx'}
