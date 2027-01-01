from concurrent.futures import ThreadPoolExecutor
from itertools import permutations
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import mc_environment as env


class EnvironmentTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        (self.root / '.git').mkdir()
        self.cache = self.root / 'cache'
        setting = patch.dict(os.environ, MC_HOOK_CACHE=str(self.cache))
        setting.start()
        self.addCleanup(setting.stop)
        self.request = dict(host='test', session_id='one', cwd=str(self.root))
        self.entries = [('a', 'abc'), ('b', '中文'), ('a', 'abc')]

    def put(self, name, content=''):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf8', newline='\n')
        return path

    def compare(self, expected):
        # 同一批真实路径分别交给两个运行时，宿主无需启动 Python。
        rows = {}
        for name, (owner, minecraft, model) in expected.items():
            path = self.root / name
            path.mkdir(parents=True, exist_ok=True)
            found = env.detect(str(path))
            self.assertEqual(Path(found['root']), self.root / owner if owner else path, name)
            self.assertEqual(found['minecraft'], minecraft, name)
            self.assertEqual(env.model_workspace(path), model, name)
            rows[str(path)] = dict(candidate=owner is not None, minecraft=found['minecraft'], model=model)
        if not shutil.which('node'):
            self.skipTest('跨宿主对照需要 Node.js')
        url = (Path(env.__file__).resolve().parent / 'dsh/workspace.js').as_uri()
        script = f'''import {{workspace}} from {json.dumps(url)}
            import {{readFileSync}} from 'node:fs'
            const paths = JSON.parse(readFileSync(0, 'utf8'))
            console.log(JSON.stringify(paths.map(path => workspace(path))))'''
        result = subprocess.run(['node', '--input-type=module', '-e', script], cwd=self.root,
                                input=json.dumps(list(rows)), capture_output=True, check=True, encoding='utf8', timeout=15)
        self.assertEqual(dict(zip(rows, json.loads(result.stdout), strict=True)), rows)

    def test_real_build_evidence_matches_host(self):
        cases = [
            ('build.gradle', "plugins { id 'net.fabricmc.fabric-loom-remap' version '1.14' }", 'fabric'),
            ('build.gradle.kts', '\ufeffplugins { id("net.neoforged.gradle.userdev") }', 'neoforge'),
            ('build.gradle', "apply plugin: 'net.minecraftforge.gradle'", 'forge'),
            ('build.gradle', "dependencies { modImplementation 'org.quiltmc:quilt-loader:0.27' }", 'quilt'),
            ('build.gradle', "implementation group: 'net.neoforged', name: 'neoforge', version: '21.1.200'", 'neoforge'),
            ('gradle/libs.versions.toml', '[plugins]\nloom = { id = "fabric-loom", version.ref = "loom" }', 'fabric'),
            ('gradle/libs.versions.toml', '[libraries]\nloader = "net.fabricmc:fabric-loader:0.16.10"', 'fabric'),
            ('gradle/libs.versions.toml', '[libraries]\ngame = { module = "com.mojang:minecraft" }', True),
            ('gradle.properties', 'minecraft_version=26.4 # build', True),
            ('gradle.properties', 'yarn_mappings=1.21.1+build.3', True),
            ('build.gradle.kts', 'mappings("net.fabricmc:yarn:${project.yarn}:v2")', True),
            ('build.gradle.kts', 'mappings(loom.officialMojangMappings())', True),
            ('build.gradle', "modImplementation 'net.fabricmc.fabric-api:fabric-api:0.86.1'", True),
            ('src/main/templates/quilt.mod.json', '{"quilt_loader":{"depends":[{"id":"minecraft","versions":"1.21.1"}]}}', 'quilt'),
            ('src/main/resources/fabric.mod.json', '{}', 'fabric'),
            ('src/main/templates/META-INF/neoforge.mods.toml', '', 'neoforge'),
            ('src/main/resources/META-INF/mods.toml', 'modLoader="javafml"', 'forge'),
            ('pom.xml', '<project><properties><minecraft.version>1.21.1</minecraft.version></properties></project>', True),
            ('settings.gradle', "rootProject.name = 'minecraft'", False),
            ('gradle.properties', '# minecraft_version=1.21.1\nversion=1.21.1\nmod_name=Minecraft', False),
            ('gradle.properties', "description=For Minecraft, apply plugin: 'fabric-loom'", False),
            ('build.gradle', "plugins { id 'java' }\n// id 'fabric-loom'\n/* minecraft 'com.mojang:minecraft:1.21.1' */", False),
            ('build.gradle', "id = 'fabric-loom'\nmodule = 'net.fabricmc:fabric-loader:0.16.10'", False),
            ('build.gradle.kts', 'description = "fabric-loom"\nprintln("use id \'fabric-loom\'")', False),
            ('build.gradle', "plugins { id 'net.neoforged.moddev-example' }\nimplementation 'org.demo:forge:1.2'", False),
            ('build.gradle', "description = 'https://example.com/minecraft' // id 'net.minecraftforge.gradle'", False),
            ('build.gradle', '/* unfinished comment\nplugins { id("net.neoforged.moddev") }', False),
            ('pom.xml', '<project><groupId>example</groupId><artifactId>minecraft</artifactId><version>1.21.1</version></project>', False),
            ('pom.xml', "<project><description>apply plugin: 'fabric-loom'</description></project>", False),
            ('src/main/resources/assets/sample/lang/en_us.json', '{"description":"minecraft"}', False),
            ('src/main/templates/META-INF/readme.txt', 'fabric-loom', False),
        ]
        expected = {}
        for i, (name, text, evidence) in enumerate(cases):
            folder = f'构建 示例 {i}'
            self.put(f'{folder}/{name}', text)
            expected[folder + '/src/main'] = (folder, bool(evidence), False)
            if isinstance(evidence, str):
                self.assertEqual(env.detect(self.root / folder)['loaders'], [evidence], (name, text))
        self.compare(expected)

    def test_only_declarations_outside_literals_and_in_their_own_scope(self):
        catalog = 'gradle/libs.versions.toml'
        call = 'mappings(loom.officialMojangMappings())'
        cases = [
            ('build.gradle', f'description = "{call}"', False),
            ('build.gradle.kts', f'println("{call}") // {call}', False),
            ('settings.gradle', f"rootProject.name = '{call}'", False),
            ('build.gradle', f'println("read \\"{call}\\"")\n/* {call} */', False),
            ('build.gradle.kts', f'val help = """\n{call}\nid("fabric-loom")\n"""', False),
            ('build.gradle', f'description = "{call}"; dependencies {{ {call} }}', True),
            ('build.gradle.kts', 'dependencies { mappings(/* choice */ loom.officialMojangMappings( )) }', True),
            ('build.gradle', 'implementation group: "net.fabricmc", name: "other"; '
                             'implementation name: "fabric-loader", group: "example"', False),
            ('build.gradle.kts', 'val info = mapOf(group = "net.fabricmc", name = "fabric-loader")', False),
            (catalog, '[versions]\nid = "fabric-loom"\nother = "net.fabricmc:fabric-loader:0.16"', False),
            (catalog, '[libraries]\na={group="net.fabricmc", name="other"}\nb={name="fabric-loader", group="example"}', False),
            (catalog, '[libraries]\n# a={group="net.fabricmc", name="fabric-loader"}\nb={name="other", group="net.fabricmc"}', False),
            (catalog, '[libraries]\nloader={name="fabric-loader",version.ref="loader",group="net.fabricmc"}', True),
            (catalog, '[versions]\nloader="0.16.10"\n[libraries] # Java\n"my-loader" = { name = "fabric-loader", '
                      'version.ref = "loader", group = "net.fabricmc" } # enabled', True),
            (catalog, '[plugins]\nloom = { version.ref = "plugin", id = "fabric-loom" }', True),
            (catalog, '[versions]\nminecraft = "1.21.1"\n[plugins]\njava = {id="java", version="1"}', True),
        ]
        expected = {}
        for i, (name, text, minecraft) in enumerate(cases):
            folder = f'scope-{i}'
            self.put(f'{folder}/{name}', text)
            expected[folder] = (folder, minecraft, False)
            if call in text:
                self.assertEqual(env.detect(self.root / folder)['mappings'], ['mojmap'] if minecraft else [], text)
        self.compare(expected)

    def test_named_coordinates_are_order_independent(self):
        expected = {}
        fields = {'group': 'com.mojang', 'name': 'minecraft', 'version': '26.4'}
        for i, order in enumerate(permutations(fields)):
            for file, template, separator, joiner in [
                ('gradle/libs.versions.toml', '[libraries]\ngame = { %s }', '=', ', '),
                ('build.gradle', 'dependencies { minecraft %s }', ':', ', /* field */ '),
                ('build.gradle.kts', 'dependencies { minecraft(%s) }', '=', ', // field\n  '),
            ]:
                folder = f'order-{i}-{Path(file).name}'
                args = joiner.join(f'{key} {separator} "{fields[key]}"' for key in order)
                self.put(f'{folder}/{file}', template % args)
                expected[folder] = (folder, True, False)
                self.assertEqual(env.detect(self.root / folder)['versions'], ['26.4'], (file, args))
        self.compare(expected)

    def test_empty_project_skips_declaration_compilation(self):
        with patch.object(env, '_patterns', side_effect=AssertionError):
            self.assertFalse(env.detect(self.root)['minecraft'])

    def test_declared_modules_and_isolated_builds(self):
        self.put('outer/settings.gradle.kts', 'include(":api",\n ":parts:client", ":independent")')
        self.put('outer/api/build.gradle', "plugins { id 'java' }")
        self.put('outer/parts/client/build.gradle.kts', 'plugins { id("fabric-loom") }')
        self.put('outer/tools/build.gradle', "plugins { id 'java' }")
        self.put('outer/independent/settings.gradle', 'rootProject.name = "tools"')
        self.put('outer/boundary/.git', 'gitdir: ../outside')
        self.put('outer/repo/.git/HEAD')
        self.put('outer/repo/gradle.properties', 'org.gradle.parallel=true')
        self.put('isolated/settings.gradle', "include 'external', 'standalone', ':group:external'\n// include 'ignored'\nincludeBuild 'ignored'")
        self.put('isolated/external/.git', 'gitdir: elsewhere')
        self.put('isolated/standalone/settings.gradle')
        self.put('isolated/group/.git/HEAD')
        self.put('isolated/src/.git/HEAD')
        self.put('isolated/src/main/resources/quilt.mod.json', '{}')
        for module in ['external', 'standalone', 'group/external', 'ignored']:
            self.put(f'isolated/{module}/build.gradle', "plugins { id 'net.neoforged.moddev' }")
        self.put('maven/pom.xml', '<project><modules><module>kit/core</module><module>../outer</module></modules></project>')
        self.put('maven/kit/core/pom.xml', '<project><dependencies><dependency>\n<groupId>net.fabricmc</groupId>\n'
                 '<artifactId>fabric-loader</artifactId>\n<version>0.16</version></dependency></dependencies></project>')
        self.put('maven/unlisted/pom.xml', '<project/>')
        self.compare({
            'outer': ('outer', True, False), 'outer/parts/client/src/main/java': ('outer', True, False),
            'outer/api/src': ('outer', True, False), 'outer/tools/src': ('outer/tools', False, False),
            'outer/independent': ('outer/independent', False, False), 'outer/boundary/deep': (None, False, False),
            'outer/repo/src': ('outer/repo', False, False), 'isolated': ('isolated', False, False),
            'isolated/standalone': ('isolated/standalone', True, False), 'isolated/external': ('isolated/external', True, False),
            'maven': ('maven', True, False), 'maven/kit/core/src': ('maven', True, False),
            'maven/unlisted': ('maven/unlisted', False, False),
        })
        self.assertEqual(env.detect(self.root / 'maven')['modules'], ['kit/core'])

    def test_local_model_and_no_following_links(self):
        model = self.put('assets/飞鸟.BbMoDeL')
        self.put('unrelated/old.bbmodel.backup')
        (self.root / 'unrelated/folder.bbmodel').mkdir()
        self.compare({'assets': (None, False, True), 'assets/sub': (None, False, False), 'unrelated': (None, False, False)})
        build = self.put('foreign/build.gradle', "plugins { id 'fabric-loom' }")
        self.put('foreign/src/main/templates/fabric.mod.json', '{}')
        self.put('links/settings.gradle', "include 'jump', ':..:foreign', 'x/../../foreign', '.git', ':lib:..:foreign'")
        try:
            (self.root / 'links/alias.bbmodel').symlink_to(model)
            (self.root / 'links/build.gradle').symlink_to(build)
            (self.root / 'links/jump').symlink_to(build.parent, target_is_directory=True)
            (self.root / 'links/src').symlink_to(build.parent / 'src', target_is_directory=True)
        except OSError as error:
            self.skipTest(f'需要符号链接权限: {error}')
        self.compare({'links': ('links', False, False)})
        self.assertEqual(env.detect(self.root / 'links')['modules'], ['jump'])

    def test_limits_and_large_project_active_module(self):
        self.put('big/build.gradle', ' ' * env.LIMITS['bytes'] + "plugins { id 'fabric-loom' }")
        modules = [f'm{i:03d}' for i in range(env.LIMITS['modules'])] + ['z']
        self.put('many/settings.gradle', 'include ' + ', '.join(map(repr, modules)))
        self.put('many/z/build.gradle', "plugins { id 'fabric-loom' }")
        self.compare({'big': ('big', False, False), 'many': ('many', False, False), 'many/z/src': ('many', True, False)})

    def test_cache_and_ttl_across_processes(self):
        self.put('build.gradle', "plugins { id 'fabric-loom' }")
        found = env.detect(self.root)
        self.assertEqual(env.claim(self.request, found, self.entries, 20, 60), [0, 1])
        script = '''import json, sys
from scripts import mc_environment as env
from unittest.mock import patch
request, entries = json.load(sys.stdin)
with patch.object(env, '_parse', side_effect=AssertionError):
    result = env.detect(request['cwd'])
print(json.dumps([result, env.claim(request, result, entries, 20, 60), env.claim(request, result, entries, 20, 0)]))'''
        result = subprocess.run([sys.executable, '-B', '-X', 'utf8', '-c', script], cwd=Path(env.__file__).resolve().parents[1],
                                input=json.dumps([self.request, self.entries]), capture_output=True, check=True, encoding='utf8', timeout=15)
        self.assertEqual(json.loads(result.stdout), [found, [], [0, 1]])

    def test_relocated_rule_changes_invalidate_cached_detection(self):
        self.put('build.gradle', "plugins { id 'example-only-plugin' }")
        found = env.detect(self.root)
        self.assertFalse(found['minecraft'])
        rules = json.loads(json.dumps(env.RULES))
        rules['declarations']['plugin']['recognize']['minecraft'] = 'example-only-plugin'
        self.put('移植 脚本/dsh/project-markers.json', json.dumps(rules))
        scripts = self.root / '移植 脚本'
        shutil.copy2(env.__file__, scripts / 'mc_environment.py')
        result = subprocess.run([sys.executable, '-B', '-X', 'utf8', '-c',
                                 'import json, sys, mc_environment; print(json.dumps(mc_environment.detect(sys.argv[1])))',
                                 str(self.root)], cwd=scripts, capture_output=True, check=True, encoding='utf8', timeout=15)
        fresh = json.loads(result.stdout)
        self.assertTrue(fresh['minecraft'])
        self.assertNotEqual(fresh['fingerprint'], found['fingerprint'])
        self.assertEqual(env.detect(self.root), found)

    def test_loom_remap_before_metadata_exists(self):
        (self.root / 'build.gradle').write_text("plugins { id 'net.fabricmc.fabric-loom-remap' version '1.14' }", encoding='utf8')
        found = env.detect(str(self.root))
        self.assertTrue(found['minecraft'])
        self.assertEqual(found['loaders'], ['fabric'])

    def test_gradle_modules_and_content_invalidation(self):
        (self.root / 'settings.gradle.kts').write_text('include(":common", ":fabric")', encoding='utf8')
        module = self.root / 'fabric'
        module.mkdir()
        (module / 'build.gradle.kts').write_text('plugins { id("fabric-loom") }\njava.toolchain.languageVersion.set(JavaLanguageVersion.of(21))\nmappings("net.fabricmc:yarn:1.21.1+build.1")\nmodImplementation("software.bernie.geckolib:geckolib-fabric:4")', encoding='utf8')
        props = self.root / 'gradle.properties'
        props.write_text('minecraft_version=1.21.1', encoding='utf8')
        found = env.detect(str(module))
        self.assertTrue(found['minecraft'])
        self.assertEqual(found['root'], str(self.root))
        self.assertEqual(found['versions'], ['1.21.1'])
        self.assertEqual(found['loaders'], ['fabric'])
        self.assertEqual(found['java'], ['21'])
        self.assertEqual(found['modules'], ['common', 'fabric'])
        self.assertEqual(found['mappings'], ['yarn'])
        self.assertIn('geckolib', found['libraries'])
        with patch.object(env, '_parse', side_effect=AssertionError):
            self.assertEqual(env.detect(str(module)), found)
        stamp = props.stat().st_mtime_ns
        props.write_text('minecraft_version=1.21.2', encoding='utf8')
        os.utime(props, ns=(stamp, stamp))
        self.assertEqual(env.detect(str(module))['versions'], ['1.21.2'])

    def test_new_metadata_and_unrelated_build(self):
        (self.root / 'build.gradle').write_text('// net.minecraftforge:forge:1.20.1-47\nversion="1.21.1"', encoding='utf8')
        self.assertFalse(env.detect(str(self.root))['minecraft'])
        meta = self.root / 'src/main/templates/META-INF/neoforge.mods.toml'
        meta.parent.mkdir(parents=True)
        meta.write_text('modId="neoforge"\nversionRange="[21.1.200]"\n'
                        '[[dependencies.example]]\nmodId="minecraft"\ntype="required"\nversionRange="[1.21.1]"', encoding='utf8')
        found = env.detect(str(meta.parent))
        self.assertEqual(found['loaders'], ['neoforge'])
        self.assertEqual(found['versions'], ['1.21.1'])

    def test_forge_coordinate_and_new_calendar_version(self):
        build = self.root / 'build.gradle'
        build.write_text('minecraft "net.minecraftforge:forge:1.20.1-47.2.0"', encoding='utf8')
        found = env.detect(str(self.root))
        self.assertEqual(found['loaders'], ['forge'])
        self.assertEqual(found['versions'], ['1.20.1'])
        build.write_text('minecraft("com.mojang:minecraft:26.4")', encoding='utf8')
        self.assertEqual(env.detect(str(self.root))['versions'], ['26.4'])

    def test_compatibility_dependency_does_not_enroll_another_loader(self):
        build = self.root / 'build.gradle'
        build.write_text('plugins { id "net.neoforged.moddev" }\n'
                         'dependencies { implementation "net.fabricmc.fabric-api:fabric-api-base:1" }', encoding='utf8')
        self.assertEqual(env.detect(str(self.root))['loaders'], ['neoforge'])
        (self.root / 'settings.gradle').write_text('include(":fabric")', encoding='utf8')
        module = self.root / 'fabric'
        module.mkdir()
        (module / 'build.gradle').write_text('plugins { id "fabric-loom" }', encoding='utf8')
        self.assertEqual(env.detect(str(self.root))['loaders'], ['fabric', 'neoforge'])

    def test_metadata_ranges_are_not_exact_build_versions(self):
        meta = self.root / 'src/main/resources/fabric.mod.json'
        meta.parent.mkdir(parents=True)
        props = self.root / 'gradle.properties'
        props.write_text('minecraft_version_range=[1.21,1.22)', encoding='utf8')
        for predicate in ('>=1.21 <1.22', '~1.21', '1.21.x'):
            with self.subTest(predicate=predicate):
                meta.write_text('{"depends":{"minecraft":"' + predicate + '"}}', encoding='utf8')
                found = env.detect(str(self.root))
                self.assertEqual(found['versions'], [])
                self.assertEqual(found['loaders'], ['fabric'])
        meta.write_text('{"depends":{"minecraft":"1.21.1"}}', encoding='utf8')
        self.assertEqual(env.detect(str(self.root))['versions'], ['1.21.1'])
        props.write_text('minecraft_version=1.21.2', encoding='utf8')
        self.assertEqual(env.detect(str(self.root))['versions'], ['1.21.2'])

    def test_budget_only_claims_delivered_entries(self):
        self.assertEqual(env.claim(self.request, {}, self.entries, env.cost('abc'), 60), [0])
        self.assertEqual(env.claim(self.request, {}, self.entries, 20, 60), [1])
        self.assertEqual(env.claim(self.request, {}, self.entries, 20, 60), [])
        self.assertEqual(env.claim(self.request, {}, [('a2', 'abc')], 20, 60), [0])

    def test_scope_reset_expiry_and_clear(self):
        def take(environment=None, **kwargs):
            return env.claim(dict(self.request, **kwargs), environment or {}, self.entries, 20, 60)
        with patch.object(env.time, 'time', return_value=100):
            self.assertEqual(take(), [0, 1])
            self.assertEqual(take(), [])
            self.assertEqual(take(host='other'), [0, 1])
            self.assertEqual(take(session_id='two'), [0, 1])
            self.assertEqual(take({'targets': ['forge']}), [0, 1])
            self.assertEqual(take(reset=True), [0, 1])
            self.assertEqual(take(session_id='two'), [])
        with patch.object(env.time, 'time', return_value=160):
            self.assertEqual(take(), [0, 1])
            env.clear_cache()
            self.assertEqual(take(), [0, 1])

    def test_disabled_and_missing_session_do_not_persist(self):
        for _ in range(2):
            self.assertEqual(env.claim({}, {}, self.entries, 20, 60), [0, 1])
            self.assertEqual(env.claim(self.request, {}, self.entries, 20, 0), [0, 1])
            with patch.dict(os.environ, MC_HOOK_CACHE='off'):
                self.assertEqual(env.claim(self.request, {}, self.entries, 20, 60), [0, 1])
                env.detect(str(self.root))
        self.assertFalse(self.cache.exists())

    def test_concurrent_connections_claim_once(self):
        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(lambda _: env.claim(self.request, {}, self.entries, 20, 60), range(16)))
        self.assertEqual([result for result in results if result], [[0, 1]])
