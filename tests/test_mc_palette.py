from contextlib import closing
import json
from pathlib import Path, PureWindowsPath
import shutil
import sqlite3
import subprocess
import sys
import zlib
from collections import Counter

import pytest

from scripts.mc_palette import lookup, render


ROOT = Path(__file__).resolve().parents[1]
DB = ROOT/'assets/mc_palettes.sqlite'


def first(query, **filters):
    return lookup(dict(query=query, limit=1, **filters))['items'][0]


def test_portable_inventory_and_source_keys():
    status = lookup({'status': True})
    assert status['schema'] == 1
    assert status['vanilla'] == {'1.21.1': 3070, '26.4': 4010, '26.4.1': 5296}
    assert status['total'] == sum(status['packs'].values()) == sum(status['projects'].values()) == 72444
    assert len(status['projects'])-1 == 37 and status['skipped'] == 3
    assert lookup(dict(category='icons',source='vanilla'))['total'] == 30
    with closing(sqlite3.connect(DB.as_uri()+'?mode=ro', uri=True)) as db:
        assert db.execute('pragma integrity_check').fetchone() == ('ok',)
        assert db.execute('select count(*) from cards join samples using(number) join sources using(sid)').fetchone()[0] == status['total']
        assert not db.execute('select 1 from cards group by sid,resource,pack having count(*)>1').fetchone()
        for path, in db.execute('select path from cards union select path from skipped'):
            assert not PureWindowsPath(path).anchor and '..' not in path.split('/')


def test_community_citations_and_read_only_color_pages():
    item = first('机械动力 黄铜锭',version='1.21.1')
    assert item['resource'] == 'create:item/brass_ingot' and item['mod']=='create'
    assert item['id'] == first('brass ingot',mod='create',version='1.21.1')['id']
    assert item['id'] != first(item['resource'],version='head')['id']
    assert item['provenance']['commit'].startswith('ac0c444d') and item['path'].endswith('item/brass_ingot.png')
    assert item['dominant']['color']=='#995a3dff' and item['dominant']['count']==30
    assert item['accent']['color']=='#fff9c7ff' and item['accent']['count']==7
    colors = []
    offset = 0
    while offset is not None:
        page = lookup(dict(id=item['id'],offset=offset,limit=4))
        colors.extend(page['colors'])
        offset = page['nextOffset']
    assert len(colors)==len({c['color'] for c in colors})==9
    assert sum(c['count'] for c in colors)==item['visible']==121
    assert sum(c['ratio'] for c in colors)==pytest.approx(1)
    assert not lookup(dict(query=item['resource'],version='26.4'))['items']
    assert not lookup(dict(query=item['resource'],source='vanilla'))['items']
    with pytest.raises(ValueError):
        lookup(dict(id=item['id'],source='vanilla'))


def test_community_variants_remain_separate():
    key = 'farmersdelight:item/tomato'
    a,b = [first(key,mod=mod,version='1.21.1') for mod in ('farmers-delight','farmers-delight-refabricated')]
    assert a['id']!=b['id'] and a['name']==b['name']=='番茄'
    key = 'aether:entity/mobs/slider/slider_awake_glow'
    base, classic = [first(key,pack=p,version='1.21.1') for p in ('default','classic_base')]
    assert base['provenance']==classic['provenance'] and base['id']!=classic['id']
    assert base['dominant']['color']=='#74b2ffff' and classic['dominant']['color']=='#003deaff'
    assert '/packs/' not in base['path'] and '/packs/classic_base/' in classic['path']
    assert first('spectrum:particle/shimmerstone_sparkle_small')['pack']=='default'
    assert first('spectrum:particle/shimmerstone_sparkle_small',pack='spectrum_alternate')['pack']=='spectrum_alternate'


def test_context_and_fallback_do_not_silently_change_material():
    def keys(text, **opts):
        return {r['items'][0]['resource'] for r in lookup(dict(context=text,**opts))['results']}
    assert keys('MC 画农夫乐事的番茄和应用能源 2 的赛特斯石英水晶')=={'farmersdelight:item/tomato','ae2:item/certus_quartz_crystal'}
    assert keys('给 MC 模型画氧化铜块和白桦木板')=={'minecraft:block/oxidized_copper','minecraft:block/birch_planks'}
    assert keys('MC 黄铜锭',source='vanilla')==set()
    assert keys('Minecraft create:item/brass_ingot',version='26.4')==set()
    assert keys('Minecraft create:item/brass_ingot')=={'create:item/brass_ingot'}
    assert keys('MC 画物品图标')==set()
    assert keys('minecraft:item/not_a_real_iron_ingot')==set()
    results = lookup(dict(queries=['金','石英','樱花木柄','黄铜包边','missing:unknown/item'],limit=1))['results']
    assert [r['items'][0]['resource'] for r in results[:4]]==['minecraft:item/gold_ingot','minecraft:item/quartz','minecraft:block/cherry_planks','create:item/brass_ingot']
    assert [r['matchedQuery'] for r in results[2:4]]==['樱花木','黄铜']
    assert results[-1]['items']==[] and results[-1]['nextOffset'] is None


