from contextlib import closing
import json
import sqlite3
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


def test_list_matches_requested_scope_only():
    assert set(review.main(['list'])[0]['checks']) == {'core.verify'}
    rows = review.main(['list','--category','machine'])[0]['checks']
    assert 'machine.cycle' in rows and all(k.startswith('machine.') for k in rows)


def test_union_and_change_detection(task):
    root, state, run = task
    assert run('gate')[1] == 1
    base, _ = run('sync','--prompt','做一把持续放冰束的法杖','--add','origin=检查束根')
    assert {'item','held_animation','vfx'} <= base['candidates'].keys()
    assert set(base['checks']) == {'core.verify','extra.origin'}
    (root / 'FX.java').write_text('String fx = "#version 330";')
    report, code = run('gate')
    assert code and 'shader' in report['candidates'] and 'risk.visual' in report['checks']
    report, _ = run('sync','--category','shader','--check','vfx.bloom')
    assert 'vfx.bloom' in report['checks'] and 'vfx.anchor' not in report['checks']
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
    report, _ = run('sync','--category','core,shader')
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


def test_permission_block_requires_a_current_denial_and_checked_alternatives(task):
    _, state, run = task
    r, _ = run('status')
    source = state/'grant.json'
    block = dict(permission='进入隔离测试世界', noAlternative='实测涉及世界内交互，未获准新建且无授权存档', evidence=source.name)
    row = dict(id='core.verify', status='BLOCKED', note='未获授权', evidence=[source.name], permissionBlock=block)
    for data in [dict(operation='test_prepare', launch=False, receipt=dict(phase='discover', status='blocked', nextAction='request_mod')),
                 dict(readyToRun=True), dict(status='pending'), dict(status='offline'), dict(status='menu'),
                 dict(status='server_denied', permissions=dict(serverAuthorized=True)),
                 dict(permission='其他权限', source='fixture', scope='read only', granted=False),
                 dict(status='ready', permissions=dict(serverAuthorized=True))]:
        source.write_text(json.dumps(data))
        with pytest.raises(ValueError):
            submit(run,state,r,[row])
    source.write_text(json.dumps(dict(permission=block['permission'], source='fixture: configuration', scope='read only', granted=False)))
    for change in [dict(noAlternative=' '), dict(permission='日志/文件'), dict(evidence='not-an-attachment')]:
        with pytest.raises(ValueError):
            submit(run,state,r,[dict(row, permissionBlock={**block,**change})])
    with pytest.raises(ValueError):
        submit(run,state,r,[dict(row, status='PASS')])
    submit(run,state,r,[row])
    report, code = run('gate')
    assert code == 1 and report['checks']['core.verify']['permissionBlock']['permission'] == block['permission']
    source.write_text(json.dumps(dict(status='ready')))
    assert run('gate')[0]['counts'] == {'STALE':1}


def test_explicit_output_and_tamper(task):
    root, state, run = task
    (root/'build').mkdir()
    output = root/'build/beam.fsh'
    output.write_text('void main(){}')
    assert 'shader' in run('sync','--file','build/beam.fsh')[0]['candidates']
    output.rename(root/'build/new.fsh')
    assert run('gate')[0]['missing'] == ['build/beam.fsh']
    updated, _ = run('sync','--replace-file','build/beam.fsh','build/new.fsh','renamed')
    assert not updated['missing'] and updated['replacements'] and 'shader' in updated['candidates']
    with closing(sqlite3.connect(state/'review.sqlite')) as db, db:
        doc = json.loads(db.execute('SELECT body FROM review').fetchone()[0])
        doc['scope'].pop('risk')
        db.execute('UPDATE review SET body=?', (json.dumps(doc),))
    with pytest.raises(ValueError):
        run('gate')


def test_combined_assets():
    report, _ = review.main(['list','--category','held_animation,vfx'])
    assert {'core','animation','held_animation','vfx'} == set(report['guides'])
    assert {'model','vfx'} <= review.detect('只做模型和冰束特效', []).keys()
    assert {'model','vfx','animation','held_animation'} <= review.detect('只做带冰束特效的挥剑动画模型', []).keys()
    assert set(review.detect('只做法杖施法特效', [])) == {'core','vfx'}


