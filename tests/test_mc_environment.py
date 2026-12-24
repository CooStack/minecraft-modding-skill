from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import mc_environment as env


class EnvironmentTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.cache = self.root / 'cache'
        setting = patch.dict(os.environ, MC_HOOK_CACHE=str(self.cache))
        setting.start()
        self.addCleanup(setting.stop)
        self.request = dict(host='test', session_id='one', cwd=str(self.root))
        self.entries = [('a', 'abc'), ('b', '中文'), ('a', 'abc')]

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
