"""临时目录中的协议/二进制结构夹具，不连接编辑器、游戏或真实资产库。"""
import json
import struct
import zlib
from pathlib import Path

import pytest

from scripts.mc_assets import native


def put(root, path, body=b'opaque'):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(body if isinstance(body, bytes) else json.dumps(body).encode())
    return target


def test_discovery_is_read_only_and_keeps_ambiguous_files_separate(tmp_path, monkeypatch):
    root = tmp_path / 'project'
    lib = root / 'mod-assets'
    put(root, '.mod-assets.json', {'categories': {'icon': '手绘/战斗'}})
    put(root, 'blockbench.config.json', {'assetRoot': 'mod-assets\\原稿\\BB'})
    items = {
        'mod-assets/手绘/战斗/alt.png': ('source', 'icon', ''),
        'mod-assets/pack/unknown.ext': ('source', 'file', ''),
        'mod-assets/references/tone.wav': ('source', 'reference', ''),
        'mod-assets/previews/test.gif': ('preview', 'video', ''),
        'mod-assets/evidence/game.mp4': ('evidence', 'video', ''),
        'mod-assets/deliveries/package.zip': ('export', 'file', ''),
        'mod-assets/原稿/BB/cog/cog.bbmodel': ('native', 'model', ''),
        'mod-assets/原稿/BB/cog/textures/一.png': ('native', 'texture', ''),
        'mod-assets/原稿/BB/cog/cog.animation.json': ('native', 'animation', ''),
        'blockbench-assets/legacy/legacy.bbmodel': ('native', 'model', ''),
        'common/src/main/resources/assets/a1/textures/item/gem.png': ('export', 'icon', 'a1:textures/item/gem.png'),
        'fabric/src/client/resources/assets/a1/textures/item/gem.png': ('export', 'icon', 'a1:textures/item/gem.png'),
        'neo/src/generated/resources/data/b/tags/item/hit.json': ('export', 'data', 'b:tags/item/hit.json'),
        'src/main/generated/assets/c/shaders/program/alt.fsh': ('export', 'shader', 'c:shaders/program/alt.fsh'),
        'src/main/resources/assets/d/geckolib/animations/leg.custom': ('export', 'animation', 'd:geckolib/animations/leg.custom'),
        'src/main/resources/assets/e/textures/gui/menu.png': ('export', 'gui', 'e:textures/gui/menu.png'),
    }
    # 托管目录只测文件名，留空占位；无模型数据、画稿或游戏工程。
    for path in items:
        put(root, path, b'')
    for path in ('mod-assets/Temp/draft.png', 'mod-assets/.guide/index.json', 'build/resources/assets/f/x.json',
                 'run/resources/data/play/note.json', 'tmp/work.png', '.pixel-bench/mock', 'mod-assets/.pixel-bench/mock'):
        put(root, path)
    scan = native.os.scandir

    def guard(folder):
        assert not {'.guide', 'Temp', '.pixel-bench'}.intersection(Path(folder).relative_to(root).parts)
        return scan(folder)

    with monkeypatch.context() as isolated:
        isolated.setattr(native.os, 'scandir', guard)
        rows = list(native.discover(root, lib))
    assert len(rows) == len(items)
    assert {Path(x['path']).relative_to(root).as_posix(): (x['role'], x['type'], x['resourceId']) for x in rows} == items
    assert all((root / k).stat().st_size == 0 for k in items)


def test_managed_root_can_be_the_same_as_library_without_claiming_previews_or_icons(tmp_path):
    lib = tmp_path / 'mod-assets'
    put(tmp_path, 'blockbench.config.json', {'assetRoot': 'mod-assets'})
    for key in ('rig/textures/active.png', 'rig/rig.animation.json', 'rig/rig.preview.png', 'icons/spare.png'):
        put(lib, key, b'')
    assert {Path(r['path']).name: r['role'] for r in native.discover(tmp_path, lib)} == {
        'active.png': 'native', 'rig.animation.json': 'native', 'rig.preview.png': 'preview', 'spare.png': 'source'}


def test_discovery_only_accepts_explicit_external_library_not_config_escape(tmp_path):
    root, lib = tmp_path / 'project', tmp_path / 'shared'
    put(root, 'blockbench.config.json', dict(assetRoot='../outside'))
    put(tmp_path, 'outside/cog/cog.animation.json', b'')
    known = put(lib, 'sounds/tone.flac')
    original = put(tmp_path, 'outside/sample.ogg')
    (lib / 'alias.ogg').hardlink_to(original)
    assert list(native.discover(root, lib)) == [dict(path=str(known), type='sound', role='source', resourceId='')]
    assert not list(native.discover(root, root / 'mod-assets'))
    assert not (root / 'mod-assets').exists()
    assert not list(native.discover(root, root / 'placeholder' / '..' / '..' / 'outside'))