def test_ingame_scope_uses_changes_not_keywords(task):
    root, state, run = task
    for prompt in ('模组游戏内测试脚本还在吗', '进游戏测试物品', '在游戏内建造一座塔'):
        assert 'ingame' not in run('sync', '--prompt', prompt)[0]['scope']
    (root/'guide.md').write_text('client gameplay')
    (root/'tools.json').write_text('{}')
    assert 'ingame' not in run('status')[0]['scope']
    (root/'Rules.kt').write_text('fun rate(n: Int) = n * 2')
    candidate, code = run('gate')
    assert code == 1 and set(candidate['checks']) == {'core.verify','risk.result'}
    rows = [dict(id='ingame.' + step, status='N/A', note='pure arithmetic', evidence=[str(root/'Rules.kt')])
            for step in ('prepare', 'run')]
    with pytest.raises(ValueError, match='未知'):
        submit(run, state, candidate, rows)
    required, _ = run('sync', '--category', 'ingame')
    assert required['revision'] != candidate['revision'] and required['checks']['ingame.run']['status'] == 'PENDING'
    with pytest.raises(ValueError, match='指定游戏实测'):
        submit(run, state, required, rows)


def test_ingame_preparation_and_rerun(task):
    root, state, run = task
    entry = root/'scenario.json'
    entry.write_text(json.dumps({'steps':[{'type':'action', 'method':'use_item'}],
                                  'verify':[{'type':'assert', 'condition':{'path':'values.hit', 'equals':True}}]}))
    current, _ = run('sync', '--category', 'ingame')
    (state/'preflight.log').write_text('fixture: reviewed input and poll')
    (state/'run.log').write_text('fixture: first use -> hit')
    prep = dict(id='ingame.prepare', status='PASS', mode='project', entry=entry.name,
                note='fixture: prepare charge', evidence=['preflight.log'])
    result = dict(id='ingame.run', status='PASS', runId='first', note='fixture: release and verify hit', evidence=['run.log'])
    with pytest.raises(ValueError, match='先单独记录'):
        submit(run, state, current, [prep, result])
    submit(run, state, current, [prep])
    for invalid in (dict(result, evidence=['preflight.log']), dict(result, evidence=[str(entry)]), dict(result, runId='')):
        with pytest.raises(ValueError):
            submit(run, state, current, [invalid])
    (state/'comparison.log').write_text('fixture: version comparison')
    others = [dict(id=k,status='PASS',note='fixture: other checks',evidence=['comparison.log'])
              for k in current['checks'] if not k.startswith('ingame.')]
    submit(run, state, current, [result, *others])
    assert run('gate')[1] == 0
    with pytest.raises(ValueError, match='先单独记录'):
        submit(run, state, current, [result, prep])
    duplicate = submit(run, state, current, [prep])[0]
    assert duplicate['checks']['ingame.run']['status'] == 'PASS'
    assert submit(run, state, current, [dict(prep, note='same preflight, restated')])[0]['checks']['ingame.run']['status'] == 'PASS'
    assert len([r for r in review.ledger.read(state)['history'] if r['id']=='ingame.prepare']) == 1
    (state/'preflight.log').write_text('fixture: reviewed a different target')
    submit(run, state, current, [prep])
    assert run('gate')[0]['checks']['ingame.run']['status'] == 'STALE'
    for invalid in (result, dict(result, runId='other')):
        with pytest.raises(ValueError):
            submit(run, state, current, [invalid])
    (root/'changed.cfg').write_text('hit=2')
    updated, code = run('gate')
    assert code == 1 and updated['checks']['ingame.run']['status'] == 'STALE'
    submit(run, state, updated, [prep])
    (state/'copy.log').write_bytes((state/'run.log').read_bytes())
    (state/'extra.java').write_text('class Changed {}')
    for invalid in (result, dict(result, runId='next', evidence=['copy.log']),
                    dict(result, runId='next', evidence=['copy.log','extra.java'])):
        with pytest.raises(ValueError):
            submit(run, state, updated, [invalid])
    (state/'second.log').write_text('fixture: next use -> hit 2')
    submit(run, state, updated, [dict(result, runId='next', evidence=['copy.log','second.log']), *others])
    assert run('gate')[1] == 0
    (state/'preflight.log').write_text('changed preflight')
    stale, code = run('gate')
    assert code == 1 and stale['checks']['ingame.run']['status'] == 'STALE'


