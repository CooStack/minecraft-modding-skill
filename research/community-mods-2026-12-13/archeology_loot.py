"""按快照关联 Better Archeology 的模板方块实体、模板池和处理器规则。"""
from collections import Counter, defaultdict
import json
import zipfile

from gecko_usage import cache, catalog, heads, here, verified_archive
from media_nbt import unpack


def rules(processor, limits=()):
    if 'delegate' in processor:
        yield from rules(processor['delegate'], (*limits, processor.get('limit', '未列')))
    for rule in processor.get('rules', []):
        table = rule.get('block_entity_modifier', {}).get('loot_table')
        if table:
            yield table, rule['input_predicate'], limits


def nested_tables(node, path=''):
    if isinstance(node, list):
        for index, item in enumerate(node):
            yield from nested_tables(item, f'{path}[{index}]')
    elif isinstance(node, dict):
        if node.get('type') == 'minecraft:loot_table' and isinstance(node.get('value'), str):
            yield node['value'], path
        for key, item in node.items():
            yield from nested_tables(item, f'{path}.{key}' if path else key)


def section(row):
    root = 'common/src/main/resources/data/betterarcheology/'
    base = f"{row['repo']}/blob/{row['sha']}/{root}"
    prefix = 'betterarcheology:archeology/'
    tables, pools, templates, processors = {}, defaultdict(list), {}, {}
    stored, writes = defaultdict(list), defaultdict(list)
    incomplete = {}
    with zipfile.ZipFile(verified_archive(cache, row)) as archive:
        for entry in archive.infolist():
            path = entry.filename.partition('/')[2]
            if entry.is_dir() or not path.startswith(root):
                continue
            path = path.removeprefix(root)
            if path.startswith('structure/') and path.endswith('.nbt'):
                *_, obj, issue = unpack(archive.read(entry))
                if issue or not isinstance(obj, dict) or 'blocks' not in obj:
                    raise ValueError((path, issue))
                palette = (obj.get('palettes') or [obj.get('palette', [])])[0]
                name = path[len('structure/'):-4]
                counts = templates[name] = Counter()
                missing_states = 0
                for block in obj['blocks']:
                    idx = block.get('state')
                    state = palette[idx] if isinstance(idx, int) and 0 <= idx < len(palette) else {}
                    kind = state.get('Name') or state.get('name') or state.get('id')
                    if not kind:
                        missing_states += 1
                        tile = block.get('nbt', {}).get('id')
                        kind = f'状态未知，方块实体 ID：{tile}' if tile else '未知方块'
                    counts[kind] += 1
                    table = block.get('nbt', {}).get('LootTable', '')
                    if table.startswith(prefix):
                        pos = ','.join(map(str, block['pos']))
                        stored[table].append(f'[{name}]({base}{path}) `{kind}` ({pos})')
                if not palette or missing_states:
                    incomplete[name] = (f'`{name}`：调色板条目 {len(palette)}，方块记录 {len(obj["blocks"])}，'
                                        f'其中缺少 state 字段 {sum("state" not in b for b in obj["blocks"])} 条，'
                                        f'无法还原状态 {missing_states} 条。')
            elif path.startswith('loot_table/archeology/') and path.endswith('.json'):
                tables[prefix + path[len('loot_table/archeology/'):-5]] = (path, json.loads(archive.read(entry)))
            elif path.startswith('worldgen/processor_list/') and path.endswith('.json'):
                processors[path[len('worldgen/processor_list/'):-5]] = json.loads(archive.read(entry))['processors']
            elif path.startswith('worldgen/template_pool/') and path.endswith('.json'):
                for item in json.loads(archive.read(entry))['elements']:
                    e = item['element']
                    proc = e.get('processors')
                    if isinstance(proc, str) and proc.startswith('betterarcheology:'):
                        pools[proc.split(':', 1)[1]].append((path, e['location'].split(':', 1)[-1]))

    for name, group in sorted(processors.items()):
        for processor in group:
            for table, predicate, limits in rules(processor):
                if not table.startswith(prefix):
                    continue
                kind = predicate.get('block')
                detail = f"[{name}]({base}worldgen/processor_list/{name}.json) `{kind}`"
                if 'probability' in predicate:
                    detail += f"，匹配率 {predicate['probability']}"
                if limits:
                    detail += '，上限 ' + '/'.join(map(str, limits))
                refs = []
                for path, template in sorted(pools[name]):
                    count = templates[template][kind] if kind and template not in incomplete else '无法计数'
                    refs.append(f"[{path.split('template_pool/')[1][:-5]}]({base}{path}) → {template}（{count}）")
                writes[table].append(detail + '：' + ('；'.join(refs) or '未见池元素直接指定'))
    parents = defaultdict(list)
    for parent, (path, data) in sorted(tables.items()):
        for child, field in nested_tables(data):
            if child.startswith(prefix):
                parents[child].append((parent, field))
    direct = stored.keys() | writes.keys()
    unknown = (direct | parents.keys()) - tables.keys()
    if unknown:
        raise ValueError(unknown)
    reachable = direct.copy()
    while True:
        new = {child for child, edges in parents.items() if child not in reachable
               and any(parent in reachable for parent, _ in edges)}
        if not new:
            break
        reachable.update(new)
    unresolved = tables.keys() - reachable
    summary = (f'{len(templates)} 份模板中有 {sum(map(len, stored.values()))} 个方块保存本目录的战利品表，涉及 {len(stored)} 张表。'
               f'{len(processors)} 个处理器列表内找到 {sum(map(len, writes.values()))} 条写表规则，涉及 {len(writes)} 张表。'
               f'两者重合 {len(stored.keys() & writes.keys())} 张。目录内 {sum(map(len, parents.values()))} 处转引，'
               f'从上述直接来源再追到 {len(reachable - direct)} 张子表。余下 {len(unresolved)} 张未追到入口。')
    if incomplete:
        summary += ' ' + ' '.join(incomplete.values())
    print(row['mc'], summary, sorted(unresolved))
    out = [f"## {row['mc']} · {row['sha'][:12]}", '', summary, '',
           '|战利品表|声明类型|模板中已有的方块和坐标|处理器与模板池 → 模板（输入方块数）|本目录内引用它的父表与 JSON 路径|', '|---|---|---|---|---|']
    for table, (path, data) in sorted(tables.items()):
        sources = '<br>'.join(sorted(stored[table])) or '未见'
        changes = '<br>'.join(writes[table]) or '未见'
        via = '<br>'.join(f'[{parent.removeprefix(prefix)}]({base}{tables[parent][0]}) `{field}`' for parent, field in parents[table]) or '未见'
        if table in unresolved:
            via += '<br>**未追到入口**'
        out.append(f"|[{table.removeprefix(prefix)}]({base}{path})|{data.get('type', '未声明')}|{sources}|{changes}|{via}|")
    return out


