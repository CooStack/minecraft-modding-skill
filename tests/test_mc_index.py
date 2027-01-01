from contextlib import closing
from pathlib import Path
import sqlite3
import sys
import unittest
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import mc_index


class IndexTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.index = self.root/'assets/mc_hook.sqlite'
        paths = patch.multiple(mc_index, ROOT=self.root, INDEX=self.index)
        paths.start()
        self.addCleanup(paths.stop)
        self.tsv = self.root/'references/experience/systems/01.tsv'
        for name, text in {
            'scripts/mc_index.py': '', 'scripts/mc_recall/cards.py': '',
            'SKILL.md': '---\nname: hidden_metadata\n---\n# 规则\n先确认项目版本和加载器。\n先确认项目版本和加载器。',
            'references/community/handbook/example.md': '# 示例\n## 物品同步\n跟踪物品从发送到接收的全部过程。',
            'references/minecraft-1.21.1/atlas/item.md': '# NeoForge\n## ClientPacket\n检查包处理入口与执行线程。',
            'references/experience/systems/01.tsv': 'example\t2\t物品同步 背包 Sync_Item\t核对服务端更新。\t客户端只读。\t重连并确认数量。',
        }.items():
            path = self.root/name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding='utf8')
        mc_index.build()

    def test_lookup(self):
        self.assertEqual(mc_index.check(), 4)
        with closing(sqlite3.connect(self.index)) as db:
            self.assertEqual(db.execute('select versions,loaders from cards where title like "%ClientPacket%"').fetchone(),
                             ('1.21.1', 'neoforge'))
            self.assertEqual(db.execute('select line from cards where source="SKILL.md"').fetchall(), [(5,)])
            for term in ('物品', '品同步', '物品同步', 'sync_item'):
                row = db.execute('select source,summary,versions from terms join cards using(id) '
                                 'where term=? order by weight desc limit 1', (term,)).fetchone()
                self.assertEqual(row, (self.tsv.relative_to(self.root).as_posix(), '核对服务端更新。 边界：客户端只读。 验证：重连并确认数量。', ''))

    def test_source_order_is_case_sensitive_across_hosts(self):
        for name in ('atlas.md', 'INDEX.md'):
            (self.root/'references'/name).touch()
        (self.tsv.parent/'Alias.tsv').touch()
        (self.tsv.parent/'a.tsv').touch()
        files = [p.relative_to(self.root).as_posix() for p in mc_index.sources()]
        self.assertEqual(files, ['SKILL.md', *sorted(p for p in files if p.endswith('.md') and p!='SKILL.md'),
                                  *sorted(p for p in files if p.endswith('.tsv'))])

    def test_media_indexes_whole_cues_not_example_fragments(self):
        (self.tsv.parents[1]/'media.md').write_text(
            '# 动画\n## 节奏\n线索：打击感 动画平缓 挥击 hitstop\n判断：对比动作。\n依据：案例。\n边界：只看动作。\n验证：启动机器。', encoding='utf8')
        mc_index.build()
        with closing(sqlite3.connect(self.index)) as db:
            terms = {r[0] for r in db.execute("select term from terms join cards using(id) where source like '%/media.md'")}
        self.assertEqual(terms, {'打击感', '动画平缓', '挥击', 'hitstop'})

    def test_book_heading_is_not_a_cue_for_every_section(self):
        terms = mc_index.terms('机器人姿态 · 组件同步', '仅在状态变化后发送消息。', '', '')
        self.assertNotIn('机器', terms)
        self.assertIn('组件同步', terms)

    def test_stale_and_failed_rebuild(self):
        original = self.index.read_bytes()
        self.tsv.write_text('失效行', encoding='utf8')
        with self.assertRaisesRegex(ValueError, '过期'):
            mc_index.check()
        with self.assertRaisesRegex(ValueError, '经验字段错误'):
            mc_index.build()
        self.assertEqual(original, self.index.read_bytes())
        self.assertEqual(list(self.index.parent.iterdir()), [self.index])

    def test_repeated_rebuild_after_check(self):
        for n in range(3):
            self.assertEqual(mc_index.check(), 4)
            (self.root/'SKILL.md').write_text(f'# 规则\n第{n}次更新时先核对项目版本。', encoding='utf8')
            self.assertEqual(mc_index.build(), 4)
        self.assertEqual(mc_index.check(), 4)
        self.assertEqual(list(self.index.parent.iterdir()), [self.index])

    def test_content_change_preserves_structural_ids(self):
        def identities():
            with closing(sqlite3.connect(self.index)) as db:
                return {title: (key, digest) for title, key, digest in db.execute(
                    'select title,id,hash from cards where priority >= 9')}

        before = identities()
        (self.root/'SKILL.md').write_text('\n# 规则\n先确认目标项目的游戏版本和加载器。', encoding='utf8')
        self.tsv.write_text('\n'.join([
            'example\t2\t物品同步\t检查服务端与客户端。\t只读。\t重连。',
            'example\t2\t背包同步\t核对背包的数量。\t只读。\t重连。',
        ]), encoding='utf8')
        mc_index.build()
        with closing(sqlite3.connect(self.index)) as db:
            rows = db.execute('select title,id,hash from cards where priority>=9 order by line').fetchall()
        self.assertEqual(len(rows), 3)
        self.assertEqual(len({key for _, key, _ in rows}), 3)
        for title, (key, digest) in before.items():
            self.assertTrue(any(t == title and k == key and h != digest for t, k, h in rows))

    def test_version_metadata(self):
        (self.root/'SKILL.md').write_text(
            '---\nname: metadata_should_not_match\n---\n# 规则\nSkill version: 1.21.1\n'
            'Minecraft Java 1.21.1，分支 heads/1.21，模组版本 1.10.6。\n'
            'Minecraft 1.21 只核对当前项目。\n不要将 1.21.x 当成一个精确版本。', encoding='utf8')
        mc_index.build()
        with closing(sqlite3.connect(self.index)) as db:
            self.assertEqual(db.execute('select line,versions from cards where source="SKILL.md" order by line').fetchall(),
                             [(6, '1.21.1'), (7, '1.21'), (8, '')])

    def test_windows_sharing_conflict(self):
        original = self.index.read_bytes()
        replace = Path.replace
        busy = PermissionError('busy')
        busy.winerror = 5
        with patch.object(Path, 'replace', autospec=True, side_effect=busy) as move, patch.object(mc_index.time, 'sleep'):
            with self.assertRaises(PermissionError):
                mc_index.build()
            self.assertEqual(original, self.index.read_bytes())
            self.assertEqual(list(self.index.parent.iterdir()), [self.index])
            move.reset_mock()
            def retry(src, dst):
                if move.call_count == 1:
                    raise busy
                return replace(src, dst)

            move.side_effect = retry
            self.assertEqual(mc_index.build(), 4)
            self.assertEqual(move.call_count, 2)

    def test_new_document(self):
        (self.root/'references/new.md').write_text('# 新增\n应先核实目标版本的 ItemStack 方法。', encoding='utf8')
        with self.assertRaisesRegex(ValueError, '过期'):
            mc_index.check()
        mc_index.build()
        with closing(sqlite3.connect(self.index)) as db:
            self.assertEqual(db.execute('select versions from cards where source="references/new.md"').fetchone(), ('unknown',))