def test_ingame_existing_entry_inline_and_invalid_input(tmp_path):
    root, state = tmp_path/'project', tmp_path/'ledger'
    root.mkdir()
    entry = root/'ContainerTest.kt'
    entry.write_text('fun checkMenu() { openMenu(); check(slot(1).isEmpty) }')
    (root/'notes.md').write_text('documentation only')
    (root/'empty.py').write_text('  \n')
    (root/'empty.json').write_text('{}')
    (root/'shell.json').write_text('{"steps": [], "verify": []}')
    (tmp_path/'outside.py').write_text('run()')
    def run(action, *args):
        return review.main([action, '--state', str(state), *args])
    original, _ = run('init', '--root', str(root), '--prompt', '查验现有客户端', '--file', entry.name)
    assert 'ingame' not in original['scope']
    report, _ = run('sync','--category','ingame')
    (state/'batch.log').write_text('fixture: openMenu -> assertSlot')
    prep = dict(id='ingame.prepare', status='PASS', mode='project', note='fixture: menu', evidence=['batch.log'])
    for bad in ('missing.kt', '../outside.py', 'empty.py', 'empty.json', 'shell.json', 'notes.md', str(entry)):
        with pytest.raises(ValueError):
            submit(run, state, report, [dict(prep,entry=bad)])
    recorded = submit(run, state, report, [dict(prep,entry=entry.name)])[0]
    assert str(entry.resolve()) in recorded['checks']['ingame.prepare']['evidence']
    once = dict(prep, mode='inline', note='fixture: one-off inventory read')
    assert submit(run, state, report, [once])[0]['checks']['ingame.prepare']['mode'] == 'inline'
    result = dict(id='ingame.run', status='PASS', runId='menu', note='fixture: observed empty slot', evidence=['slots.log'])
    (state/'slots.log').write_text('fixture: menu slot1 empty')
    assert submit(run, state, report, [result])[0]['checks']['ingame.run']['status'] == 'PASS'


@pytest.mark.parametrize('first', ['FAIL', 'BLOCKED'])
def test_ingame_failed_run_needs_fresh_id_and_evidence(task, first):
    root, state, run = task
    report, _ = run('sync','--category','ingame')
    (state/'inline.log').write_text('fixture: test assert')
    (state/'failed.log').write_text('fixture: failed observation')
    (state/'fresh.log').write_text('fixture: new observation')
    submit(run, state, report, [dict(id='ingame.prepare', status='PASS', mode='inline',
                                     note='fixture: single check', evidence=['inline.log'])])
    result = dict(id='ingame.run', status=first, runId='broken', note='fixture: failed', evidence=['failed.log'])
    response, _ = submit(run, state, report, [result])
    assert response['checks']['ingame.run']['runId'] == 'broken'
    with pytest.raises(ValueError, match='runId'):
        submit(run, state, report, [dict(result,status='PASS',evidence=['fresh.log'])])
    with pytest.raises(ValueError, match='独立运行证据'):
        submit(run, state, report, [dict(result,status='PASS',runId='next')])
    submit(run, state, report, [dict(result,status='PASS',runId='next',note='fixture: retest',evidence=['fresh.log'])])


@pytest.mark.parametrize('delivery', ['fabric/src/main/java/game/Tool.java', 'fabric/src/main/resources/assets/game/menu.png',
                                      'qa/ice/minecraft-tests/setup.ts', 'qa/ice/resourcepacks/demo.zip', 'qa/ice/config/behavior.toml'])
def test_ingame_runtime_noise_and_delivery(task, delivery):
    root, state, run = task
    def put(name, content='fixture'):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    put('fabric/build.gradle.kts')
    put('qa/ice/minecraft-tests/setup.ts','assert(use());')
    put('qa/ice/logs/latest.log')
    for bad in ('.', '../outside', 'fabric/src/main/resources', str(root/'qa/ice')):
        with pytest.raises(ValueError, match='运行目录'):
            run('sync','--run-dir',bad)
    base, _ = run('sync','--category','ingame','--run-dir','qa/ice')
    assert base['runDirs'] == ['qa/ice']
    (state/'preflight.log').write_text('fixture: use action')
    submit(run, state, base, [dict(id='ingame.prepare', status='PASS', mode='project', entry='qa/ice/minecraft-tests/setup.ts',
                                   note='fixture: use', evidence=['preflight.log'])])
    for path in ('fabric/build/classes/demo.class','fabric/build/libs/demo.jar','fabric/run/logs/latest.log',
                 'fabric/run/saves/World/level.dat','qa/ice/logs/latest.log','qa/ice/saves/Test/playerdata/demo.dat',
                 'qa/ice/options.txt','qa/ice/screenshots/example.png'):
        put(path,'new noise')
    stable, _ = run('status')
    assert stable['revision'] == base['revision'] and stable['checks']['ingame.prepare']['status'] == 'PASS'
    put(delivery,'changed')
    assert run('gate')[0]['checks']['ingame.prepare']['status'] == 'STALE'
    tracked, _ = run('sync','--file','fabric/build/libs/demo.jar')
    put('fabric/build/libs/demo.jar','new package')
    assert run('gate')[0]['revision'] != tracked['revision']


@pytest.mark.parametrize('prompt', ['修改法杖的显示名称', '只翻译蓄力武器的提示文字', '调整界面文本'])
def test_one_static_result(task, prompt):
    root, state, run = task
    f = root/'assets/example/lang/zh_cn.json'
    f.parent.mkdir(parents=True)
    f.write_text('{"item.example.tool":"新名称"}', encoding='utf8')
    r, _ = run('sync','--prompt',prompt)
    assert set(r['checks']) == {'core.verify'}
    assert json.loads(f.read_bytes()) == {'item.example.tool':'新名称'}
    run('record','--revision',r['revision'],'--note','解析并比对引用键与目标词条','--evidence',str(f))
    assert run('gate')[1] == 0


