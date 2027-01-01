from pathlib import Path

from scripts.mc_review_detect import detect, impacts, source_index


def test_excluded_assets_do_not_expand_a_text_edit():
    for scope in ('不调整动画和音效', '音效、动画都不调整', '不调整动作和音效'):
        assert set(detect('只改物品显示名，' + scope, [])) == {'core'}
        assert set(detect('Minecraft ' + scope + '，只改物品显示名', [])) == {'core'}
    for condition in ('不调整动画就会跳帧', '不调整动画，就会跳帧'):
        assert 'animation' in detect(condition + '，请排查', [])
    assert 'sound' in detect('不调整动画，另验收音效', [])


def test_candidates_are_not_client_requirements(tmp_path):
    files = {'buildSrc/src/main/Build.java', 'src/test/Foo.kt', 'scripts/mock.json',
             'src/main/resources/assets/example/lang/en_us.json', 'src/client/Screen.kt',
             'src/main/resources/assets/example/shaders/menu.fsh',
             'src/main/resources/data/example/recipe/soup.json', 'kubejs/server_scripts/container.js'}
    candidates, risks = impacts(tmp_path, files, {}, [])
    assert 'ingame' not in candidates and 'risk.client' not in risks
    assert risks['risk.visual'] == ['src/main/resources/assets/example/shaders/menu.fsh']


def test_changed_statements_include_removal_not_neighbours(tmp_path):
    f = tmp_path / 'Mixed.java'
    code = 'class Tool extends Item { void fx(){addParticle();playSound();} int damage(){return 4;} }'
    f.write_text(code)
    baseline = {f.name: source_index(f)}
    f.write_text(code.replace('4','5'))
    candidates, risks = impacts(tmp_path, [f.name], baseline, [])
    assert set(candidates) == {'build'} and set(risks) == {'risk.result'}
    f.write_text(code.replace('addParticle();',''))
    candidates, risks = impacts(tmp_path, [f.name], baseline, [])
    assert 'vfx' in candidates and 'sound' not in candidates and 'risk.visual' in risks
    f.write_text('/* keyPressed() */\n' + code + '// render()')
    assert impacts(tmp_path, [f.name], baseline, []) == ({}, {})


def test_namespace_and_multiline_consumers(tmp_path):
    names = ['src/main/resources/assets/test/sounds/hit.ogg', 'src/main/resources/assets/test/textures/gui/map.png']
    f = tmp_path/'src/main/java/test/Keys.java'
    f.parent.mkdir(parents=True)
    key = f.relative_to(tmp_path).as_posix()
    code = 'void keyPressed(){sendToServer();}\nRegistry.register(\n  "old", value);'
    f.write_text(code)
    before = {key: source_index(f)}
    assert {'risk.audio','risk.visual','risk.client','risk.compat'} <= impacts(tmp_path,[*names,key],{},[])[1].keys()
    f.write_text(code.replace('old','new'))
    assert set(impacts(tmp_path,[key],before,[])[1]) == {'risk.compat','risk.result'}


def test_literal_delta_vs_layout_delta(tmp_path):
    f = tmp_path/'Title.java'
    code = 'void render(){drawText(Component.literal("old"), 15, 20);}'
    f.write_text(code)
    before = {f.name: source_index(f)}
    f.write_text(code.replace('old','new'))
    assert not impacts(tmp_path,[f.name],before,[])[1]
    f.write_text(code.replace('old','new').replace('15','25'))
    assert 'risk.visual' in impacts(tmp_path,[f.name],before,[])[1]


def test_nested_operands_retain_only_the_enclosing_risk(tmp_path):
    calls = {'ResourceLocation.fromNamespaceAndPath': 'risk.compat', 'level.playSound': 'risk.audio',
             'graphics.blit': 'risk.visual', 'client.sendToServer': 'risk.client',
             'new ShaderProgram': 'risk.visual', 'SAVE_KEY = compose': 'risk.compat'}
    for suffix in ('java', 'kt'):
        f = tmp_path / f'Example.{suffix}'
        for call, risk in calls.items():
            code = (f'{call}(\n  owner.id(next(\n   ")")), /* ) */\n  "old");\n'
                    'unrelated(\n  helper(),\n  "other");')
            f.write_text(code, encoding='utf8')
            before = {f.name: source_index(f)}
            f.write_text(code.replace('old', 'new'), encoding='utf8')
            assert impacts(tmp_path, [f.name], before, [])[1][risk] == [f.name]
            f.write_text(code.replace('other', 'new'), encoding='utf8')
            assert set(impacts(tmp_path, [f.name], before, [])[1]) == {'risk.result'}
        nested = 'consume(\n  level.playSound(\n    event()),\n  "unchanged");'
        f.write_text(nested, encoding='utf8')
        before = {f.name: source_index(f)}
        f.write_text(nested.replace('unchanged', 'new'), encoding='utf8')
        assert 'risk.audio' not in impacts(tmp_path, [f.name], before, [])[1]


