"""隔离工程中验证正式构建和工作单失效范围。盲审使用协议夹具，不评价画质。"""
from contextlib import contextmanager
import os
from pathlib import Path
import shutil
import subprocess
from zipfile import ZipFile

import pytest

from scripts import asset_manager
from test_asset_manager import Session, auth, edit, existing, isolated_records, project
from test_assets_native import png, put


pytestmark = pytest.mark.usefixtures('isolated_records')
RESOURCES = 'src/main/resources/'


def publish_textures(session, textures, *, dependencies=()):
    paths = {RESOURCES + name: data for name, data in textures.items()}
    assets = [session.call('create', type='icon', name=Path(path).stem, exports=[path],
                           dependencies=list(dependencies))['id'] for path in paths]
    ticket = session.call('checkout', assets=assets)
    for row in ticket['files']:
        Path(row['copy']).write_bytes(paths[row['path']])
        assert not (session.root / row['path']).exists()
    report = session.certify(textures_only=True)
    assert set(report['risks']['risk.texture']) == paths.keys()
    result = asset_manager.execute(session.root, 'commit', dict(**auth(ticket), texturesOnly=True, summary='fixture'),
                                   actor=session.actor, state=session.state, reviewers=('fixture-reader',))
    assert result['texturesOnly']
    gate = session.review('gate')
    assert not gate['pending'] and not gate['complete']
    assert gate['checks']['risk.texture']['status'] == 'PASS'
    for path, data in paths.items():
        assert (session.root / path).read_bytes() == data
    return ticket['work']


@contextmanager
def held_out(project, relative):
    """仅暂移本用例创建的单个文件到工程旁，保留其余输入与上次构建输出。"""
    source = (project / relative).resolve(strict=True)
    target = project.parent / source.name
    assert source.is_relative_to(project.resolve()) and source.is_file() and not target.exists()
    source.rename(target)
    try:
        yield
    finally:
        assert target.resolve(strict=True) == project.parent.resolve() / source.name and not source.exists()
        target.rename(source)


# 标准资源任务只复制文件；夹具的 check 从普通输出解析模型引用，不读取工作单或额外资源目录。
BUILD = b"""plugins { id 'java' }
check {
    dependsOn processResources
    doLast {
        def root = tasks.processResources.destinationDir
        fileTree(root).matching { include 'assets/*/models/item/*.json' }.each { model ->
            new groovy.json.JsonSlurper().parse(model).textures.values().each { id ->
                def (namespace, path) = id.split(':')
                def relative = "assets/${namespace}/textures/${path}.png"
                if (!new File(root, relative).isFile()) throw new GradleException("Missing texture: $relative")
            }
        }
    }
}
"""


def test_normal_build_consumes_all_reviewed_textures_and_detects_one_missing(project, tmp_path):
    gradle = shutil.which('gradle')
    if not gradle:
        pytest.skip('需要系统 Gradle 和 JDK，禁止下载 wrapper')
    put(project, 'settings.gradle', b"rootProject.name = 'fixture'")
    put(project, 'build.gradle', BUILD)
    env = {**os.environ, 'GRADLE_USER_HOME': str(tmp_path / 'gradle-home')}

    def build():
        return subprocess.run([gradle, '--offline', '--no-daemon', 'build'], cwd=project, env=env,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)

    art = Session(project, 'icons')
    overlay = 'assets/ink/textures/item/lens_glow.png'
    textures = {'assets/ink/textures/item/lens.png': png(), overlay: png(b'\0\xff\x80\0\xff')}
    publish_textures(art, textures)
    model = 'assets/ink/models/item/lens.json'
    model_bytes = put(project, RESOURCES + model, {'parent': 'minecraft:item/generated', 'textures': {
        'layer0': 'ink:item/lens', 'layer1': 'ink:item/lens_glow'}}).read_bytes()
    first = build()
    assert first.returncode == 0, first.stdout
    with ZipFile(project / 'build/libs/fixture.jar') as jar:
        assert {name: jar.read(name) for name in jar.namelist() if name.startswith('assets/') and not name.endswith('/')} == {
            **textures, model: model_bytes}
    assert art.review('gate')['checks']['risk.texture']['status'] == 'PASS'

    with held_out(project, RESOURCES + overlay):
        assert [row['path'] for row in art.call('scan')['missing']] == [RESOURCES + overlay]
        second = build()
        assert second.returncode != 0 and b'Missing texture: ' + overlay.encode() in second.stdout, second.stdout
        gate = art.review('gate')
        assert not gate['complete'] and gate['missing'] == [RESOURCES + overlay]


