import json
import subprocess
import sys
import unittest

from scripts import mc_migrate as migrate


class MigrationTests(unittest.TestCase):
    def test_offline_call(self):
        result = subprocess.check_output([sys.executable, '-B', '-S', '-X', 'utf8', migrate.__file__,
                                          'ResourceLocation.fromNamespaceAndPath(MOD_ID, path("a,b", n));',
                                          '--json'], encoding='utf-8')
        data = json.loads(result)
        self.assertEqual((data['source'], data['target']), ('1.21.1', '26.4'))
        row, = data['results']
        self.assertEqual(row['example'], 'Identifier.fromNamespaceAndPath(MOD_ID, path("a,b", n))')
        self.assertEqual(row['new'][0]['owner'], 'net.minecraft.resources.Identifier')
        self.assertEqual((row['old']['line'], row['new'][0]['line']), (51, 40))

    def test_moved_types_exist(self):
        for old, new in migrate.MOVES.items():
            with self.subTest(old=old):
                row, = migrate.query(old)['results']
                self.assertEqual(row['new'][0]['owner'], new)

    def test_call_and_return_contracts(self):
        for owner, call, example in [
            ('CompoundTag', 'tag.getInt("hp")', 'tag.getIntOr("hp", 0)'),
            ('CompoundTag', 'tag.getString(key)', 'tag.getStringOr(key, "")'),
            ('ResourceKey', 'key.location()', 'key.identifier()'),
            ('Level', 'world.isClientSide', 'world.isClientSide()'),
            ('Entity', 'mob.hurt(source, amount)', 'mob.hurtServer(serverLevel, source, amount)'),
            ('EntityType', 'type.create(world)', 'type.create(world, reason)'),
            ('ItemStack', 'stack.save(provider)', 'output.store(key, ItemStack.CODEC, stack)'),
            ('ItemStack', 'stack.split(n)', 'stack.split(n)'),
        ]:
            with self.subTest(call=call):
                row, = migrate.query(call, owner=owner)['results']
                self.assertEqual(row['example'], example)
        row, = migrate.query('Item#use')['results']
        self.assertEqual(row['status'], 'changed')
        self.assertIn('InteractionResultHolder', row['old']['signature'])
        self.assertIn('InteractionResult use', row['new'][0]['signature'])

    def test_overload_selection(self):
        data = migrate.query('Registry.get(id)', limit=1)
        self.assertTrue(data['truncated'] and data['ambiguous'])
        row, = migrate.query('Registry#get(ResourceLocation)')['results']
        self.assertEqual(row['new'][0]['name'], 'getValue')
        self.assertEqual(row['new'][0]['types'], ['Identifier'])
        self.assertEqual(migrate.query('Registry#get', offset=1)['results'], [row])
        row, = migrate.query('Registry#getHolder(ResourceKey<T>)')['results']
        self.assertEqual(row['new'][0]['owner'], 'net.minecraft.core.HolderGetter')
        self.assertTrue(migrate.query('Player')['ambiguous'])

    def test_unsafe_substitutions(self):
        for symbol, status in [('ItemStack#EMPTY', 'name_only'), ('ItemStack#ITEM_NON_AIR_CODEC', 'unresolved'),
                               ('com.mojang.blaze3d.platform.GlStateManager', 'possible_move'),
                               ('Level#getDayTime', 'candidates'), ('LivingEntityRenderer#render', 'split'),
                               ('CompoundTag#contains(String,int)', 'changed')]:
            with self.subTest(symbol=symbol):
                row, = migrate.query(symbol)['results']
                self.assertEqual(row['status'], status)
                self.assertNotIn('example', row)
        row, = migrate.query('Screen#render')['results']
        self.assertTrue(row['new'][0]['syntax_error'])
        self.assertNotIn('example', row)

    def test_class_review(self):
        rows = migrate.query('CompoundTag', changes=True, limit=200)['results']
        self.assertIn('getInt', [r['old']['name'] for r in rows])
        self.assertFalse(any(r['status'] in ('same', 'name_only') for r in rows))

    def test_bad_inputs(self):
        for target in ['ItemStack#unknownMethod', 'ItemStack.split(', 'ItemStack#split(String)', 'stack.split(1)']:
            with self.subTest(target=target), self.assertRaises(ValueError):
                migrate.query(target)
        with self.assertRaises(ValueError):
            migrate.query('Level', changes=True)


if __name__ == '__main__':
    unittest.main()