def test_discovery_rejects_linked_directories_and_files(tmp_path):
    lib = tmp_path / 'mod-assets'
    lib.mkdir()
    outside = put(tmp_path, 'outside/x.bin')
    try:
        (lib / 'shadow').symlink_to(outside.parent, target_is_directory=True)
        (lib / 'link').symlink_to(outside)
    except OSError as exc:
        pytest.skip(f'此文件系统未允许本次隔离测试创建链接：{exc}')
    assert not list(native.discover(tmp_path, lib))
    assert not list(native.discover(tmp_path, lib / 'shadow'))
    with pytest.raises(ValueError):
        native.validate_file(lib / 'shadow' / outside.name, 'x.bin', 'source')


def test_file_ids_and_references_follow_declared_resource_fields(tmp_path):
    def refs(name, obj):
        return native.references(put(tmp_path, 'staged', obj), 'common/src/main/resources/assets/ink/' + name)

    assert refs('models/item/pen.json', {'parent': 'item/generated', 'textures': {'color': 'ink:item/pen',
                'tip': '#color', 'model': 'ink:item/grip'}, 'overrides': [{'model': 'ink:item/empty'}],
                'credit': 'not_a:dependency'}) == ['ink:models/item/empty.json', 'ink:textures/item/grip.png',
                                                  'ink:textures/item/pen.png', 'minecraft:models/item/generated.json']
    assert refs('items/pen.json', {'model': {'type': 'minecraft:model', 'model': 'ink:item/pen'}}) == ['ink:models/item/pen.json']
    assert refs('blockstates/pen.json', {'variants': {'': {'model': 'ink:block/pen'}},
                 'multipart': [{'apply': [{'model': 'ink:block/top'}]}], 'notes': {'model': 'ink:not_a_model'}}) == [
                     'ink:models/block/pen.json', 'ink:models/block/top.json']
    assert refs('sounds.json', {'splash': {'sounds': ['ink:splash', {'name': 'other:drip'},
                     {'name': 'ink:silent', 'type': 'event'}, 'ink:../fake', 'ink:splash']}}) == [
                         'ink:sounds/splash.ogg', 'other:sounds/drip.ogg']
    assert refs('particles/drop.json', {'textures': ['ink:drop1']}) == ['ink:textures/particle/drop1.png']
    assert refs('font/paper.json', {'providers': [{'type': 'bitmap', 'file': 'ink:font/lace.png'}]}) == ['ink:textures/font/lace.png']
    assert refs('textures/drop.png.mcmeta', {'animation': {}}) == ['ink:textures/drop.png']
    assert refs('lang/zh_cn.json', {'screen.alt': 'ink:other'}) == []
    assert native.resource_id('@library/other/resources/assets/ink/test') == ''
    assert native.resource_id('assets/ink/textures/item/wand.png.mcmeta') == 'ink:textures/item/wand.png.mcmeta'
    assert native.resource_id('data/ink/recipe/other.json') == 'ink:recipe/other.json'


def png(payload=b'\0\0\xee\0\xff', *, interlace=0, width=1):
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data))

    header = struct.pack('>IIBBBBB', width, 1, 8, 6, 0, 0, interlace)
    packed = zlib.compress(payload)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', header) + chunk(b'IDAT', packed[:5]) +
            chunk(b'IDAT', packed[5:]) + chunk(b'IEND', b''))


def test_image_integrity_and_logical_target(tmp_path):
    path = 'fabric/src/client/resources/assets/ink/textures/item/pen.png'
    for data in (png(), png(interlace=1), png(b'\0' * 80001, width=20000)):
        native.validate_file(put(tmp_path, 'copy', data), path, 'export')
    for data in (b'', b'no', png()[:30], png()[:-1], png() + b'junk', png(b'\0'), png(b'\5xxxx'),
                 png(b'\0xxxxY'), png()[:-1] + b'\0'):
        with pytest.raises(ValueError):
            native.validate_file(put(tmp_path, 'copy', data), path, 'export')


def test_gif_in_review_folder_retains_frames_and_must_terminate(tmp_path):
    head = b'GIF89a' + bytes.fromhex('01000100800000000000ffffff')
    frame = bytes.fromhex('2c0000000001000100000202440100')
    gif = head + 2 * frame + b';'
    native.validate_file(put(tmp_path, 'copy', gif), 'review/idle.gif', 'preview')
    for broken in (head, head + b';', gif[:-2], gif + b'junk'):
        with pytest.raises(ValueError):
            native.validate_file(put(tmp_path, 'copy', broken), 'review/idle.gif', 'preview')