def risk_row(key, proof, **kw):
    return dict(id=key, status='PASS', note='fixture: compare output', expected='count 4',
                observed='count 4', evidence=[proof], **kw)


@pytest.mark.parametrize('name,code,proof', [
    ('Rate.kt', 'fun multiply(n: Int) = n*2', 'property test: multiply(2) == 4'),
    ('Service.java', 'private int total(int n){return n*2;}', 'compile: Service + Caller OK'),
    ('MachineBlockEntity.java','void finish(){output.grow(4);}', 'GameTest: cycle 1 -> 4; blocked -> 0; reload -> 4'),
    ('data/demo/recipe/item.json','{"result":{"count":4}}','dedicated: recipe output count=4'),
])
def test_independent_and_server_results(task, name, code, proof):
    root, state, run = task
    file = root/name
    file.parent.mkdir(exist_ok=True, parents=True)
    file.write_text(code)
    report, _ = run('status')
    assert set(report['checks']) == {'core.verify', 'risk.result'}
    (state/'test.log').write_text(proof)
    row = risk_row('risk.result','test.log')
    for invalid in [dict(row, evidence=[str(file)]), dict(row,observed=''), dict(row,status='N/A')]:
        with pytest.raises(ValueError):
            submit(run,state,report,[invalid])
    submit(run,state,report,[row,dict(row,id='core.verify')])
    assert run('gate')[1] == 0


def test_mixed_risks_and_correction(task):
    root, state, run = task
    f = root/'Controls.java'
    f.write_text('void keyPressed(){sendToServer();} void save(){tag.putInt("age",4);} void fx(){drawIcon();}')
    report, _ = run('sync','--prompt','只改名','--category','machine')
    assert {'risk.compat','risk.client','risk.visual','risk.result'} <= report['checks'].keys()
    assert 'ingame.run' not in report['checks']
    (state/'logic.log').write_text('fixture: tag old age=4 -> new age=4')
    for key in ('risk.visual','risk.client'):
        with pytest.raises(ValueError):
            submit(run,state,report,[risk_row(key,'logic.log')])
    for path in ('missing', 'review.json', 'review.sqlite', 'logic.log', str(f)):
        with pytest.raises(ValueError):
            run('sync','--correct','machine','not a machine',path)
    (state/'scope.diff').write_text('Controls.java: keyPressed -> sendToServer, no inventory or machine changes')
    corrected, _ = run('sync','--correct','machine','input only','scope.diff','--category','ingame')
    assert 'machine' not in corrected['scope'] and 'machine.cycle' in corrected['corrected']
    assert {'ingame.prepare','ingame.run','risk.visual','risk.compat'} <= corrected['checks'].keys()
    assert 'risk.client' not in corrected['checks'] and run('gate')[1] == 1
    (state/'scope.diff').write_text('changed')
    assert 'machine.cycle' in run('gate')[0]['checks']


def test_client_correction_cannot_hide_detected_risk(task):
    root, state, run = task
    f = root/'Keys.java'
    f.write_text('void keyPressed(){run();}')
    run('sync','--category','ingame')
    (state/'path.log').write_text('Keys.java: local harness, no real input')
    r, _ = run('sync','--correct','ingame','isolated','path.log')
    assert 'risk.client' in r['checks'] and 'ingame.run' not in r['checks']
    r, _ = run('sync','--correct','risk.client','test callback only','path.log')
    assert set(r['checks']) == {'core.verify','risk.result'}
    f.write_text('void keyPressed(){sendToServer();}')
    assert 'ingame.prepare' in run('gate')[0]['checks']


def test_blocked_client_decision_can_be_resolved_with_new_equivalent_coverage(task):
    root, state, run = task
    (root/'Keys.java').write_text('void keyPressed(){run();}')
    (state/'before.log').write_text('Keys.java: local scope not yet known')
    r, _ = run('status')
    submit(run,state,r,[dict(id='risk.client',status='BLOCKED',note='checking scope',evidence=['before.log'])])
    with pytest.raises(ValueError):
        run('sync','--correct','risk.client','unconfirmed','before.log')
    (state/'after.log').write_text('Keys.java: local callback invoked, no client state, expected=4 observed=4')
    r, _ = run('sync','--correct','risk.client','local callback verified','after.log')
    assert 'risk.client' in r['corrected'] and 'ingame.run' not in r['checks']
    assert 'risk.client' not in run('gate')[0]['checks']
    (state/'after.log').write_text('changed')
    assert run('gate')[0]['checks']['risk.client']['status']=='BLOCKED'


