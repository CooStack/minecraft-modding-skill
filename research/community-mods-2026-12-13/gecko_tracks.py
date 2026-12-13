"""从官方快照配对控制器、动画片段、几何骨骼与贴图。"""
from collections import Counter, defaultdict
import json
from pathlib import PurePosixPath
import re
from urllib.parse import quote
import zipfile

from gecko_usage import cache, heads, catalog, verified_archive
from handbook import community


def controller(model, current):
    # 职业实体的 worker 与同名无后缀怪物使用不同的宿主。
    for name in ('foliot', 'djinni', 'afrit', 'marid'):
        if model.startswith(name + '_'):
            return name.title() + 'Entity'
    return {
        'afrit': 'AfritUnboundEntity' if current else 'AfritWildEntity',
        'marid': 'MaridUnboundEntity', 'dimensional_matrix': 'StorageControllerBlockEntity',
        'demonic_husband': 'DemonicHusband', 'demonic_wife': 'DemonicWife',
        'familiar_devil': 'DevilFamiliarEntity', 'wondering_trader': 'WonderingTraderEntity',
        'distiller': 'DistillerAnimationBehaviour', 'calcination_oven': 'CalcinationAnimationBehaviour',
        'logistics_nexus': 'LogisticsNexusBlockEntity',
        'incubator_vessel': None, 'sal_ammoniac_tank': None, 'sal_ammoniac_accumulator': None,
    }[model]


def channels(clip, names):
    counts = Counter()
    styles = set()
    rows = []
    for bone, tracks in clip['bones'].items():
        if bone not in names:
            raise ValueError('动画骨骼不在几何中 ' + bone)
        parts = []
        for track, value in tracks.items():
            tag = {'rotation': '旋', 'position': '移', 'scale': '缩'}[track]
            counts['tracks'] += 1
            if isinstance(value, dict) and 'vector' not in value:
                times = sorted(map(float, value))
                counts['samples'] += len(times)
                span = f'{times[0]:g}' if len(times) == 1 else f'{times[0]:g}–{times[-1]:g}'
                parts.append(f'{tag}{len(times)}@{span}')
                points = value.values()
            else:
                counts['direct'] += 1
                parts.append(tag + '直')
                points = [value]
            styles.update(v['easing'] for v in points if isinstance(v, dict) and 'easing' in v)
        rows.append(f'`{bone}` ' + ' '.join(parts))
    for name in ('particle_effects', 'sound_effects', 'timeline'):
        counts['events'] += len(clip.get(name, {}))
    return '<br>'.join(rows), '、'.join(sorted(styles)) or '—', counts


