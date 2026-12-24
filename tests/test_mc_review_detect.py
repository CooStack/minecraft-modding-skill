from pathlib import Path

from scripts.mc_review_detect import detect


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
        ('在游戏内建造一座塔', {'construction', 'client'}),
    ]:
        result = detect(prompt, [])
        assert want | {'core'} <= result.keys(), (prompt, result)
        assert all(result.values())


def test_narrow_edits_do_not_expand_subject():
    for prompt, avoid in [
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


def test_deleted_files_path_only(tmp_path, monkeypatch):
    files = [tmp_path / p for p in ['assets/example/shaders/passes/fx.json', 'assets/example/textures/gui/frame.png', 'assets/example/particles/a.json', 'assets/example/sounds/a.ogg', 'data/example/worldgen/biome/forest.json', 'tool.animation.json', 'foo.geo.json', 'build.gradle.kts', 'a.schem']]
    def fail(*args, **kwargs):
        raise AssertionError('deleted files must not be read')
    monkeypatch.setattr(Path, 'read_text', fail)
    assert {'core', 'shader', 'ui', 'texture', 'vfx', 'sound', 'worldgen', 'data', 'animation', 'model', 'build', 'construction'} <= detect('', files).keys()
