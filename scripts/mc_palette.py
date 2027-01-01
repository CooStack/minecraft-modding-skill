"""原版与社区纹理色卡：按名称、资源键检索，按命中 ID 读取实测色频。"""
import argparse
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3
import sys
import unicodedata
import zlib


def normalize(word):
    return re.sub(r'[\s·_-]+', '', unicodedata.normalize('NFKC', word).lower())


def validate(args):
    if not isinstance(args, dict):
        raise ValueError('查询应为对象')
    allowed = {'status', 'id', 'query', 'queries', 'context', 'mod', 'version', 'category', 'pack',
               'biome', 'frame', 'limit', 'offset', 'source'}
    if args.keys() - allowed:
        raise ValueError('未知参数：' + ', '.join(sorted(args.keys() - allowed)))
    if sum(k in args for k in ('status', 'id', 'query', 'queries', 'context')) > 1:
        raise ValueError('概览、详情、查询与多件查询不能同时指定')
    if 'status' in args and (args['status'] is not True or len(args) != 1):
        raise ValueError('概览只传 status:true')
    if ('biome' in args or 'frame' in args) and 'id' not in args:
        raise ValueError('请先选择色卡 ID，再指定群系或播放帧')
    if 'id' in args and args.keys() - {'id', 'source', 'biome', 'frame', 'offset', 'limit'}:
        raise ValueError('详情已锁定版本和项目，请用搜索筛选')
    if 'context' in args and args.keys() - {'context', 'version', 'source', 'mod'}:
        raise ValueError('绘图上下文只接受版本和来源筛选')
    if args.get('source', 'all') not in ('vanilla', 'community', 'all'):
        raise ValueError('source 可选 vanilla、community、all')
    for key, value in args.items():
        if key == 'context':
            if not isinstance(value,str) or not 0 < len(value) <= 2048:
                raise ValueError('绘图上下文限 1–2048 字')
        elif key in ('limit', 'offset', 'frame'):
            if type(value) is not int or not 0 <= value <= 2**31-1 or key == 'limit' and not 1 <= value <= 100:
                raise ValueError('limit 需为 1–100，offset 和 frame 需为非负整数')
        elif key != 'status':
            values = value if key == 'queries' else [value]
            if not isinstance(values, list) or not 1 <= len(values) <= 8 or not all(
                    isinstance(v, str) and 0 < len(v) <= 160 and normalize(v) and not re.search(r'[\x00-\x1f]',v) for v in values):
                raise ValueError('请给出有效短文本（最多 160 字），queries 每次 1–8 件')
    if 'queries' in args and args.get('limit',2) > 5:
        raise ValueError('多件查询每件最多返回 5 条，请使用 offset 续查')


def swatch(row, visible):
    if row is None:
        return None
    rgba, count, role = row
    return dict(color=f'#{rgba:08x}', count=count, ratio=count/visible, role=role)


def advice(item):
    if not item['visible']:
        return ['此条件下没有可见色。']
    notes = []
    if item.get('condition'):
        notes.append('条件：'+item['condition'].rstrip('。')+'。')
    if item.get('tint') and not item.get('tintColor'):
        notes.append('这是未乘色的底图（raw），按显示状态选择着色来源。')
    elif not item.get('tintColor') and 'statistics' not in item['provenance']:
        notes.append('源图统计，未核实运行时染色和叠层。')
    if item['unique']==1:
        notes.append('仅一种可见色，若作遮罩，另看运行时乘色。')
    elif item.get('mixed'):
        notes.append('若涉及多种材质，按部件分开选色。')
    if item['partial']:
        notes.append('保留透明度，在目标底色上看叠色。')
    if item['category'] == 'block' and item['wrap']:
        notes.append('按实际铺面校准色簇，跨边检查接缝。')
    elif item['category'] == 'item':
        notes.append('按部件安排明暗，在原尺寸看亮点是否抢过主体。')
    elif item['category'] in ('entity', 'models'):
        notes.append('按真实 UV 的转面续接纹路，贴回模型核对。')
    elif item['category'] == 'particle':
        notes.append('在明暗背景复查粒子混合和叠加效果。')
    elif item['category'] == 'gui':
        notes.append('把底板和提示色分开，在实际界面核对文字与状态对比。')
    return notes


def describe(row, data, source):
    item = {k: row[k] for k in ('id', 'resource', 'pack', 'category', 'name', 'path')}
    item.update(mod=source['mod'], title=source['title'], versions=source['versions'].split(),
                provenance=json.loads(source['provenance']))
    item.update(json.loads(row['tags']))
    item.update(data)
    item['dominant'] = swatch(item['dominant'], item['visible'])
    item['accent'] = swatch(item.get('accent'), item['visible'])
    item['advice'] = advice(item)
    return item


