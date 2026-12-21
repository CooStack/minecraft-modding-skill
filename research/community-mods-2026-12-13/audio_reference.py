"""关联社区快照、原始音频特征与播放事件；发布本机离线参考页。"""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
from statistics import median

from resource_links import cache, docs, readonly, shard, snapshots

audio = cache/'audio'
rules = [
    ('音乐与唱片', 'music disc soundtrack bgm jukebox ost theme record', '构思不同的节奏型和旋律走向，保留段落长度与疏密变化，不复刻旋律。'),
    ('环境与天气', 'ambient ambience weather rain wind cave thunder waterfall', '用两层独立噪声缓慢调制，避免明显周期；检查循环接缝。'),
    ('界面与提示', 'gui ui click button menu notification select unlock error success', '用干净短脉冲标记动作，再叠较轻的确认音，连续点击时避免叠加过响。'),
    ('移动与脚步', 'step footstep walk run sprint land jump roll flap swim', '先做材质接触，再加摩擦尾音；准备数个力度略有差异的变体。'),
    ('机械与动力', 'machine motor steam engine piston cogwheel belt mechanical compressor crank press generator factory gearbox turbine drill pump', '分开制作启动、稳定运转和停机三段，运转层试用窄带噪声与错相节拍。'),
    ('魔法与传送', 'magic spell portal teleport enchant ritual summon cast spellcast mana', '分离蓄力和释放，靠音高滑移和短混响标记触发点，保留取消反馈。'),
    ('液体与容器', 'fluid bottle splash liquid bucket water lava drink pour bubble', '分层制作主液流和不规则气泡，按容器尺寸调整共鸣。'),
    ('交互与碰撞', 'break place hit impact knock crash smash explode explosion open close door equip', '用瞬态标出接触点，分开调节物体共鸣和少量碎屑声。'),
    ('实体与动作', 'mob entity hurt death idle cry roar attack growl voice talk swing swings charge slash slashes', '用独立合成声源做音高和共振峰变化，分开设计待机、动作和受击的轮廓。'),
    ('其他声音', '', '先确定触发动作与材质，再分开设计起音、主体和尾部。')]


def classify(sources):
    words = set()
    for s in sources:
        text = ' '.join([s['path'].split('/sounds/')[-1],*s['events']])
        words.update(re.findall('[a-z]+',text.lower()))
    return next((title,hint) for title,tokens,hint in rules if not tokens or words.intersection(tokens.split()))


def describe(c):
    category,hint = classify(c['sources'])
    c['category']=category
    if c.get('error') or any(c.get(k) is None for k in ('duration','attack_ms','centroid_hz','low','mid','high')):
        c.update(style='缺少完整测量',brief='请先试听核实；不根据文件名推断音色。')
        return
    when=c['attack_ms']
    energy=[c['low'],c['mid'],c['high']]
    if sum(energy)<0.001 or (c.get('peak_db') is not None and c['peak_db']<-85):
        c.update(style='近静音',brief='参考信号过弱，不用作音色目标。')
        return
    band=('低频','中频','高频')[energy.index(max(energy))]
    tone=band+'占优' if max(energy)>=0.55 else '频带分散'
    edge='快速起音' if when<=25 else '渐强起音' if when>=150 else '中速起音'
    duration=c['duration']
    c['style']=f'{edge} · {tone} · '+('短音' if duration<0.45 else '中等时长' if duration<2 else '长音')
    c['brief']=(f'原创{category}，时长约 {duration:.2f} 秒，起音参考 {when:.0f} 毫秒。'
                f'频谱重心约 {c["centroid_hz"]:.0f} Hz，低、中、高频能量约为 '+
                ' / '.join(f'{v:.0%}' for v in energy)+'。'+hint+'重新设计声源，不采样原录音。')


def events_for(row):
    parents=defaultdict(set)
    direct=defaultdict(set)
    options=defaultdict(list)
    with readonly(cache/'media'/shard(row).name) as db:
        if db.execute('select sha,scope,digest from meta').fetchone()!=(row['sha'],row['scope'],row['sha256']):
            raise ValueError(row['sha'])
        for event,kind,ref,config in db.execute('select event,type,ref,options from sound order by event,ordinal'):
            if kind=='event':
                parents[ref].add(event)
            elif kind=='file':
                direct[ref].add(event)
            options[event].append(json.loads(config))
        for path,ref in db.execute('select path,resource from file join audio using(id) where resource is not null'):
            events=set(direct[ref])
            pending=list(events)
            while pending:
                more=parents[pending.pop()]-events
                pending.extend(more)
                events.update(more)
            yield path,sorted(events),{k:options[k] for k in sorted(events)}