def test_json_and_project_shapes_are_not_inferred_from_extension_only(tmp_path):
    board = {'type': 'ai-pixel-bench', 'version': 1, 'document': {'format': 1, 'width': 1, 'height': 1,
             'layers': [{}], 'frame': 'frame1', 'frames': [], 'frameOrder': ['frame1']}}
    native.validate_file(put(tmp_path, 'copy', board), 'source/paint.pixel.json', 'source')
    native.validate_file(put(tmp_path, 'copy', {'animation': {'frames': [0, {'index': 1, 'time': 2}]}}),
                         'assets/garden/textures/a.png.mcmeta', 'export')
    for name, value in [('file.json', b'{'), ('file.json', b'{"bad":NaN}'), ('x.bbmodel', {}), ('x.pixel.json', {}),
                        ('assets/d/a.json', board), ('assets/d/sounds.json', {'wrong': 'file.ogg'}),
                        ('tile.png.mcmeta', {'animation': {'frames': [False]}}), ('tile.png.mcmeta', {'animation': {'width': 0}})]:
        with pytest.raises(ValueError):
            native.validate_file(put(tmp_path, 'copy', value), name, 'export')


@pytest.mark.parametrize('logical', [
    'assets/Bad_ns/x.test', 'data/game/Bad.test', 'resources/assets/game', 'assets/game/../x.file',
    'assets/game/.cache/test.dat', 'assets/game/preview/img.bin.swp', 'assets/game/x.preview.bin.tmp',
    'client/src/main/resources/assets/game/x.bbmodel', 'assets/game/ink.pixel.json', 'assets/game/ink.psd',
    'data/game/model.tmp', 'resources/example.aseprite', 'assets/game/paint.png.bak', 'assets/game/Temp/file',
])
def test_runtime_rejects_unsafe_names_and_editor_debris(tmp_path, logical):
    with pytest.raises(ValueError):
        native.validate_file(put(tmp_path, 'copy'), logical, 'export')


def test_allow_custom_layout_and_source_type_but_not_non_export_runtime_roles(tmp_path):
    copy = put(tmp_path, 'copy')
    for path in ('loader/src/main/resources/assets/fern.v2/root-packs/hi_0.alt', 'resources/META-INF/app.cfg',
                 'assets/game/cache/test.dat', 'assets/game/preview/img.bin', 'assets/game/x.preview.bin',
                 'assets/custom/models/previewed/mesh.xbin', 'assets/cache/models/ui.mesh', 'deliveries/交付件.bin'):
        native.validate_file(copy, path, 'export')
    native.validate_file(copy, '@library/源图/模型.psd', 'source')
    for role in ('preview', 'native', 'source', 'evidence'):
        with pytest.raises(ValueError):
            native.validate_file(copy, 'assets/mod/item.xbin', role)


def ogg_page(flags=6):
    # 仅作页表、包类别和 CRC 夹具。无可播放样本；独立逐位校验，不调用实现的 CRC 助手。
    packets = [b'\1vorbis' + bytes(4) + b'\1' + struct.pack('<I', 48000) + bytes(12) + b'\x88\1',
               b'\3vorbis', b'\5vorbis', b'\0']
    page = b'OggS\0' + bytes([flags]) + bytes(20) + bytes([len(packets), *map(len, packets)]) + b''.join(packets)
    crc = 0
    for byte in page:
        crc ^= byte << 24
        for _ in range(8):
            crc = ((crc << 1) ^ (0x04C11DB7 if crc & (1 << 31) else 0)) & 0xffffffff
    return page[:22] + struct.pack('<I', crc) + page[26:]


def test_audio_structure(tmp_path):
    wave = b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 1, 1, 8000, 16000, 2, 16) + b'data\2\0\0\0\0\0'
    wav = b'RIFF' + struct.pack('<I', len(wave)) + wave
    for logical, good, bad in [('assets/g/sounds/pop.ogg', ogg_page(), ogg_page(2)), ('source/audio.wav', wav, b'RIFFxxxxWAVE')]:
        native.validate_file(put(tmp_path, 'copy', good), logical, 'export')
        for data in (bad, good[:-1], good[:16], good + b'x'):
            with pytest.raises(ValueError):
                native.validate_file(put(tmp_path, 'copy', data), logical, 'export')


BOARD = dict(tool='pixel_bench', project='gem-1', revision=0)
BB = dict(tool='blockbench', project='b83a4aaa-0fff-0329-8877-ffabcdebedfe', revision='17')
FILE = dict(path='mod-assets/Temp/checkout/foo.png', bytes=25, sha256='d' * 64)