def allowed(source, args):
    return (args.get('mod',source['mod']) == source['mod']
            and ('version' not in args or args['version'] in source['versions'].split())
            and args.get('source') in (None, 'all', 'vanilla' if source['mod']=='minecraft' else 'community'))


def detail(db, args, sources):
    row = db.execute('select * from cards join samples using(number) where id=?', (args['id'],)).fetchone()
    if row is None or not allowed(sources[row['sid']],args):
        raise ValueError('未找到色卡，请使用搜索命中的完整 id')
    info = json.loads(row['summary'])
    body = json.loads(zlib.decompress(row['body']))
    tint = (body.get('tint') or {}).get('colors', {})
    biome = args.get('biome', 'raw')
    if biome != 'raw' and biome not in tint:
        raise ValueError('该来源没有此着色绑定；请查原色或选用 biomes 中的值')
    group = body['raw'] if biome == 'raw' else body['variants'][tint[biome]]
    sample = group['sample']
    if 'frame' in args:
        frame = args['frame']
        if not info['animated'] or frame >= info['frames']:
            raise ValueError('该色卡没有此播放帧')
        position = body['animation']['frames'][frame]
        sample = group['cells'][str(position['index'])]
        info.update(frame=frame, index=position['index'], duration=position['time'])
    if info['animated']:
        info['interpolate'] = body['animation']['interpolate']
    colors = sample.pop('colors')
    info.update(sample, dominant=colors[0] if colors else None,
                accent=next((c for c in colors if c[2] == 'reflection'),None), biome=biome,
                biomes=['raw', *tint], tintColor=tint.get(biome))
    start = args.get('offset', 0)
    end = start + args.get('limit', 16)
    return dict(item=describe(row, info, sources[row['sid']]), offset=start, total=len(colors),
                colors=[swatch(c, info['visible']) for c in colors[start:end]],
                nextOffset=end if end < len(colors) else None)


def search(db, args, sources, query):
    # 先按来源筛选，小版本与默认分支只按清单中的显式标记匹配。
    words = [normalize(w) for w in query.split() if normalize(w)]
    chosen = {sid for sid,entry in sources.items() if allowed(entry,args)}
    if len(words) > 1:
        labels = {}
        for sid, r in sources.items():
            for title in (r['mod'], *r['title'].split(' / ')):
                labels.setdefault(normalize(title),set()).add(sid)
        for n in range(len(words)-1,0,-1):
            matches = labels.get(''.join(words[:n]))
            if matches:
                chosen &= matches
                words = words[n:]
                break
    if not words and not args.keys() & {'version','category','mod','source','pack'}:
        raise ValueError('请指定检索词、筛选条件或 --status')
    filters, values = [], []
    if len(chosen) != len(sources):
        filters.append('sid in (' + ','.join('?' for _ in chosen) + ')')
        values.extend(chosen)
    if args.get('pack') != 'all':
        filters.append('pack=?')
        values.append(args.get('pack', 'default'))
    if 'category' in args:
        filters.append('category=?')
        values.append(args['category'])
    if len(words) == 1 and ':' in words[0]:
        filters.append('resource=?')
        values.append(query.split()[-1].lower())
    else:
        for word in words:
            filters.append("instr(replace(words,'的',''),?)>0" if re.search('[\u4e00-\u9fff]',word) and '的' not in word
                           else 'instr(words,?)>0')
            values.append(word)
    term = ''.join(words)
    where = ' and '.join(filters) or '1'
    # 同名、同资源键的不同提交保留独立结果；只读取当前页的统计摘要。
    sql = f'select id,sid,name,resource,pack,category,tags,words from cards where {where}'
    def order(r):
        resource = r['resource']
        src = sources[r['sid']]
        label = normalize(r['name'].split(' · ')[0])
        exact = term in (normalize(resource), normalize(resource.rsplit('/', 1)[-1]), label, label.replace('的',''))
        component = resource.endswith(('_ingot','_gem','_planks','_crystal','_sheet')) or '"part":"gem"' in r['tags']
        return (not exact, r['pack'] != 'default', term not in r['words'].split(),
                r['category'] not in ('item','block'), not exact and '"mixed":true' in r['tags'],
                not component, src['mod'] != 'minecraft', src['versions'] == 'head',
                len(r['name']), len(resource), resource, r['sid'], r['id'])
    start = args.get('offset',0)
    end = start + args.get('limit', 2 if 'queries' in args else 5)
    if not term:
        total = db.execute(f'select count(*) from cards where {where}',values).fetchone()[0]
        hits = db.execute(sql+' order by id limit ? offset ?', [*values,end-start,start])
    else:
        hits = sorted(db.execute(sql,values), key=order)
        total = len(hits)
        hits = hits[start:end]
    if not total and ':' not in query:
        material = re.sub(r'(?:制成的|制的|制|的)?(?:手柄|握柄|刀柄|剑柄|柄|刀刃|斧刃|剑刃|刃口|外壳|包边|饰边|边框|镶边|纹理|质感)$',
                          '',query.strip()).rstrip()
        if material and material != query.strip() and len(material.split()) == len(query.split()):
            found = search(db,args,sources,material)
            if found['total']:
                return {**found,'query':query,'matchedQuery':found.get('matchedQuery',material)}
    items = []
    for hit in hits:
        row = db.execute('select cards.*,summary from cards join samples using(number) where id=?', (hit['id'],)).fetchone()
        items.append(describe(row,json.loads(row['summary']),sources[row['sid']]))
    return dict(query=query, offset=start, total=total, items=items,
                nextOffset=end if end < total else None)