def main():
    text = ['# Better Archeology：奖励表从哪里写入？', '',
            '回到[考古系统专题](better-archeology.md)。按完整表名查两版数据，每个链接都固定到该行所属快照。head 为本次锁定的 26.3 源码。', '',
            '第三列读取结构原件 `blocks[].nbt.LootTable`，坐标为模板局部 X、Y、Z。第四列递归检查 `delegate`，反查池元素的 `processors` 和 `location`，括号内是原模板第一套调色板中匹配输入方块 ID 的数量，不是处理后奖励数。池权重、前置替换、朝向、随机判定与上限都可能影响实际结果。', '',
            '第五列只跟踪同目录 `minecraft:loot_table` 条目的字符串 `value`，数组下标从 0 开始。由预存表和写表规则出发逐层追踪；孤立的父表即使引用了子表，也不能证明两者会在世界中出现。未展开实体物品、运行代码、外部数据包或内嵌处理器列表。处理器有声明也不保证实际命中。', '',
            '## 怎样读间接引用', '',
            '- `loot_catacombs_generic` 被战斗、普通、黄金和图书馆四张地下墓穴箱表调用；`loot_catacombs_equipment` 被战斗和普通箱表调用。查掉落时先核对父表所在房间，再按第五列检查父池的抽取次数和条件，不能仅看子表的物品权重。',
            '- `sword_loot` 有明确的父表 `chest_loot_prototype`，但后者没有追到模板或处理器入口。这与完全没找到父表的情形不同。',
            '- `chest_radiance_totem` 和 `sussand_underwater` 也未追到入口。水下模板池里出现的 `betterarcheology:sussand_underwater` 是处理器名，不是 `betterarcheology:archeology/sussand_underwater` 这张表。',
            '- `light_temple/side_room_4` 在两份解析结果中都没有调色板。局部位置 `(1,1,4)` 的方块实体记录明确保存了 `minecraft:chest` 和 `chest_light_temple_book`；不能用这条记录反推出整个模板的方块状态，也不能据此判定游戏一定接受该模板。']
    for row in [*heads(cache), *catalog()]:
        if row['id'] == 'better-archeology' and 'warning' not in row:
            text.extend(['', *section(row)])
    target = here.parents[1] / 'references/community/mainline/better-archeology-loot.md'
    target.write_text('\n'.join(text) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