def test_unrelated_bookkeeping_keeps_verified_scoped_runs(task):
    root, state, run = task
    (root/'rules.txt').write_text('input')
    (root/'first.txt').write_text('unrelated')
    r, _ = run('sync','--category','ingame','--file','first.txt')
    for name in ('prepare','run'):
        (state/name).write_text('fixture: '+name)
        submit(run,state,r,[dict(id='ingame.' + name,mode='inline',runId='scoped',status='PASS',
                                 note=name,inputs=['rules.txt'],evidence=[name])])
    (root/'first.txt').rename(root/'second.txt')
    r, _ = run('sync','--replace-file','first.txt','second.txt','renamed')
    assert r['checks']['ingame.run']['status']=='PASS'
    r, _ = run('sync','--run-dir','qa/other')
    assert r['checks']['ingame.run']['status']=='PASS'
    r, _ = run('sync','--invalidate')
    assert r['checks']['ingame.run']['status']=='STALE'


def test_local_reuse_and_shared_dependency(task):
    root, state, run = task
    (root/'Recipe.java').write_text('return 4;')
    (root/'scene.frag').write_text('void main(){gl_FragColor=vec4(1);}')
    r, _ = run('status')
    (state/'result.log').write_text('fixture: expected=4 received=4')
    (state/'frames.log').write_text('fixture: mediaId=frame-1234 actual pixels sampled')
    rows = [risk_row('core.verify','result.log'), risk_row('risk.result','result.log',inputs=['Recipe.java']),
            risk_row('risk.visual','frames.log',inputs=['scene.frag'],mediaId='frame-1234')]
    submit(run,state,r,rows)
    assert run('gate')[1] == 0
    (root/'Recipe.java').write_text('return 5;')
    r, code = run('gate')
    assert code and r['checks']['risk.visual']['status'] == 'PASS' and r['checks']['risk.result']['status'] == 'STALE'
    with pytest.raises(ValueError,match='旧证据'):
        submit(run,state,r,[rows[1]])
    (state/'rerun.log').write_text('fixture: expected=5 received=5')
    submit(run,state,r,[rows[0],dict(rows[1],expected='5',observed='5',evidence=['rerun.log'])])
    assert run('gate')[1] == 0
    r, _ = run('sync','--invalidate-check','risk.visual')
    assert r['counts'] == {'PASS':2,'STALE':1}
    (root/'gradle.properties').write_text('target=changed')
    assert run('gate')[0]['counts'] == {'STALE':3}


@pytest.mark.parametrize('status', ['FAIL', 'BLOCKED'])
def test_correction_cannot_discard_recorded_failure(task, status):
    root, state, run = task
    r, _ = run('sync','--category','ingame','--check','machine.cycle')
    (state/'analysis.log').write_text('ingame: machine.cycle in fixture')
    submit(run,state,r,[dict(id=k,status=status,note='unverified path') for k in ('ingame.run','machine.cycle')])
    for target in ('ingame','machine','machine.cycle'):
        with pytest.raises(ValueError, match='不能通过纠偏'):
            run('sync','--correct',target,'wrong scope','analysis.log')
    with pytest.raises(ValueError, match='改签'):
        submit(run,state,r,[dict(id='machine.cycle',status='N/A',note='not applicable',evidence=['analysis.log'])])
    assert run('gate')[1] == 1