def test_tint_condition_alpha_and_playback_frame():
    key = first('minecraft:block/water_still',version='26.4.1')['id']
    raw = lookup(dict(id=key))['item']
    assert raw['ticks']==64 and raw['frames']==32 and raw['visible']==raw['partial']==16384
    one = lookup(dict(id=key,frame=0,biome='swamp'))
    assert one['item']['visible']==256 and one['item']['tintColor']=='#617b64'
    assert one['colors'][0]['color']=='#3e4f40b4' and one['colors'][0]['count']==105
    assert 'swamp' in raw['biomes'] and '未乘色' in render(lookup(dict(id=key)))
    grass = render(lookup(dict(query='minecraft:block/grass_block_top',limit=1)))
    assert 'snowy=false' in grass and '未乘色' in grass
    stem = first('minecraft:block/attached_melon_stem')['id']
    assert lookup(dict(id=stem,biome='fixed'))['colors']==lookup(dict(id=stem,biome='swamp'))['colors']
    old = first('minecraft:block/water_still',version='1.21.1')['id']
    for q in [dict(id=key,frame=32),dict(id=old,biome='swamp'),dict(id=stem,frame=0)]:
        with pytest.raises(ValueError):
            lookup(q)


def test_playback_weights_including_tints():
    groups = 0
    with closing(sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True)) as db:
        for body, in db.execute('select body from samples where summary like \'%"animated":true%\''):
            data = json.loads(zlib.decompress(body))
            for group in [data['raw'],*data['variants'].values()]:
                counts = Counter()
                for frame in data['animation']['frames']:
                    for color,n,_ in group['cells'][str(frame['index'])]['colors']:
                        counts[color] += n*frame['time']
                assert counts=={c:n for c,n,_ in group['sample']['colors']}
                groups += 1
    assert groups >= 1203


def test_sparse_empty_and_oversize_texture():
    mask = first('minecraft:particle/generic_0')
    assert mask['visible']==mask['unique']==1 and not mask.get('mixed')
    assert '遮罩' in ''.join(mask['advice']) and '亮核' not in ''.join(mask['advice'])
    empty = first('minecraft:gui/title/background/panorama_overlay',version='26.4.1')
    assert empty['visible']==0 and empty['dominant'] is None and empty['ramp']==[]
    huge = first('spectrum:gui/guidebook/manxi_and_her_master')
    assert huge['texture'] is None and huge['unique']==322620
    end = lookup(dict(id=huge['id'],offset=322618))
    assert len(end['colors'])==2 and end['nextOffset'] is None and end['colors'][0]['role'] is None
    assert first('energizedpower:block/item_conveyor_belt')['warning']


@pytest.mark.parametrize('args',[{}, [], {'queries':[]}, {'query':'---'}, {'queries':['a'],'limit':'4'},
    {'query':'x','unexpected':1}, {'queries':['a']*9}, {'queries':['b'],'limit':6}, {'query':'a','limit':True},
    {'status':False}, {'query':'铜','offset':-1}, {'query':'铜','biome':'swamp'}, {'source':'other'}, {'id':'bad'}])
def test_invalid_input(args):
    with pytest.raises(ValueError):
        lookup(args)


def test_cli_does_not_require_current_directory(tmp_path):
    def call(data):
        return subprocess.run([sys.executable,'-I','-S','-B','-X','utf8',str(ROOT/'scripts/mc_palette.py'),'--stdin','--json'],
                              cwd=tmp_path,input=json.dumps(data,ensure_ascii=False),capture_output=True,encoding='utf8')
    request = dict(query='机械动力 黄铜锭',version='1.21.1')
    assert json.loads(call(request).stdout)==lookup(request)
    bad = call({'queries':['铜'],'limit':'abc'})
    assert bad.returncode==2 and 'Traceback' not in bad.stderr


def test_packaged_service(tmp_path):
    if not shutil.which('node'):
        pytest.skip('需要 Node.js')
    plugin = shutil.copytree(ROOT/'packaging/guide',tmp_path/'完整入口')
    skill = plugin/'skills/minecraft-modding-guide'
    shutil.copytree(ROOT/'scripts/dsh',skill/'scripts/dsh')
    (skill/'assets').mkdir()
    for path in ('SKILL.md','assets/mc_palettes.sqlite','scripts/mc_palette.py'):
        shutil.copyfile(ROOT/path,skill/path)
    subprocess.run(['node','--input-type=module','-e','''
        import assert from 'node:assert/strict'
        import {apply} from './index.js'
        const services={},tools={}
        apply({provide:(key,value)=>{services[key]=value}, effect:fn=>fn(),on(){},
               tools:{register:t=>{tools[t.name]=t}},skills:{register:()=>()=>{}}})
        const found=await services.minecraftPalettes.read({query:'番茄',limit:1})
        assert.equal(found.items[0].resource,'farmersdelight:item/tomato')
        assert.ok((await tools.mc_palette.execute({id:found.items[0].id},{})).includes(found.items[0].dominant.color))
    '''],cwd=plugin,check=True)
