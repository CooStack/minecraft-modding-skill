import json
import argparse
import hashlib
import importlib.util
from pathlib import Path
import subprocess
import sys
import unittest


root = Path(__file__).resolve().parents[1]


def query(*args):
    result = subprocess.check_output([sys.executable,'-B','-X','utf8',str(root/'scripts/mc_community.py'),*args,'--json'], encoding='utf8')
    return [json.loads(s) for s in result.splitlines()]


class CommunityTest(unittest.TestCase):
    def test_kind_diagnostics_preserve_json_output(self):
        command = [sys.executable, '-B', '-X', 'utf8', str(root/'scripts/mc_community.py'),
                   '-v', '1.21.1', '--portable', '--json', '--limit', '1']
        for mode,term,kind,tip in [('file','distiller.geo.json','geometry','file --kind model'),
                                   ('route','食品','code','已忽略 --kind code')]:
            result = subprocess.run([*command, mode, term, '-m', 'theurgy', '--kind', kind],
                                    capture_output=True, encoding='utf8', check=True)
            self.assertIn(tip,result.stderr)
            self.assertTrue(json.loads(result.stdout.splitlines()[0]))
        for mode,kind in [('art','geometry'),('file','model')]:
            row = query(mode,'distiller.geo.json','-m','theurgy','-v','1.21.1','--kind',kind,'--portable')[0]
            self.assertEqual(row['kind'], kind)

    def test_query_diagnostics(self):
        command = [sys.executable, '-B', '-X', 'utf8', str(root/'scripts/mc_community.py'), '-v', '1.21.1']
        for args, details in [
            (['card'], ['-m', '项目 ID']),
            (['source', '-m', 'create'], ['相对路径']),
            (['route', '作物', '--limit', '101'], ['--limit', '1–100', '101']),
            (['route', '作物', '--offset', '-1'], ['--offset', '0', '-1']),
        ]:
            with self.subTest(args=args):
                result = subprocess.run([*command, *args], capture_output=True, encoding='utf8')
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)
                message = result.stderr.splitlines()[-1]
                for detail in details:
                    self.assertIn(detail, message)

    def test_compound_prompts(self):
        args=['-v','1.21.1','--portable','--limit','20']
        for phrase, expected in [
            ('自动切菜做饭，做好后放进碗里', ['processStoredItemUsingTool','cookingTick','useStoredContainersOnMeal']),
            ('让小精灵捡东西并搬运到仓库', ['tick','onInit']),
            ('小精灵把地上的物品放进最近的箱子', ['tick','tick','findClosestStorageProxy']),
            ('做个能随身带着走的箱子，放下后东西还在', ['onItemUseFirst','useWithoutItem']),
        ]:
            hits=query('route',phrase,*args)
            self.assertEqual(expected,[h['member'].split('#')[1] for h in hits])
            self.assertTrue(all('url' in h for h in hits))
        rain=query('route','造个下雨天能收集雨水的罐子',*args)
        self.assertEqual('MixinWaterFluid#ff$tryRainFill',rain[0]['member'])
        feedback=query('route','背包里有材料就自动做汤，机器忙的时候有声音和动作',*args)
        self.assertTrue({'CookingPotBlockEntity#cookingTick','CookingPotBlock#animateTick',
                         'DistillerAnimationBehaviour#animationHandler'}<={h.get('member') for h in feedback})

    def test_members(self):
        hits=query('members','CookingPotBlockEntity','-m','farmers-delight','-v','1.21.1','--limit','100')
        methods={r['name']:r for r in hits if r.get('kind')=='method'}
        self.assertTrue(all(r['owner']=='CookingPotBlockEntity' for r in methods.values()))
        self.assertEqual(209,methods['cookingTick']['line'])
        self.assertIn('useStoredContainersOnMeal',methods)
        self.assertTrue(methods['cookingTick']['params'])

    def test_links(self):
        for v,expected in [('1.21.1',['type','unresolved']),('head',['unresolved','type']),('26.4',['unresolved','unresolved'])]:
            hits=query('links','geckolib','-m','neo-origins','-v',v,'--portable')
            self.assertEqual(expected,[h['match'] for h in hits])
            for h in hits:
                self.assertEqual('reflection',h['access'])
                self.assertEqual('type'==h['match'],'host_url' in h)
        for v,expected in [('1.21.1','type'),('head','unresolved')]:
            hits=query('links','geckolib','-m','epic-fight','-v',v,'--limit','20')
            self.assertEqual([expected]*12,[h['match'] for h in hits])
            if v=='1.21.1':
                event=next(h for h in hits if h['qualified'].endswith('.GeoRenderEvent'))
                self.assertNotIn('host_url',event)
                self.assertEqual({'fabric','forge','neoforge'},{c['host_path'].split('/')[0] for c in event['candidates']})
        hit=query('links','ae2','-m','enderio','-v','1.21.1','--limit','1')[0]
        self.assertIn(hit['host_sha'],hit['host_url'])
        self.assertIn(hit['sha'],hit['url'])
        self.assertNotEqual(hit['host_sha'],hit['sha'])
        self.assertEqual([{'hits':0}],query('links','combat-roll','-m','techreborn','-v','1.21.1'))

    def test_art(self):
        args=['art','distiller','-m','theurgy','--portable']
        bones=query('art','afrit.geo.json','-m','occultism','-v','1.21.1','--list-art','bones','--limit','20')
        self.assertEqual(15,len(bones))
        clips=query(*args,'-v','head','--list-art','clips')
        self.assertEqual(4,len(clips))
        self.assertEqual(1.8,next(r['duration'] for r in clips if r['clip']=='animation.distiller.start'))
        joint=query('art','animmodels','-m','epic-fight','-v','1.21.1','--list-art','joints')[0]
        self.assertIn('transforms',joint)
        for version in ('head','1.21.1'):
            geometry,texture,animation=query(*args,'-v',version,'--limit','3')[:3]
            self.assertEqual(geometry['detail']['geometry'][0]['atlas'],texture['detail']['size'])
            self.assertEqual(4,animation['detail']['clip_count'])
            top=query(*args,'-v',version,'--clip','animation.distiller.start','--bone','top')[0]
            self.assertEqual(('position',0,1.8,3),(top['channel'],top['first'],top['last'],top['timestamps']))
        links=query('art','models/block/cooking_pot.json','--edges','-m','farmers-delight','-v','1.21.1','--limit','100')
        side=[row for row in links if row.get('resource')=='farmersdelight:block/cooking_pot_side']
        self.assertIn('/textures/particle',{r['pointer'] for r in side})
        self.assertTrue(all(r['ref']=='heads/1.21' and r['target'].endswith('cooking_pot_side.png') for r in side))
        self.assertGreater(len({r['pointer'] for r in side}),1)

    def test_method_calls(self):
        args=['-m','farmers-delight','-v','1.21.1','--portable']
        entry='CookingPotBlockEntity#cookingTick'
        summary=query('explain',entry,*args)[0]['summary']['body']
        self.assertEqual(19,summary['call']['count'])
        self.assertEqual([216,'didInventoryChange'],summary['write']['sample'][0])
        self.assertEqual(5,len(summary['call']['sample']))
        registration=query('explain','ClientSetupEvents#init',*args)[0]['summary']
        self.assertIn([39,'register'],registration['lambda']['call']['sample'])
        flow=query('flow',entry,*args,'--limit','100')
        self.assertTrue(any(r.get('event')=='condition' and r['line']==215 and 'canCook' in r['names'] for r in flow))
        self.assertTrue(any(r.get('event')=='write' and r['line']==216 and 'didInventoryChange' in r['names'] for r in flow))
        call=query('calls',entry,'--callee','processCooking',*args)[0]
        self.assertEqual((entry,216,'body'),(call['caller'],call['line'],call['context']))
        reverse=query('callers','processCooking',*args)[0]
        self.assertEqual(call['url'],reverse['url'])
        register=query('calls','ClientSetupEvents#init','--callee','register',*args)[0]
        self.assertEqual('lambda',register['context'])
        kotlin=query('calls','HealingMachineBlockEntity#activate','--callee','setUser','-m','cobblemon','-v','1.21.1')[0]
        self.assertEqual(118,kotlin['line'])
        animation=query('calls','DistillerAnimationBehaviour#animationHandler','--callee','setAnimation','-m','theurgy','-v','1.21.1')
        self.assertEqual([37,41,45,49],[row['line'] for row in animation])

    def test_portable_behavior_links(self):
        spec = importlib.util.spec_from_file_location('mc_community',root/'scripts/mc_community.py')
        atlas = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(atlas)
        digest=hashlib.sha256(b'one\r\ntwo\r\n').digest()
        self.assertEqual(['one','two'],atlas.verified_text(b'one\ntwo\n',digest))
        with self.assertRaisesRegex(ValueError,'摘要不一致'):
            atlas.verified_text(b'one\nchanged\n',digest)
        projects = {r['project'] for r in atlas.catalog()} | {'geckolib'}
        self.assertEqual(projects,set(atlas.behaviors()))
        for mod, rules in atlas.behaviors().items():
            for _,words,_ in rules:
                for v in ('head','1.21.1'):
                    args = argparse.Namespace(cache=root,portable=True,mode='route',term=words[0],
                                              version=v,mod=mod,sha=None,limit=5,offset=0)
                    rows=list(atlas.run(args))
                    if mod=='mutant-monsters' and v=='head':
                        self.assertNotIn('url',rows[0])
                        self.assertIn('1.21.1',rows[0]['check'])
                        continue
                    self.assertTrue(any('/blob/'+r['sha'] in r.get('url','') for r in rows),(mod,v,words[0]))

    def test_short_prompts(self):
        for phrase,member in [('做一个会自动做饭的锅','CookingPotBlockEntity#cookingTick'),
                              ('下雨天会唱歌的风铃','SoakingEffects#getRainChange'),
                              ('我的小精灵会捡东西','PickupItemsGoal#tick'),
                              ('从夜空收集月光的灯','SolarPanelBlockEntity#tick')]:
            hit=query('route',phrase,'-v','1.21.1','--portable','--limit','1')[0]
            self.assertEqual(member,hit['member'])
            self.assertIn('#L'+str(hit['line']),hit['url'])

    def test_portable_versions(self):
        for v,prefix in [('1.21.1','software.bernie.geckolib.'),('head','com.geckolib.')]:
            args=['-v',v,'--portable','--limit','1']
            self.assertTrue(query('imports','geckolib','-m','theurgy',*args)[0]['imported'].startswith(prefix))
            api=query('symbol','AnimationController#triggerableAnim','-m','geckolib',*args)[0]
            self.assertTrue(api['pkg'].startswith(prefix))
            self.assertLess(api['line'],api['last'])
        self.assertIn('positions',query('refs','KineticNetwork','-m','create','-v','1.21.1','--portable')[0])
        self.assertIn('sample',query('file','distiller.animation.json','-v','head','-m','theurgy','--portable')[0]['detail'])
        self.assertIn('/-/blob/',query('symbol','HealingMachineBlockEntity','-v','head','-m','cobblemon','--portable')[0]['url'])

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
