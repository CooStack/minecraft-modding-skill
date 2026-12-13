"""对随仓库发布的阅读页做离线检查，无需源码缓存或第三方依赖。"""
from html.parser import HTMLParser
from pathlib import Path
import unittest


root = Path(__file__).resolve().parents[1] / 'references/community'


class Reader(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = []
        self.books = []
        self.feed(path.read_text(encoding='utf8'))
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if 'id' in values:
            self.ids.append(values['id'])
        if tag == 'article':
            self.books.append(values['id'])
        if tag == 'a':
            self.links.append(values['href'])


class MainlineReaderTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reader = Reader(root / 'mainline/read.html')

    def test_topics(self):
        expected = {f'{name}-{p.stem}' for name in ('mainline', 'iris', 'geckolib')
                    for p in (root / name).glob('*.md')}
        self.assertEqual(set(self.reader.books), expected)
        self.assertEqual(len(self.reader.ids), len(set(self.reader.ids)))
        self.assertEqual(self.reader.books[0], 'mainline-index')

    def test_links(self):
        handbook = Reader(root / 'handbook/read.html')
        for link in self.reader.links:
            if link.startswith('https://'):
                continue
            file, _, anchor = link.partition('#')
            if not file:
                self.assertIn(anchor, self.reader.ids)
            else:
                path = (root / 'mainline' / file).resolve()
                self.assertTrue(path.is_relative_to(root.parent) and path.is_file(), link)
                if anchor:
                    self.assertEqual(path, root / 'handbook/read.html')
                    self.assertIn(anchor, handbook.ids)

    def test_project_routes(self):
        source = root.parents[1] / 'research/community-mods-2026-12-13/topics.tsv'
        rows = [line.split('\t') for line in source.read_text(encoding='utf8').splitlines()]
        projects = {r[0] for r in rows}
        self.assertEqual(len(rows), len(projects))
        self.assertEqual(projects - {'geckolib'}, {p.stem for p in (root / 'handbook').glob('*.md')}
                         - {'index', 'deep-systems'})
        for key, topic, label, question in rows:
            path = (root / 'mainline' / (topic + '.md')).resolve()
            self.assertIn(f'#{path.parent.name}-{path.stem}', self.reader.links, key)
            self.assertTrue(label and question)
