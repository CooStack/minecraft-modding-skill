import json
from pathlib import Path
import subprocess
import sys
import unittest


root = Path(__file__).resolve().parents[1]


def query(*args):
    result = subprocess.check_output([sys.executable,'-B','-X','utf8',str(root/'scripts/mc_community.py'),*args,'--json'], encoding='utf8')
    return [json.loads(s) for s in result.splitlines()]


class CommunityTest(unittest.TestCase):
    def test_scope(self):
        rows=json.loads((root/'references/community/manifest.json').read_text(encoding='utf8'))
        self.assertEqual(len({r['project'] for r in rows if r['mc']=='1.21.1'}),44)
        self.assertEqual(len({r['project'] for r in rows if r['mc']=='26.4'}),17)
        self.assertTrue(all(r['anchors'] and len(r['sha256'])==64 for r in rows))
        self.assertEqual(query('route','仓库自动合成','-v','1.21.1')[0]['mod'],'ae2')
        self.assertEqual(query('route','案板切菜','-v','26.4'),[{'hits':0}])
        self.assertEqual(query('route','案板切菜','-v','1.21.1')[0]['mod'],'farmers-delight')
        self.assertEqual(query('card','-m','farmers-delight-refabricated','-v','26.4')[0]['mod'],'farmers-delight-refabricated')
        self.assertIn('warning',query('symbol','Variable','-m','integrated-dynamics','-v','26.4')[0])

    @unittest.skipUnless((root/'research/community-cache/sources.json').exists(),'需要本地上游归档')
    def test_local(self):
        args=['-m','create','-v','1.21.1']
        hit=query('symbol','KineticNetwork',*args)[0]
        self.assertIn('KineticNetwork',query('source',hit['path'],*args,'--line',str(hit['line']))[0]['body'])
        self.assertIn('positions',query('refs','KineticNetwork',*args)[0])
        self.assertIn('size',query('file','cooking_pot','-m','farmers-delight','-v','1.21.1','--kind','texture')[0]['detail'])
        self.assertIn('clips',query('file','.animation.json','-m','cobblemon','-v','1.21.1','--kind','animation')[0]['detail'])
        self.assertTrue(query('file','structure','-m','moogs-voyager-structures','-v','26.4','--kind','data')[0]['path'])
