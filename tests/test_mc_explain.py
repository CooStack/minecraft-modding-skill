import subprocess
import sys
import unittest
from unittest.mock import patch

from scripts import mc_explain as explain


class ExplainTests(unittest.TestCase):
    def test_offline(self):
        with patch.object(explain, 'ZipFile', side_effect=AssertionError):
            for version in ('1.21.1', '26.4'):
                card = explain.query(version, 'net.minecraft.world.item.ItemStack#split')
                for token in ('Math.min', 'copyWithCount', 'shrink', '返回', '潜在副作用'):
                    self.assertIn(token, card)
                self.assertGreater(explain.query(version, 'ItemStack#ItemStack').count('签名：'), 1)
                with self.assertRaises(ValueError):
                    explain.query(version, 'ItemStack#notDeclaredHere')

    def test_cli_without_site_packages(self):
        for target in ('ItemStack', 'ItemStack#split'):
            output = subprocess.check_output([sys.executable, '-B', '-S', explain.__file__, '--version', '26.4', target], encoding='utf-8')
            self.assertIn('split', output)
            self.assertIn('职责', output)

    def test_scope(self):
        from tree_sitter_language_pack import get_parser
        root = get_parser('java').parse(b'class A { int f(int i){Runnable r=()->{hidden();}; if(i<0) throw new Error(); this.x=i; return i;} }').root_node
        card = next(card for _, name, _, card in explain.cards(root, '测试') if name == 'f')
        for token in ('条件', '抛出', '写入', '返回', '回调'):
            self.assertIn(token, card)
        self.assertNotIn('调用：L1 hidden()', card)

    def test_database(self):
        for version in ('1.21.1', '26.4'):
            folder = explain.directory(version)
            self.assertLess((folder / 'behavior.sqlite').stat().st_size, 100_000_000)
            with explain.closing(explain.readonly(folder / 'behavior.sqlite')) as db, explain.closing(explain.readonly(folder / 'atlas.sqlite')) as atlas:
                self.assertEqual(db.execute('pragma integrity_check').fetchone(), ('ok',))
                self.assertEqual(db.execute('select version,digest from meta').fetchone(), atlas.execute('select version,digest from meta').fetchone())
                self.assertEqual(db.execute("select count(*) from cards where member!=''").fetchone(), atlas.execute("select count(*) from symbols where kind='method'").fetchone())


if __name__ == '__main__':
    unittest.main()