def test_receipts_keep_only_published_fields():
    pixel = dict(BOARD, receipt=dict(ok=True, project='gem-1', revision=0, files=[FILE], plan=False,
                                    snapshot={'layers': ['paint']}, seq=10))
    clean = native.normalize_native(pixel)
    assert clean['revision'] == 0 and clean['receipt']['files'] == [FILE]
    assert 'snapshot' not in clean['receipt'] and 'seq' not in clean['receipt']
    assert native.normalize_native(dict(BOARD, ok=True, files=[])) == BOARD
    saved = dict(FILE, codec='texture')
    bb = dict(BB, receipt={'structuredContent': dict(BB, data={'saved': [saved]})})
    assert native.normalize_native(bb)['receipt']['files'] == [saved]
    assert native.normalize_native(dict(BB, files=[saved]))['files'] == [saved]
    summary = dict(BB, receipt=dict(BB, assets=['rig/rig.bbmodel'], data={'savePath': 'rig/rig.bbmodel', 'saved': True}))
    clean = native.normalize_native(summary)
    assert clean['receipt']['savePath'] == 'rig/rig.bbmodel'
    assert native.normalize_native(clean) == clean
    assert native.normalize_native(dict(tool='daw', project='合成器', revision='v2.1', raw=object())) == dict(
        tool='daw', project='合成器', revision='v2.1')


def test_media_accepts_original_aliases_without_erasing_a_coverage_gap():
    handle = dict(tool='minecraft_mcp', project='clip-1', revision='record-2')
    result = native.normalize_native(dict(handle, receipt={'outcome': 'CONFIRMED', 'state_after': {
        'media_id': 'clip-1', 'timeline': {'record_id': 'record-2', 'coverage': {'status': 'incomplete'}, 'frames': 2}}}))
    assert result['receipt'] == dict(mediaId='clip-1', recordId='record-2', coverage='incomplete', frames=2)
    assert native.normalize_native(result) == result
    with pytest.raises(ValueError):
        native.normalize_native(dict(handle, receipt=dict(mediaId='clip-10', recordId='record-2')))


@pytest.mark.parametrize('data', [
    dict(BOARD, revision=True), dict(BOARD, revision='0'), dict(BOARD, revision=-1), dict(BOARD, project='../unsafe'),
    dict(BOARD, project='con'), dict(BB, project='drawer'), dict(BB, revision=1), dict(BB, revision=''),
    dict(BOARD, receipt=dict(BOARD, revision=3)), dict(BOARD, receipt=dict(BOARD, ok=False)),
    dict(BOARD, receipt=dict(BOARD, files=[FILE], plan=True)), dict(BOARD, receipt=dict(BOARD, candidateId='pending')),
    dict(BOARD, receipt=dict(BOARD, files=[dict(FILE, sha256='bad')], plan=False)),
    dict(BB, receipt=dict(BB, partial=True)), dict(BB, receipt={'id': 'queue'}),
    dict(BB, receipt=dict(BB, data={'apiKey': 'redacted'})), dict(BOARD, token='redacted'),
    dict(BB, resumeKey='redacted'), dict(BB, metadata=[{'private_key': 'redacted'}]),
    dict(BOARD, outputs=['../outside']), dict(BOARD, source='.pixel-bench/fake'),
    dict(tool='custom', project='key', revision=float('nan')),
])
def test_invalid_receipts(data):
    with pytest.raises(ValueError):
        native.normalize_native(data)


def test_native_action_uses_the_real_work_order_and_does_not_create_art(tmp_path):
    from scripts.asset_manager import execute

    out = 'src/client/resources/assets/ink/textures/item/gem.png'
    a = execute(tmp_path, 'create', dict(type='icon', name='墨晶', filename='gem.pixel.json', exports=[out]))
    group = execute(tmp_path, 'checkout', dict(asset=a['id']))
    key = dict(work=group['work'], token=group['token'], asset=a['id'])
    execute(tmp_path, 'native', dict(key, native=BOARD))
    updated = dict(BOARD, revision=4)
    execute(tmp_path, 'native', dict(key, native=updated))
    with pytest.raises(ValueError):
        execute(tmp_path, 'native', dict(key, native=dict(BOARD, project='different')))
    state = execute(tmp_path, 'status', dict(work=group['work']))
    assert state['items'][0]['groups'][0]['native'][a['id']] == updated
    assert not (tmp_path / '.pixel-bench').exists() and not (tmp_path / out).exists()
    assert all(not Path(f['copy']).exists() for f in group['files'])