def test_natural_scopes():
    for prompt, want in [
        ('做一把蓄力后砸地的战锤', {'item', 'gameplay', 'held_animation', 'animation'}),
        ('做一条能抽打敌人的鞭子', {'item', 'held_animation', 'animation'}),
        ('给鞭子做抽打动画', {'held_animation', 'animation'}),
        ('做一个投掷动作', {'held_animation', 'animation'}),
        ('做个能量球', {'vfx'}), ('做个法阵', {'vfx'}),
        ('制作着色器动画', {'shader', 'animation'}), ('制作特效动画', {'vfx', 'animation'}),
        ('做个魔法阵着色器', {'shader', 'vfx'}),
        ('做一把能持续放冰束的法杖，联机同步，加音效', {'item', 'held_animation', 'animation', 'vfx', 'network', 'sound'}),
        ('做个生物群系，新增矿石和战利品表', {'worldgen', 'block', 'data'}),
        ('攻击怪物伤害不同步', {'entity', 'combat', 'gameplay', 'network'}),
        ('兼容别的模组机器，优化客户端界面卡顿', {'compat', 'build', 'machine', 'performance', 'client', 'ui'}),
        ('教程书配色与排版', {'ui'}), ('做一个旅行日志的详情页', {'ui'}),
        ('调整任务面板布局', {'ui'}),
        ('改造玩家物品栏', {'ui'}), ('更换快捷栏底板', {'ui'}),
        ('在游戏内建造一座塔', {'construction', 'client'}),
    ]:
        result = detect(prompt, [])
        assert want | {'core'} <= result.keys(), (prompt, result)
        assert all(result.values())


def test_narrow_edits_do_not_expand_subject():
    for prompt, avoid in [
        ('只改教程书的物品图标', {'ui'}), ('修改服务端配置项', {'ui'}),
        ('设计一个金属面板方块的配色', {'ui'}), ('修复服务端玩家背包的容量', {'ui'}),
        ('只改法杖施法动画的贴图', {'item', 'held_animation', 'gameplay'}),
        ('只改火球伤害', {'vfx', 'shader'}), ('做魔法阵图标', {'vfx', 'shader'}),
        ('只做法杖施法时的粒子', {'item', 'held_animation', 'gameplay'}),
        ('只做步枪的枪机动画', {'held_animation'}), ('只做飞行中的回旋镖投掷动画', {'held_animation'}),
        ('只改激光枪的音效', {'vfx', 'item'}), ('做一把剑，不要动画和音效', {'animation', 'sound'}),
        ('做生物群系', {'entity'}), ('射线检测', {'vfx'}),
    ]:
        assert not avoid & detect(prompt, []).keys(), prompt


def test_embedded_and_independent_artifacts(tmp_path):
    source = tmp_path / 'Program.kt'
    source.write_text('val src = """#version 330 core\nvoid main(){gl_Position=vec4(1);}"""\nplaySound(); addParticle();', encoding='utf8')
    result = detect('仅改界面，不要特效', [source])
    assert {'core', 'build', 'shader', 'sound', 'vfx', 'ui'} <= result.keys()
    assert source.name in result['shader'][0] and str(tmp_path) not in result['shader'][0]
    assert detect('', [source, source]) == detect('', [source])


def test_arm_markers_and_actor_boundary(tmp_path, monkeypatch):
    model = tmp_path / 'tool.bbmodel'
    monkeypatch.setattr(Path, 'is_file', lambda p: True)
    monkeypatch.setattr(Path, 'read_text', lambda p, **kw: '{"animations":[{"name":"animation.aim.tp"}],"textures":[{}]}')
    assert {'model', 'animation', 'held_animation', 'texture'} <= detect('', [model]).keys()
    monkeypatch.setattr(Path, 'read_text', lambda p, **kw: '{"animations":[],"name":"right_arm"}')
    assert detect('', [model]).keys() == {'core', 'model'}


def test_embedded_texture_delta_ignores_motion_only(tmp_path, monkeypatch):
    model = tmp_path / 'case.bbmodel'
    monkeypatch.setattr(Path, 'is_file', lambda p: True)
    monkeypatch.setattr(Path, 'read_bytes', lambda p: b'{"textures":[{"source":"a"}]}')
    before = {model.name: source_index(model)}
    monkeypatch.setattr(Path, 'read_bytes', lambda p: b'{"textures":[{"source":"a"}],"animations":[{}]}')
    assert 'risk.texture' not in impacts(tmp_path,[model.name],before,[])[1]
    monkeypatch.setattr(Path, 'read_bytes', lambda p: b'{"textures":[{"source":"b"}],"animations":[{}]}')
    assert impacts(tmp_path,[model.name],before,[])[1]['risk.texture'] == [model.name]


def test_deleted_files_path_only(tmp_path, monkeypatch):
    files = [tmp_path / p for p in ['assets/example/shaders/passes/fx.json', 'assets/example/textures/gui/frame.png', 'assets/example/particles/a.json', 'assets/example/sounds/a.ogg', 'data/example/worldgen/biome/forest.json', 'tool.animation.json', 'foo.geo.json', 'build.gradle.kts', 'a.schem']]
    def fail(*args, **kwargs):
        raise AssertionError('deleted files must not be read')
    monkeypatch.setattr(Path, 'read_text', fail)
    assert {'core', 'shader', 'ui', 'texture', 'vfx', 'sound', 'worldgen', 'data', 'animation', 'model', 'build', 'construction'} <= detect('', files).keys()