def test_project_media_with_inspection_record_needs_blind_review(task):
    import base64
    root, state, run = task
    f = root/'assets/test/textures/gui/map.png'
    f.parent.mkdir(parents=True)
    f.write_bytes(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jRZkAAAAASUVORK5CYII='))
    (root/'inspection.log').write_text('fixture: map.png 1x1 opaque pixel inspected')
    r, _ = run('status')
    row = risk_row('risk.visual',str(f))
    with pytest.raises(ValueError, match='独立结果'):
        submit(run,state,r,[row])
    row.update(evidence=[str(f),str(root/'inspection.log')],expected='opaque',observed='opaque at 0,0')
    submit(run,state,r,[row,dict(row,id='core.verify')])
    pending, code = run('gate')
    assert code == 1 and pending['checks']['risk.texture']['status'] == 'PENDING'
    with pytest.raises(ValueError, match='textureReview'):
        submit(run,state,r,[dict(row,id='risk.texture')])
    check = dict(row,id='risk.texture',authors=['artist'],textureReview='reader.json',
                 evidence=[str(f),'reader.json'])
    item = dict(asset=f.relative_to(root).as_posix(),sha256=review.digest(f),view=str(f),
                blind='fixture: opaque surface',reference='fixture: flat UI',
                identity=dict(verdict='PASS',reason='surface visible'),
                material=dict(verdict='PASS',reason='opaque'),style=dict(verdict='PASS',reason='flat like reference'))
    receipt = dict(method='subagent',reviewer='reader',items=[item])
    def sign(payload):
        (state/'reader.json').write_text(json.dumps(payload))
        return submit(run,state,r,[check])
    for bad, message in [(dict(receipt,method='subagent_fork'), '继承'), (dict(receipt,reviewer=' Artist '),'自审'),
                         (dict(receipt,items=[dict(item,blind=' ')]),'原答'),
                         (dict(receipt,items=[dict(item,view='reader.json')]),'画面'),
                         (dict(receipt,items=[dict(item,sha256='old')]),'本版')]:
        with pytest.raises(ValueError, match=message):
            sign(bad)
    for field in ('identity','material','style'):
        with pytest.raises(ValueError,match=field):
            sign(dict(receipt,items=[{**item,field:dict(verdict='FAIL',reason='fixture')}]))
    sign(receipt)
    assert run('gate')[1] == 0
    f.write_bytes(f.read_bytes()+b'new fixture revision')
    r, code = run('gate')
    assert code == 1 and r['checks']['risk.texture']['status'] == 'STALE'
    item['sha256'] = review.digest(f)
    with pytest.raises(ValueError,match='新建'):
        sign(receipt)
    other = root/'tile.png'
    other.write_bytes(f.read_bytes())
    r, _ = run('status')
    receipt['reviewer'] = 'second'
    with pytest.raises(ValueError,match='漏项'):
        sign(receipt)
    receipt['items'].append(dict(item,asset='tile.png'))
    assert sign(receipt)[0]['checks']['risk.texture']['status'] == 'PASS'
    other.write_bytes(other.read_bytes()+b'new')
    r, _ = run('status')
    receipt['reviewer'] = 'third'
    receipt['items'][1]['sha256'] = review.digest(other)
    receipt['items'][0]['reuse'] = 'reader'
    with pytest.raises(ValueError,match='复用'):
        sign(receipt)
    receipt['items'][0]['reuse'] = 'second'
    receipt['items'].append(dict(receipt['items'][1],blind='fixture: alternate view'))
    signed = sign(receipt)[0]['checks']['risk.texture']['textureSigned']
    assert set(signed.values()) == {'second','third'} and len(signed) == 3
    (state/'reader.json').write_text('{}')
    assert run('gate')[0]['checks']['risk.texture']['status'] == 'STALE'


@pytest.mark.parametrize('status', ['FAIL', 'BLOCKED'])
def test_partial_texture_failure_keeps_only_unaffected_signatures(task, status):
    root, state, run = task
    for name in ('a.png','b.png'):
        (root/name).write_bytes(b'\x89PNG\r\n\x1a\nfixture')
    finding = dict(verdict='PASS',reason='fixture: matches the sample')
    def item(name):
        return dict(asset=name,sha256=review.digest(root/name),view=str(root/name),blind='fixture surface',
                    reference='fixture swatch',identity=finding,material=finding,style=finding)
    def sign(name, items, result):
        path = state/(name+'.json')
        path.write_text(json.dumps(dict(method='subagent',reviewer=name,items=items)))
        row = risk_row('risk.texture',path.name,textureReview=path.name,authors=['artist'])
        row['evidence'].extend(str(root/p) for p in ('a.png','b.png'))
        return submit(run,state,run('status')[0],[dict(row,status=result)])[0]['checks']['risk.texture']
    a, b = item('a.png'), item('b.png')
    failed = dict(b,style=dict(verdict=status,reason='fixture: mismatched edge'))
    first = sign('one',[a,b,failed],status)
    assert list(first['textureSigned'].values()) == ['one']
    (root/'b.png').write_bytes((root/'b.png').read_bytes()+b'edited')
    second = sign('two',[dict(a,reuse='one'),item('b.png')],'PASS')
    assert set(second['textureSigned'].values()) == {'one','two'}


def test_texture_delivery_and_adjacent_cases(task):
    root, state, run = task
    (root/'screenshots').mkdir()
    (root/'screenshots/frame.png').write_bytes(b'capture')
    (root/'scene.frag').write_text('void main() {}')
    assert 'risk.texture' not in run('sync','--prompt','仅审查贴图方案')[0]['checks']
    for asset in ['textures/block/wall.png','pin.webp']:
        file = root/asset
        file.parent.mkdir(exist_ok=True,parents=True)
        file.write_bytes(b'fixture')
    assert run('status')[0]['risks']['risk.texture'] == ['pin.webp','textures/block/wall.png']
    assert 'screenshots/frame.png' in run('sync','--file','screenshots/frame.png')[0]['risks']['risk.texture']


def test_texture_correction_only_removes_preview(task):
    root, state, run = task
    for name in ('item.png','preview.png'):
        (root/name).write_bytes(b'fixture')
    (state/'scope.log').write_text('preview.png is not shipped')
    with pytest.raises(ValueError,match='逐件'):
        run('sync','--correct','risk.texture','preview','scope.log')
    run('sync','--correct','risk.texture:preview.png','preview','scope.log')
    assert run('status')[0]['risks']['risk.texture'] == ['item.png']
    submit(run,state,run('status')[0],[dict(id='risk.texture',status='FAIL',note='wrong material')])
    assert run('status')[0]['risks']['risk.texture'] == ['item.png']
    with pytest.raises(ValueError,match='不能通过纠偏'):
        run('sync','--correct','risk.texture:item.png','preview','scope.log')
    (state/'scope.log').write_text('new evidence')
    assert run('status')[0]['risks']['risk.texture'] == ['item.png','preview.png']


@pytest.mark.parametrize('status',['FAIL','BLOCKED'])
def test_failed_texture_reviewer_must_be_replaced(task,status):
    root, state, run = task
    (root/'item.png').write_bytes(b'example')
    r,_ = run('status')
    source = state/'failed.json'
    source.write_text(json.dumps(dict(method='subagent',reviewer='first',items=[])))
    row = risk_row('risk.texture',source.name,textureReview=source.name,authors=['artist'])
    submit(run,state,r,[dict(row,status=status)])
    source.write_text(json.dumps(dict(method='subagent',reviewer='first',items=[{}])))
    with pytest.raises(ValueError,match='新建'):
        submit(run,state,r,[row])


def test_plain_success_is_not_result_evidence(task):
    root, state, run = task
    (root/'Rate.kt').write_text('fun rate()=4')
    r, _ = run('status')
    for content in ('PASS','{"success":true}','{"revision":"old","results":[]}'):
        (state/'report.log').write_text(content)
        with pytest.raises(ValueError, match='独立结果|非空证据'):
            submit(run,state,r,[risk_row('risk.result','report.log')])


@pytest.mark.parametrize('prompt', ['修复游戏内牵引像平移，触手移动时抽搐', '实测起重臂猛拉吊篮',
                                    '修复收绳时的插值回跳', '验收链锤受阻动作的冲击感', '修好游戏内重锤挥击动画，打击感太软',
                                    '修复游戏内移动动画抖动并补音效', '游戏内牵引动画需要有传力感'])
def test_motion_contract_cannot_be_signed_as_hit_or_still(task, prompt):
    root, state, run = task
    r, _ = run('sync', '--prompt', prompt)
    assert set(r['checks']) == {'core.verify'} and 'animation' in r['candidates']
    (root/'Render.java').write_text('void render(){phase=moveTick()+partialTick;}')
    r, _ = run('status')
    assert 'risk.continuity' not in r['checks']
    assert ('risk.force' in r['checks']) == (prompt not in ('修复收绳时的插值回跳','修复游戏内移动动画抖动并补音效'))
    r, _ = run('sync','--prompt','另验动作力度和流畅性','--check','risk.force','--check','risk.continuity')
    assert set(review.MOTION) <= r['checks'].keys()
    (state/'sample.log').write_text('mediaId=clip07 coverage=incomplete fps=7.017')
    old = [risk_row(k, 'sample.log', mediaId='clip07') for k in ('core.verify', 'risk.result', 'risk.visual')]
    submit(run, state, r, old)
    assert run('gate')[1] == 1
    for k in review.MOTION:
        with pytest.raises(ValueError, match='motionPlan'):
            submit(run, state, r, [dict(old[-1], id=k, note='已命中，未判断流畅度')])


@pytest.mark.parametrize('prompt', ['游戏内静态展品', '游戏内输送带按设计恒速移动', '只改猛拉技能的伤害判定',
                                    '只改冲击动作的贴图', '修复移动速度属性，动画不变', '修复挥砍动画的音效'])
def test_adjacent_work_has_no_motion_obligation(task, prompt):
    root, state, run = task
    (root/'Render.java').write_text('void render(){drawIcon();}')
    r, _ = run('sync', '--prompt', prompt, '--category', 'ingame')
    assert not set(review.MOTION).intersection(r['checks'])


def test_ingame_motion_recheck_and_scoped_evidence(task):
    root, state, run = task
    (root/'tool.animation.json').write_text('{}')
    offline, _ = run('sync', '--prompt', '做猛拉动画')
    assert not set(review.MOTION).intersection(offline['checks'])
    r, _ = run('sync', '--category', 'ingame')
    assert set(review.MOTION).intersection(r['checks']) == {'risk.force'}
    r, _ = run('sync','--prompt','另验流畅性','--check','risk.continuity')
    assert set(review.MOTION) <= r['checks'].keys()
    # 模拟归档结构，仅用于台账测试。
    capture = dict(scene='world', trigger='hoist', view='fixed')
    case = dict(track='independent_rig', condition='load', mode='smooth', relation='载荷相对吊臂', requires=capture)
    plan = dict(source='client', build='test', author='fixture', cases=[dict(case, id='lift', window='full'),
                                                                      dict(case, id='stop', criticalOf='lift')])
    (state/'plan.json').write_text(json.dumps(plan))
    frames = [dict(index=i, render=2*i, ms=i*40) for i in range(6)]
    record = dict(build='test', track=case['track'], condition='load', capture=capture, trace='world:1',
                  media='clip07', covered=True, continuous=True, observed='stop at 4', verdict='accept', reviewer='reviewer',
                  bad='reversed', boundary='rebound', original=True, coverage='complete', blind='taut, lift, stop')
    records = dict(source='client', plan_sha256=review.digest(state/'plan.json'),
                   records=[dict(record, id='lift', frames=frames), dict(record, id='stop', frames=frames[2:5])])
    (state/'clip.log').write_text('mediaId=clip07 capture fixture')
    rows = [dict(risk_row(k, 'clip.log'), inputs=['tool.animation.json'], motionPlan='plan.json',
                 motionRecords='frames.json', evidence=['clip.log','plan.json','frames.json']) for k in review.MOTION]
    def save():
        (state/'frames.json').write_text(json.dumps(records))
    save()
    with pytest.raises(ValueError, match='独立采集回执'):
        submit(run, state, r, [dict(rows[0], evidence=['plan.json','frames.json'])])
    (state/'clip.log').write_text('{"mediaId":"clip070"}')
    with pytest.raises(ValueError, match='独立采集回执'):
        submit(run, state, r, rows)
    (state/'clip.log').write_text('mediaId=clip07 coverage=incomplete fps=7.017')
    with pytest.raises(ValueError, match='覆盖不完整'):
        submit(run, state, r, rows)
    receipts = [dict(mediaId='clip070', coverage='complete'), dict(mediaId='clip07', coverage='incomplete')]
    (state/'archive.json').write_text(json.dumps(dict(tracks=receipts), indent=2))
    with pytest.raises(ValueError, match='覆盖不完整'):
        submit(run, state, r, [dict(rows[1], evidence=['plan.json','frames.json','archive.json'])])
    (state/'clip.log').write_text('{"mediaId":"clip07"}')
    frames[-1]['ms'] = 713
    save()
    with pytest.raises(ValueError, match='24 FPS'):
        submit(run, state, r, rows)
    frames[-1]['ms'] = 200
    save()
    submit(run, state, r, rows)
    r, _ = run('sync', '--invalidate-check', 'risk.force')
    assert r['checks']['risk.force']['status'] == 'STALE' and r['checks']['risk.continuity']['status'] == 'PASS'
    (state/'extra.log').write_text('another unrelated document')
    with pytest.raises(ValueError, match='旧记录'):
        submit(run, state, r, [dict(rows[0], evidence=rows[0]['evidence']+['extra.log'])])
    (state/'frames.json').write_text(json.dumps(records)+'\n')
    with pytest.raises(ValueError, match='旧记录'):
        submit(run, state, r, [rows[0]])
    r, _ = run('sync', '--prompt', '玩家反馈移动抽搐')
    assert all(r['checks'][k]['status'] == 'STALE' for k in review.MOTION)
    assert len(review.ledger.read(state)['history']) == 2
    for entry in records['records']:
        entry['media'] = 'clip08'
    save()
    (state/'clip.log').write_text('{"mediaId":"clip08"}')
    updated, _ = submit(run, state, r, rows)
    assert all(updated['checks'][k]['status'] == 'PASS' for k in review.MOTION)

    # 经确认的实测可分别签其余项，核销后原帧变动只使引用它的专项失效。
    (state/'prep.log').write_text('fixture: verify trigger')
    submit(run, state, updated, [dict(id='ingame.prepare', status='PASS', note='ready', mode='inline', evidence=['prep.log'])])
    submit(run, state, updated, [dict(id='ingame.run', status='PASS', note='triggered', runId='demo', evidence=['clip.log']),
                                  risk_row('core.verify', 'prep.log'), risk_row('risk.visual','clip.log',mediaId='clip08')])
    assert run('gate')[1] == 0
    records['records'][0]['coverage'] = 'incomplete'
    save()
    report, code = run('gate')
    assert code == 1 and report['counts']['STALE'] == 2