def from_context(db, args, sources):
    """只从本轮绘图题面识别库中已有的名称，长词优先，结果不回传题面。"""
    text = unicodedata.normalize('NFKC',args['context']).lower()
    candidates = set()
    keys = r'[a-z0-9_.-]+:[a-z0-9_./-]+/[a-z0-9_./-]+'
    for match in re.finditer(keys, text):
        candidates.add((match.start(),match.group().rstrip('.')))
    text = re.sub(keys,lambda m:' '*len(m.group()),text)
    # 使用原始名称或材料名，避免把「金属」拆成「金」，也不按单个英语词片段猜测。
    sql = """select distinct name,resource from cards where pack='default' and
             (instr(?,name)>0 or (instr(name,'的') and instr(?,replace(name,'的',''))>0)
              or (length(name)>2 and instr(?,substr(name,1,length(name)-1))>0)
              or (category in ('item','block') and instr(?,replace(substr(resource,instr(resource,'/')+1),'_',' '))>0))"""
    for name,key in db.execute(sql,(text,)*4):
        if re.fullmatch(r'[\u4e00-\u9fff]{2,}',name) and name!='物品':
            if name in text:
                candidates.add((text.index(name),name))
            elif '的' in name and len(name.replace('的',''))>1 and name.replace('的','') in text:
                short = name.replace('的','')
                candidates.add((text.index(short),short))
            elif name.endswith(('锭','板','块','片')) and name[:-1] in text:
                candidates.add((text.index(name[:-1]),name[:-1]))
        label = key.split('/',1)[-1].replace('_',' ')
        if len(label)>=4 and label in text and re.fullmatch('[a-z ]+',label):
            m = re.search(r'(?<![a-z_])'+label+r'(?![a-z_])',text)
            if m:
                candidates.add((m.start(),label))
    labels = {title.lower():s['mod'] for s in sources.values() for title in (s['mod'],*s['title'].split(' / '))}
    results, spans, used = [], [], set()
    for pos,word in sorted(candidates,key=lambda c:(-len(c[1]),c[0],c[1]))[:12]:
        if len(word)>160 or any(pos<b and pos+len(word)>a for a,b in spans):
            continue
        # 完整名称在指定来源里未命中，也不能改成包含在内的另一种材料。
        spans.append((pos,pos+len(word)))
        filters = {**args,'limit':1}
        before = text[:pos].rstrip().removesuffix('的').rstrip()
        for label,mod in labels.items():
            if ':' not in word and label!='minecraft' and before.endswith(label) and not (label=='create' and before=='create'):
                filters.setdefault('mod',mod)
                break
        result = search(db,filters,sources,word)
        if result['items'] and result['items'][0]['visible'] and result['items'][0]['id'] not in used:
            results.append(result)
            used.add(result['items'][0]['id'])
            if len(results)==3:
                break
    return results


