"""验证语法索引与实际 1.21.1 产物。"""
import argparse
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import mc_atlas as atlas


class AtlasTests(unittest.TestCase):
    out = atlas.SKILL_DIR / 'references/minecraft-1.21.1/atlas'

    def test_limit_notice_keeps_json_lines_parseable(self):
        result = subprocess.run([sys.executable, '-B', '-X', 'utf8', atlas.__file__, 'query',
                                 '--version', '26.4', '--kind', 'method', 'tick', '--limit', '1', '--json'],
                                capture_output=True, encoding='utf8', check=True)
        self.assertTrue(json.loads(result.stdout)['path'])
        self.assertIn('--limit', result.stderr)

    def test_legacy_class_lookup_diagnostics(self):
        command = [sys.executable, '-B', '-X', 'utf8', str(atlas.SKILL_DIR / 'scripts/mc1211_query.py')]
        fqn = 'net.minecraft.world.item.ItemStack'
        for name in [fqn, 'ItemStack', 'net.minecraft.wrongpkg.ItemStack']:
            result = subprocess.run([*command, 'class', name], capture_output=True, encoding='utf8', check=True)
            self.assertEqual(json.loads(result.stdout)['fqn'], fqn)
            self.assertEqual('核对包名' in result.stderr, 'wrongpkg' in name)
        result = subprocess.run([*command,'search',fqn], capture_output=True, encoding='utf8')
        self.assertEqual(result.returncode, 1)
        self.assertIn('class ' + fqn, result.stderr)
        self.assertNotIn('Traceback', result.stderr)

    def test_java(self):
        from tree_sitter_language_pack import get_parser
        rows, refs, _, error = atlas.scan(get_parser('java'), b'''class A {
            record B(int value) {}
            int first, second;
            void test() { test(3); } // ignored
            void test(int x) { String y = "ignored"; }
        }''')
        self.assertFalse(error)
        self.assertEqual([('A.B','value'),('A','first'),('A','second')],
                         [(r[1],r[2]) for r in rows if r[0]=='field'])
        self.assertEqual(2, sum(r[0]=='method' for r in rows))
        self.assertNotIn('ignored',refs)
        self.assertEqual({4,5},refs['test'])

    def test_pages(self):
        index = (self.out/'index.md').read_text(encoding='utf-8')
        pages = re.findall(r'\]\(([^)]+\.md)\)',index)
        self.assertGreaterEqual(len(pages),35)
        for page in pages:
            text = (self.out/page).read_text(encoding='utf-8')
            self.assertTrue(text.startswith('# '))
            for marker in ('工作流','排错','--kind line','导入','包覆盖',' L'):
                self.assertIn(marker,text,page)
            for link in re.findall(r'\]\(([^)]+\.md)\)',text):
                self.assertTrue((self.out/link).is_file())

    def test_queries(self):
        def lookup(kind,term):
            args = argparse.Namespace(kind=kind,term=term,version='1.21.1',owner=None,
                                      topic=None,limit=1,source=None)
            return next(atlas.query(args,self.out))
        for kind, word in [('class','ItemStack'),('method','tick'),('field','AIR'),('ref','Registry')]:
            row = lookup(kind,word)
            self.assertEqual(word,row['name'])
            self.assertGreater(row['line'],0)
        with sqlite3.connect((self.out/'atlas.sqlite').as_uri()+'?mode=ro',uri=True) as db:
            source = db.execute('SELECT source FROM meta').fetchone()[0]
        db.close()
        self.assertEqual(source, Path(source).name)
        if atlas.source_path('1.21.1', source).is_file():
            self.assertIn('Registry',lookup('line',f"{row['path']}:{row['line']}")['text'])


if __name__ == '__main__':
    unittest.main()
