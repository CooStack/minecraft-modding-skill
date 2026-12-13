from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
import zipfile


root = Path(__file__).resolve().parents[1]


class MainlineTest(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        cache = Path(folder.name)
        sha = 'a'*40
        self.archive = cache/(sha+'.zip')
        with zipfile.ZipFile(self.archive,'w') as z:
            z.writestr(sha+'/Example.java','class Example {}')
        digest = hashlib.sha256(self.archive.read_bytes()).hexdigest()
        row = dict(id='geckolib',name='GeckoLib',repo='https://github.com/bernie-g/geckolib',
                   scope='',branch='sample',sha=sha,sha256=digest,notes='测试快照')
        (cache/'heads.json').write_text(json.dumps([row]),encoding='utf8')
        self.db = cache/(sha+'.sqlite')
        with closing(sqlite3.connect(self.db)) as db:
            db.executescript('''create table meta(sha,sha256);
                              create table files(path,kind,issue);
                              insert into files values('Example.java','code','');''')
            db.execute('insert into meta values(?,?)',(sha,digest))
            db.commit()
        self.command = [sys.executable,'-B','-X','utf8',str(root/'scripts/mc_community.py'),
                        '-v','head','--cache',str(cache),'--json']

    def test_route(self):
        result = subprocess.check_output([*self.command,'route','骨骼动画'],encoding='utf8')
        hit = json.loads(result)
        self.assertEqual((hit['mod'],hit['ref'],hit['mc']),('geckolib','sample','head'))

    def test_source(self):
        args = [*self.command,'source','Example.java','-m','geckolib']
        self.assertEqual(json.loads(subprocess.check_output(args))['body'],'class Example {}')
        self.archive.write_bytes(b'bad')
        self.assertIn('归档校验失败',subprocess.run(args,capture_output=True,encoding='utf8').stderr)

    def test_wrong_index(self):
        with closing(sqlite3.connect(self.db)) as db:
            db.execute("update meta set sha='wrong'")
            db.commit()
        result = subprocess.run([*self.command,'source','Example.java','-m','geckolib'],
                                capture_output=True,encoding='utf8')
        self.assertIn('数据库与提交不匹配',result.stderr)