@pytest.mark.parametrize('also_tracked', [False, True])
def test_gate_tracks_published_files_not_intentional_code_removals(project, also_tracked):
    code = 'src/main/java/Obsolete.java'
    put(project, code, b'class Obsolete {}')
    art = Session(project, 'art')
    icon = 'assets/ink/textures/item/brush.png'
    work = publish_textures(art, {icon: png()})
    art.call('track', work=work, paths=[code])
    path = RESOURCES + icon
    if also_tracked:
        art.review('sync', '--file', path)
    with held_out(project, code):
        art.certify()
        assert art.review('gate')['complete']
        with held_out(project, path):
            gate = art.review('gate')
            assert not gate['complete'] and gate['missing'] == [path]
        restored = art.review('gate')
        assert not restored['missing'] and restored['complete']


@pytest.mark.parametrize('change', ['unrelated', 'upstream', 'shared_build', 'unknown_image', 'unknown_code'])
def test_cross_order_texture_checks(project, change):
    palette = existing(project, 'palette').relative_to(project).as_posix()
    owner = Session(project, 'art')
    icon = 'assets/ink/textures/item/pen.png'
    publish_textures(owner, {icon: png()}, dependencies=['palette'])
    owner.certify()
    before = owner.review('gate')
    assert before['complete']
    other = Session(project, 'other')
    path = RESOURCES + 'assets/paper/textures/item/pen.png'
    if change == 'unrelated':
        other.call('create', type='icon', name='paper-pen', exports=[path])
        ticket = other.call('checkout', asset='paper-pen')
        edit(ticket, png(b'\0\xff\0\0\xff'))
        other.commit(ticket)
    elif change == 'upstream':
        path = palette
        ticket = other.call('checkout', asset='palette')
        edit(ticket, b'changed palette')
        other.commit(ticket)
    elif change == 'shared_build':
        path = 'build.gradle'
        ticket = other.call('track', paths=[path])
        put(project, path, b"version = '2'")
        other.certify()
        other.call('track', work=ticket['work'], finish=True)
    elif change == 'unknown_image':
        put(project, path, png())
    else:
        path = 'src/main/java/Rules.java'
        put(project, path, b'class Rules { int cost() { return 5; } }')

    after = owner.review('gate')
    assert path in after['allChanged']
    assert after['complete'] == (change == 'unrelated')
    assert (before['revision'] == after['revision']) == (change == 'unrelated')
    assert set(after['foreign']) == ({path} if change == 'unrelated' else set())
    assert after['unassigned'] == ([path] if change == 'unknown_image' else [])
    assert after['risks']['risk.texture'] == [RESOURCES + icon]
    statuses = {key: row['status'] for key, row in after['checks'].items()}
    assert statuses['risk.texture'] == ('STALE' if change == 'upstream' else 'PASS')
    for key in ('core.verify', 'risk.visual'):
        assert statuses[key] == ('PASS' if change in ('unrelated', 'unknown_image') else 'STALE')
    if change == 'unrelated':
        assert after['foreign'][path]['work'] == ticket['work']
    elif change == 'upstream':
        assert palette in after['affected'][RESOURCES + icon] and palette in after['changed']
    elif change == 'shared_build':
        assert path in after['changed']
    elif change == 'unknown_image':
        assert after['blocked'] and path not in after['changed']
    else:
        assert statuses['risk.result'] == 'PENDING' and path in after['risks']['risk.result']