def scan(row):
    base = row['repo'] + '/blob/' + row['sha'] + '/'
    current = row['mc'] == 'head'
    project = row['id']
    logo = f"{project} · {row['mc']} · {row['sha'][:10]}"
    resources = f'src/main/resources/assets/{project}/'
    stats = Counter()
    geometry, clips, gaps = [], [], []
    records = {}
    with zipfile.ZipFile(verified_archive(cache, row)) as archive:
        paths = {f.partition('/')[2]: f for f in archive.namelist()}

        def link(label, path, line=None):
            if path not in paths:
                raise ValueError(path)
            return f'[{label}]({base}{quote(path)}' + (f'#L{line}' if line else '') + ')'

        def read(path):
            return archive.read(paths[path]).decode('utf-8-sig')

        def inventory(ending):
            files = [p for p in paths if p.endswith(ending)]
            lookup = {PurePosixPath(p).name.removesuffix(ending): p for p in files}
            if len(files) != len(lookup) or any(not p.startswith(resources) for p in files):
                raise ValueError('先消除文件名歧义 ' + logo)
            return lookup

        models, animations = inventory('.geo.json'), inventory('.animation.json')
        if animations.keys() - models.keys():
            raise ValueError('动画缺少同名模型 ' + logo)
        stats.update(models=len(models), files=len(animations))
        for model, path in sorted(models.items()):
            geo, = json.loads(read(path))['minecraft:geometry']
            bones = geo['bones']
            parents = {b['name']: b.get('parent') for b in bones}
            if len(parents) != len(bones):
                raise ValueError('重名骨骼 ' + model)
            for child in parents:
                chain = set()
                while child is not None:
                    if child in chain:
                        raise ValueError('父链循环 ' + model)
                    chain.add(child)
                    child = parents[child]
            direct = defaultdict(list)
            entry = controller(model, current)
            source = '见 Theurgy 的空注册组'
            if entry:
                java, = [p for p in paths if p.endswith('/' + entry + '.java')]
                text = read(java)
                for i, line in enumerate(text.splitlines(), 1):
                    for mode, key in re.findall(r'\.(thenPlay|thenLoop)\("([^"]+)"\)', line):
                        direct[key].append(link(f'{mode} {i}', java, i))
                source = link(entry, java)
            texture = 'block/' if project == 'theurgy' or model == 'dimensional_matrix' else 'entity/'
            tails = ['_gold', '_iron', '_bronze'] if model == 'incubator_vessel' else ['']
            textures = [link(t[1:] or 'PNG', resources + 'textures/' + texture + model + t + '.png') for t in tails]
            stats['textures'] += len(textures)
            anim = animations.get(model)
            raw = read(anim) if anim else ''
            data = json.loads(raw)['animations'] if raw else {}
            geometry.append('|' + '|'.join([link(model, path), source, '、'.join(textures),
                            str(len(bones)), str(sum(len(b.get('cubes', [])) for b in bones)),
                            link(str(len(data)) + ' 段', anim) if anim else '无同名文件']) + '|')
            for key in sorted(direct.keys() - data.keys()):
                gaps.append(f'|{model}|`{key}`|{", ".join(direct[key])}|{link("核对文件", anim)}|')
                stats['missing'] += 1
            for key, clip in data.items():
                records[model, key] = clip
                found = re.search(r'"' + re.escape(key) + r'"\s*:', raw)
                number = 1 + raw.count('\n', 0, found.start())
                targets, styles, counts = channels(clip, parents)
                stats.update(counts)
                stats['clips'] += 1
                stats['requested' if key in direct else 'unused'] += 1
                calls = '、'.join(direct.get(key, [])) or '未见直接请求'
                loop = str(clip.get('loop', '未写')).lower()
                clips.append('|' + '|'.join([model, link(key, anim, number), calls,
                            str(clip.get('animation_length', '未写')), loop, targets, styles]) + '|')
    section = ['## ' + logo, '', '|模型|控制器所在类|贴图|骨骼|立方体|动画文件|', '|---|---|---|---|---|---|', *geometry, '']
    if gaps:
        section += ['### 代码有请求，文件缺键', '', '|资源|键|调用行|动画|', '|---|---|---|---|', *gaps, '']
    section += ['### 逐段查骨骼与时间点', '', '|模型|内部键|Java 请求|长度（秒）|loop 原值|骨骼与轨道|显式 easing|', '|---|---|---|---|---|---|---|', *clips, '']
    return stats, section, records


def compare(versions):
    rename = {'right_arm':'arm_right', 'left_arm':'arm_left', 'LARM':'arm_left', 'RARM':'arm_right'}
    result = ['## 两个快照之间发生了什么变化', '',
              '比较同模型下的同名片段，先比较解析后的 JSON，再只替换手臂骨骼名重查全部通道和片段属性。忽略空白与对象属性排列。模型枢轴、纹理、渲染器和实际播放顺序需另查。', '',
              '|模组|内容一致|仅改骨骼名|其余变化|新增|移除|', '|---|---|---|---|---|---|']
    details = []
    for project in ('occultism', 'theurgy'):
        old = versions[project, '1.21.1']
        new = versions[project, 'head']
        same = 0
        renamed, changed = [], []
        for pair in sorted(old.keys() & new.keys()):
            before, after = old[pair], new[pair]
            if before == after:
                same += 1
                continue
            bones = {rename.get(k, k): v for k, v in before['bones'].items()}
            if len(bones) == len(before['bones']) and dict(before, bones=bones) == after:
                renamed.append(pair)
            else:
                changed.append(pair)

        def listing(items):
            grouped = defaultdict(list)
            for model, key in sorted(items):
                grouped[model].append(key)
            return '，'.join(f'`{model}` 的 ' + '、'.join(keys) for model, keys in grouped.items()) or '—'

        result.append(f'|{project}|{same}|{len(renamed)}|{listing(changed)}|{listing(new.keys()-old.keys())}|{listing(old.keys()-new.keys())}|')
        if renamed:
            details.append(f'- {project} 仅改手臂名的片段包括 {listing(renamed)}。')
    return result + ['', *details, '- `demonic_wife` 的 `right_arm`、`left_arm` 改为 `arm_right`、`arm_left`。另外三套将 `RARM`、`LARM` 改为相同的新名字。替换动画文件时一并检查几何与附着层。', '']


