from contextlib import closing, redirect_stdout
from io import StringIO
import json
import unittest

from scripts import mc_framework as kb, yarn_docs


class FrameworkTests(unittest.TestCase):
    def setUp(self):
        self.db = kb.connect()
        self.addCleanup(self.db.close)

    def test_integrity(self):
        self.assertEqual(self.db.execute('PRAGMA integrity_check').fetchone()[0], 'ok')
        self.assertFalse(self.db.execute('PRAGMA foreign_key_check').fetchall())
        manifest = json.loads((kb.ROOT / 'artifacts.json').read_text(encoding='utf8'))
        self.assertEqual(manifest, {name: dict(sha256=digest, url=url) for name, digest, url
                                    in self.db.execute('SELECT * FROM origins')})
        counts = self.db.execute('SELECT game,loader,count(DISTINCT id),count(name) FROM classes '
                                 'LEFT JOIN members ON id=owner_id GROUP BY game,loader')
        self.assertEqual([tuple(r) for r in counts], [('1.21.1', 'fabric', 2225, 16356),
                         ('1.21.1', 'neoforge', 1757, 16233), ('26.4', 'fabric', 2868, 19242),
                         ('26.4', 'neoforge', 2112, 18380)])

    def test_every_route_resolves(self):
        for version in ('1.21.1', '26.4'):
            for loader in ('fabric', 'neoforge'):
                topics = kb.routes(version, loader)
                self.assertGreaterEqual(len(topics), 27)
                for route in topics:
                    for symbol in route['targets']:
                        with self.subTest(version=version, loader=loader, symbol=symbol):
                            owners = {r['owner'] for r in kb.lookup(self.db, version, loader, symbol)
                                      if not r['deprecated'] and not r.get('obsolete')}
                            self.assertEqual(len(owners), 1, owners)

    def test_isolation(self):
        for game, loader in [('1.21.1', 'neoforge'), ('26.4', 'fabric')]:
            self.assertFalse(list(kb.lookup(self.db, game, loader, 'GatherDataEvent$Server')))
        self.assertTrue(list(kb.lookup(self.db, '26.4', 'neoforge', 'GatherDataEvent$Server')))
        self.assertEqual(kb.routes('26.4', 'fabric', '生成配方')[0]['topic'], 'recipes')

    def test_overloads(self):
        target = ('1.21.1', 'fabric', 'FabricDataGenerator$Pack#addProvider')
        rows = list(kb.lookup(self.db, *target))
        self.assertEqual(len(rows), 2)
        self.assertEqual(list(kb.lookup(self.db, *target, descriptor=rows[1]['desc'])), rows[1:])
        self.assertIn('net/minecraft/data/', rows[0]['yarn_desc'])
        stream = StringIO()
        with redirect_stdout(stream):
            self.assertEqual(kb.main(['show', target[2], '-v', target[0], '-l', target[1],
                                      '--limit', '1', '--json']), 0)
        self.assertTrue(json.loads(stream.getvalue())['truncated'])

    def test_yarn(self):
        with closing(yarn_docs.connect(yarn_docs.DATABASE)) as db:
            self.assertFalse(db.execute('PRAGMA foreign_key_check').fetchall())
            self.assertEqual(yarn_docs.stats(db)['parameter']['total'], 57821)
            row, = yarn_docs.query(db, 'ItemStack#split', '(I)Lnet/minecraft/item/ItemStack;')
            self.assertEqual(row['parameters'][0]['slot'], 1)
            self.assertEqual(row['parameters'][0]['name'], 'amount')
            self.assertEqual(list(yarn_docs.query(db, row['owner_i'] + '#' + row['intermediary'], row['desc_i'])), [row])
