"""从已校验的 Moog's 数据包生成结构和模板池反查表，不执行上游代码。"""
import json
import zipfile
from collections import Counter

from gecko_usage import cache, catalog, heads, here, verified_archive


def main():
    rows = [r for r in [*heads(cache), *catalog()] if r['id'] == 'moogs-voyager-structures']
    row = next(r for r in rows if r['mc'] == 'head')
    root = 'src/main/resources/data/mvs/'
    base = f"{row['repo']}/blob/{row['sha']}/{root}"
    with zipfile.ZipFile(verified_archive(cache, row)) as archive:
        paths = {entry.filename.partition('/')[2].removeprefix(root): entry
                 for entry in archive.infolist() if entry.filename.partition('/')[2].startswith(root)}

        def read_group(folder):
            return {'mvs:' + p.removeprefix(folder).removesuffix('.json'): json.loads(archive.read(entry))
                    for p, entry in paths.items() if p.startswith(folder) and p.endswith('.json')}

        sets = read_group('worldgen/structure_set/')
        structures = read_group('worldgen/structure/')
        pools = read_group('worldgen/template_pool/')
        processors = read_group('worldgen/processor_list/')
        biomes = read_group('tags/worldgen/biome/')

    missing = set()
    targets = set()

    def link(folder, key, ext='json'):
        if not isinstance(key, str) or not key.removeprefix('#').startswith('mvs:'):
            return f'`{key}`'
        name = key.split(':', 1)[1]
        path = f'{folder}/{name}.{ext}'
        if path not in paths:
            missing.add(path)
            return f'`{key}`（未找到）'
        targets.add(path)
        return f'[{name}]({base}{path})'

    routes = []
    for key, group in sorted(sets.items()):
        placement = group['placement']
        for member in group['structures']:
            name = member['structure']
            data = structures.get(name, {})
            biome = data.get('biomes', [])
            tags = '、'.join(link('tags/worldgen/biome', item) for item in (biome if isinstance(biome, list) else [biome]))
            settings = ' / '.join(str(placement.get(k, '未列')) for k in ('spacing', 'separation', 'min_distance_from_world_origin'))
            routes.append(f"|{link('worldgen/structure_set', key)}|{settings}|{link('worldgen/structure', name)} × {member['weight']}|{tags}|{link('worldgen/template_pool', data.get('start_pool', '未列'))}|{data.get('size', '未列')}|")

    elements = []
    ranges = Counter()
    types = Counter()
    for key, pool in sorted(pools.items()):
        for item in pool['elements']:
            e = item['element']
            types[e['element_type']] += 1
            variants = e.get('locations', {})
            ranges.update(variants.keys())
            choices = '<br>'.join(f"{version} → {link('structure', path, 'nbt')}" for version, path in variants.items())
            elements.append(f"|{link('worldgen/template_pool', key)}|{item['weight']} / {e.get('projection', '未列')}|{link('structure', e.get('location', '未列'), 'nbt')}|{choices or '未列'}|{link('worldgen/processor_list', e.get('processors', '未列'))}|")

    labels = '、'.join(r['mc'] for r in rows if r['sha'] == row['sha'])
    text = ["# Moog’s Voyager Structures：从生成候选追到实际模板", '',
            f"[官方数据目录]({row['repo']}/tree/{row['sha']}/{root}) · `{row['sha']}`。{labels} 指向同一个提交，只统计一次。按目录严格分开注册项和标签，不将地图用的结构标签计作结构定义。", '',
            f'本提交包含 {len(sets)} 个结构集、{len(structures)} 个结构定义、{len(biomes)} 个本地群系标签、{len(pools)} 个模板池和 {len(processors)} 个处理器列表。下表展开为 {len(routes)} 条结构集成员和 {len(elements)} 个池元素，链接到 {len(targets)} 个不同的本地目标。未找到的本地引用：{len(missing)}。', '',
            '## 生成失败时从哪里查', '',
            '1. 先查结构集。`acacia_tree` 与 `acacia_log_pile` 都用 `moogs_structures:advanced_random_spread`，前者 spacing/separation 是 18/13，后者为 26/16。二者的原点距离字段都是 150，盐值不同。结构权重只在各自集合中有意义，不能据此推出世界中的生成概率。',
            '2. 再查结构的 `biomes` 和 `start_pool`。`is_beach` 包含 `#minecraft:is_beach` 与可选的 `#c:is_beach`；后者带 `required:false`。`is_birch_forest` 则直接列出两种原版群系并接受可选的公共标签。不要把可选标签缺失等同于整个标签为空。',
            '3. 用起始池的资源 ID 跳到第二张表。`cartographer_tower/temp` 与 `cartographer_tower/top` 的 JSON 内部 `name` 都是 `top`，文件路径和实际模板却不同。前者指向塔基，按 1.21–1.21.8 与 1.21.9–26.3 分流；后者的塔顶使用 1.21–26.3 同一份模板。池的 `fallback: minecraft:empty`、单个元素的 `location` 和 `locations` 是三件事。没有 26.4 区间不能直接推论 26.4 必然失败，也不能证明会自动回退；需要对应版本的外部 `moogs_structures` 解码与选择逻辑。',
            f"4. 模板位置正确但方块不对时，再查处理器。{link('worldgen/processor_list', 'blue_to_water')} 用始终成立的位置条件，把匹配的蓝色混凝土换成水；{link('worldgen/processor_list', 'cathedral')} 对不同标记使用不同输出，红石块转石头的匹配概率是 0.9。该值不是建筑生成率。", '',
            '## 结构集与起始池', '', '距离列顺序：`spacing / separation / min_distance_from_world_origin`。最后一列是原始 `size`，不是模板方块尺寸。所有未加命名空间的链接都在 `mvs` 下。', '',
            '|结构集|距离字段|结构 × 权重|群系条件|起始池|size|', '|---|---|---|---|---|---:|', *routes, '',
            '## 模板池与 NBT', '', '元素类型：' + '；'.join(f'`{k}` × {v}' for k, v in types.items()) + '。版本区间按声明次数统计：' + '；'.join(f'`{k}` × {v}' for k, v in ranges.items()) + '。', '',
            '每行是一个池元素，点击池名查原始类型和 fallback。这里只核验直接引用，未沿 NBT 内拼图方块推演可达性，也不把外部命名空间当成缺失文件。', '',
            '|池|权重 / 投影|location|locations 的区间与模板|处理器|', '|---|---|---|---|---|', *elements, '',
            '## 待复查的本地路径', '', *([f'- `{p}`' for p in sorted(missing)] or ['本表中所有直接引用的 `mvs:` 路径均存在。'])]
    output = here.parents[1] / 'references/community/mainline/moogs.md'
    output.write_text('\n'.join(text) + '\n', encoding='utf8')
    print(text[4], types, ranges, sorted(missing))


if __name__ == '__main__':
    main()