def main():
    total = Counter()
    sections = []
    versions = {}
    for row in [*heads(cache), *catalog()]:
        if row['id'] not in ('occultism', 'theurgy') or 'warning' in row:
            continue
        counts, body, records = scan(row)
        versions[row['id'], row['mc']] = records
        print(row['id'], row['mc'], counts)
        total.update(counts)
        sections.extend(body)
    intro = ['# 从控制器请求查到模型骨骼与动画轨道', '',
             '按 [Occultism 的职业和动作优先级](occultism.md)与 [Theurgy 的开停状态](theurgy.md)选定宿主，再在本页搜索模型名或内部键。每个模型链接到几何原件，片段名和请求链接分别定位动画文件和 Java 调用行。', '',
             f'两模组各取默认分支与 1.21.1 快照，按提交分别计数。共 {total["models"]} 份模型、{total["textures"]} 份基础贴图路径和 {total["files"]} 份动画文件。{total["clips"]} 个片段中，{total["requested"]} 个在对应类中找到直接请求，{total["unused"]} 个未见直接请求。另有 {total["missing"]} 组模型与请求键在对应文件中缺失。同一谓词用于不同职业时分别核查。', '',
             '## 怎样读表', '',
             '- `旋`、`移`、`缩` 分别指 rotation、position、scale。`旋3@0–1` 表示旋转通道明确列了三个时间点，首末时刻分别为 0 秒和 1 秒。`移直` 表示直接给出位移值或向量，可能包含表达式。',
             f'- 按片段与骨骼共核对 {total["tracks"]} 条通道，其中 {total["direct"]} 条直接给值，其他通道累计 {total["samples"]} 个时间点。同一时刻在不同通道分别计数。全部目标骨骼在配对几何里同名存在，父链可追到根。',
             f'- `loop` 和长度保留文件声明。遇到 `thenLoop`，还需按实际依赖版本检查播放模式。粒子、声音和时间线合计有 {total["events"]} 个事件时刻。维度矩阵虽声明 `particle_effects`，其对象为空。',
             '- 代码列只统计选定类中以字面量调用 `thenPlay` 和 `thenLoop` 的位置，包含同一片段在多个分支的调用。控制器能否经过该分支、资源包覆盖、其他兼容代码和最终画面需要独立判断。', '',
             '## 三条复查路径', '',
             '1. 搜索 `wondering_trader`，旧版只有 walk。默认分支补上 idle 和 attack 后，可继续追踪两个外观子树的骨骼选择。',
             '2. 搜索 `djinni_worker`，把 `attack` 的 `hold_on_last_frame` 与调用行的 `thenLoop` 一起读。再查 `djinni_gambler`，相同控制器在这份职业文件里找不到 attack。',
             '3. 搜索 `animation.calcination_oven.place` 对比两代控制器，再查 `logistics_nexus`。后者有 center 片段，方块实体的控制器注册为空。', '']
    (community / 'geckolib/tracks.md').write_text('\n'.join(intro + compare(versions) + sections), encoding='utf8')
    print('合计', total)


if __name__ == '__main__':
    main()