def lookup(args):
    validate(args)
    path = Path(__file__).resolve().parents[1]/'assets/mc_palettes.sqlite'
    with closing(sqlite3.connect(path.as_uri()+'?mode=ro',uri=True)) as db:
        if db.execute('pragma user_version').fetchone()[0] != 1:
            raise ValueError('色卡索引版本不匹配')
        db.row_factory = sqlite3.Row
        sources = {row['sid']:row for row in db.execute('select * from sources')}
        if args.get('status'):
            counts = dict(db.execute('select mod,count(*) from cards join sources using(sid) group by mod order by mod'))
            versions = dict(db.execute("select versions,count(*) from cards join sources using(sid) where mod='minecraft' group by sid"))
            packs = dict(db.execute('select pack,count(*) from cards group by pack order by pack'))
            return dict(schema=1,total=sum(counts.values()),projects=counts,vanilla=versions,packs=packs,
                        skipped=db.execute('select count(*) from skipped').fetchone()[0])
        if 'id' in args:
            return dict(schema=1,**detail(db,args,sources))
        if 'context' in args:
            return dict(schema=1,results=from_context(db,args,sources))
        if 'queries' in args:
            return dict(schema=1,results=[search(db,args,sources,q) for q in args['queries']])
        return dict(schema=1,**search(db,args,sources,args.get('query','')))


def brief(item):
    label = f"{item['mod']} {'/'.join(item['versions'])} {item['resource']}"
    if 'commit' in item['provenance']:
        label += ' @'+item['provenance']['commit'][:8]
        label += ' '+ '/'.join(dict.fromkeys(ref['status'] for ref in item['provenance']['refs']))
    if item['pack'] != 'default':
        label += ' ' + item['pack']
    msg = f"{label} · {item['name']} · {item['width']}×{item['height']} · id={item['id']}"
    if item['animated']:
        msg += f" · 播放帧 {item['frame']}" if 'frame' in item else f" · {item['frames']} 帧按时长合计"
    if item.get('tintColor'):
        msg += f" · {item['biome']} {item['tintColor']}"
    if item['dominant']:
        main = item['dominant']
        msg += f"\n最高频色 {main['color']} ({main['ratio']:.1%}) · 暗→亮 " + ' '.join(item['ramp'])
        if item.get('accent'):
            accent = item['accent']
            msg += f" · 小面积亮色 {accent['color']} ({accent['ratio']:.1%})"
    texture = item['texture']
    if texture and item['visible']:
        direction = {'horizontal':'横向','vertical':'竖向','diagonal':'↘','anti-diagonal':'↗',
                     'mixed':'混合方向','none':'无主方向'}[texture['direction']]
        msg += f" · {direction}，平均色簇 {texture['cluster']:.1f} 格"
    return msg + ' ' + ''.join(item['advice']) + item.get('warning','')


def render(result):
    if 'projects' in result:
        return f"原版 {result['vanilla']} · 合计 {result['total']} · 跳过 {result['skipped']}\n资源包 {', '.join(result['packs'])}\n" + ' '.join(
            f'{mod}={n}' for mod,n in result['projects'].items())
    if 'results' in result:
        return '\n'.join(map(render,result['results']))
    if 'item' in result:
        item = result['item']
        lines = [brief(item),item['path'],json.dumps(item['provenance'],ensure_ascii=False),
                 f"可见 {item['visible']}（含半透明 {item['partial']}），透明 {item['clear']}；共 {result['total']} 色"]
        if len(item['biomes'])>1:
            lines.append('biome: '+', '.join(item['biomes']))
        lines.extend(f"{c['color']} {c['count']} ({c['ratio']:.2%}) {c['role'] or ''}" for c in result['colors'])
    else:
        match = f"（放宽到材料：{result['matchedQuery']}）" if 'matchedQuery' in result else ''
        lines = [f"{result['query']}{match} · {result['total']} 条", *map(brief,result['items'])]
    if result['nextOffset'] is not None:
        lines.append(f"续页 --offset {result['nextOffset']}")
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query',nargs='?')
    for key in ('id','source','mod','version','pack','category','biome'):
        parser.add_argument('--'+key)
    for key in ('frame','offset','limit'):
        parser.add_argument('--'+key,type=int)
    parser.add_argument('--status',action='store_true',default=None)
    parser.add_argument('--json',action='store_true')
    parser.add_argument('--stdin',action='store_true',help='从标准输入读取单个 JSON 对象')
    opts = vars(parser.parse_args())
    machine, stdin = opts.pop('json'), opts.pop('stdin')
    try:
        args = {k:v for k,v in opts.items() if v is not None}
        if stdin:
            if args:
                raise ValueError('--stdin 不能与查询参数混用')
            args = json.load(sys.stdin)
        result = lookup(args)
        print(json.dumps(result,ensure_ascii=False,separators=(',',':')) if machine else render(result))
    except (ValueError,sqlite3.Error,zlib.error,OSError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