def publish():
    rows=snapshots(False)
    names={(r['id'],r['sha']):r['name'] for r in rows}
    expected=set()
    for r in rows:
        with readonly(shard(r)) as db:
            expected.update((r['id'],r['sha'],path) for path, in db.execute("select path from resource where lower(path) like '%.ogg'"))
    mappings={}
    configs={}
    for row in rows:
        configs[row['sha']]={}
        for path,events,options in events_for(row):
            mappings[row['sha'],path]=events
            configs[row['sha']].update(options)
    if not any(mappings.values()):
        raise ValueError('未定位到任何声音事件')
    clips=[]
    seen=set()
    hashes=set()
    groups=defaultdict(list)
    for line in (audio/'features.jsonl').read_text(encoding='utf8').splitlines():
        c=json.loads(line)
        digest=c['hash']
        if not re.fullmatch('[a-f0-9]{64}',digest) or digest in hashes:
            raise ValueError(digest)
        with (audio/'clips'/(digest+'.ogg')).open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=digest:
                raise ValueError('音频摘要不匹配 '+digest)
        hashes.add(digest)
        for source in c['sources']:
            key=source['id'],source['sha'],source['path']
            if key in seen or key not in expected:
                raise ValueError(key)
            seen.add(key)
            source.update(name=names[key[:2]],events=mappings.get(key[1:],[]))
        describe(c)
        clips.append(c)
        if c['style'] not in ('缺少完整测量','近静音'):
            for project in {x['id'] for x in c['sources']}:
                groups[project,c['category']].append(c)
    if expected!=seen:
        raise ValueError(('缺失音频路径',len(expected-seen)))
    clips.sort(key=lambda c:(bool(c.get('error')),not any(s['events'] for s in c['sources']),c['category']!='机械与动力',c['hash']))
    data=json.dumps(clips,ensure_ascii=False,allow_nan=False,separators=(',',':')).replace('<','\\u003c')
    template=Path(__file__).with_name('audio.html').read_text(encoding='utf8')
    if template.count('__AUDIO_DATA__')!=1:
        raise ValueError('模板与数据不匹配')
    (audio/'index.html').write_text(template.replace('__AUDIO_DATA__',data),encoding='utf8')
    (audio/'library.json').write_text(data,encoding='utf8')
    (audio/'event-variants.json').write_text(json.dumps(configs,ensure_ascii=False,indent=2),encoding='utf8')
    matched=sum(bool(s['events']) for c in clips for s in c['sources'])
    summary=f'{len(seen):,} 条归档路径，按原始字节去重为 {len(clips):,} 段，{matched:,} 条路径匹配到事件，{sum(bool(c.get("error")) for c in clips)} 段解码失败。'
    lines=['# 社区声音风格参考','',
        '用此表查模组录音和声音事件。创作与修改从[目标表现](../sound-design.md)出发，另查[游戏、影视及录音素材](../sound-sources.md)，交付前做[分项听评](../sound-review.md)。', '',summary,'',
        '本机研究仓库的 `research/community-cache/audio/index.html` 可离线试听。原件只留本机；生成时参考时长、包络和频带分布，使用独立声源，不直接复制录音。音频许可须与代码许可分开核对。', '',
        '同目录 `analysis.json` 记录测量定义，`library.json` 可按 hash、项目、提交和事件精查。`event-variants.json` 以提交号和事件 ID 保存命中事件的完整候选配置，含间接事件引用；同一提交可能有多套资源包，未模拟加载优先级。测量对象为原始录音；核对引擎混音时还要查事件权重、音量、音高、距离衰减和播放代码。', '',
        '按资源路径和事件名推测用途，试听时再确认。下表按项目和用途列出录音去重后的中位数，可能跨版本；同一录音在不同项目中分别计入。低、中、高频按信号能量占比统计，单频带达到 55% 记为占优。频谱重心按功率加权，RMS 以 dBFS 计；基频和 LUFS 响度需另测。起音以 25 和 150 ms 分档。', '',
        '按场景选多个参考，先对齐触发、持续及结束时点，再比较相对音量和频谱。循环声检查首尾断点；重复触发检查音量叠加；同步动画时区分本地关键帧与服务端事件，避免两端重复发声。', '',
        '|项目|用途|段数|时长 s|起音 ms|频谱重心 Hz|低 / 中 / 高能量中位数|代表录音（可在页面搜索文件名）|',
        '|---|---|---:|---:|---:|---:|---|---|']
    for (project,category),items in sorted(groups.items()):
        stats=[median(c[k] for c in items) for k in ('duration','attack_ms','centroid_hz','low','mid','high')]
        length,attack,center,*bands=stats
        typical=min(items,key=lambda c:sum(abs(c[k]-v)/max(v,1) for k,v in zip(('duration','attack_ms','centroid_hz'),stats)))
        file=next(s['path'] for s in typical['sources'] if s['id']==project).split('/')[-1]
        lines.append(f'|{project}|{category}|{len(items)}|{length:.2f}|{attack:.0f}|{center:.0f}|'+ ' / '.join(f'{b:.0%}' for b in bands)+f'|`{file}`|')
    (docs/'audio.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    print(summary,Counter(c['category'] for c in clips))


if __name__=='__main__':
    publish()
