"""读取 Farmer's Delight 官方锁定归档，生成加工配方反查表。"""
from collections import Counter
import json
import zipfile

from gecko_usage import cache, heads, here, verified_archive


def display(value):
    if isinstance(value, list):
        return ' 或 '.join(map(display, value))
    if isinstance(value, dict):
        if set(value) == {'tag'}:
            return '`#' + value['tag'] + '`'
        if set(value) == {'item'} and isinstance(value['item'], str):
            return display(value['item'])
        if 'id' in value and set(value) <= {'id', 'count'}:
            return display(value['id']) + ' × ' + str(value.get('count', 1))
        value = json.dumps(value, ensure_ascii=False, separators=(',', ':'))
    return '`' + str(value).replace('|', '&#124;') + '`'


def main():
    row = next(r for r in heads(cache) if r['id'] == 'farmers-delight')
    base = f"{row['repo']}/blob/{row['sha']}/"
    cooking, cutting = [], []
    results = Counter()
    with zipfile.ZipFile(verified_archive(cache, row)) as archive:
        for file in sorted(archive.namelist()):
            path = file.partition('/')[2]
            _, sep, name = path.partition('/data/farmersdelight/recipe/')
            if not sep or not name.endswith('.json'):
                continue
            data = json.loads(archive.read(file))
            if data.get('type') not in ('farmersdelight:cooking', 'farmersdelight:cutting'):
                continue
            link = f'[{name[:-5]}]({base}{path})'
            inputs = ' + '.join(map(display, data['ingredients']))
            conditions = '、'.join(map(display, data.get('neoforge:conditions', []))) or '未列'
            if data['type'] == 'farmersdelight:cooking':
                container = display(data['container']) if 'container' in data else '查成品余物'
                cooking.append(f"|{link}|{inputs}|{display(data['result'])}|{container}|{data.get('cookingtime', 200)} / {data.get('experience', 0)}|{conditions}|")
            else:
                results[len(data['result'])] += 1
                output = '<br>'.join(f"{display(e['item'])}，每件 {e.get('chance', 1)}" for e in data['result'])
                sound = display(data['sound']) if 'sound' in data else '按工具与材料'
                cutting.append(f"|{link}|{inputs}|{display(data['tool'])}|{output}|{sound}|{conditions}|")
    header = ['# Farmer’s Delight：烹饪与切制配方反查表', '',
              f"官方 `head` 固定提交 `{row['sha']}`。点击配方名查原始 JSON。回到[加工专题](farmers-delight.md)查槽位、热源、余物、经验和时运算法。", '',
              '原料间的 + 表示不同输入项，# 表示标签，工具的备选条件用“或”分隔。复杂对象保留 JSON；条件列保留原始加载条件数组，按完整列表检查。概率是未加时运的阈值，同一结果栈中的每件物品独立判定。此表不合并数据包覆盖或其他模组的加工器。', '',
              f'## 烹饪锅 · {len(cooking)} 份', '', '缺省时间和经验按该提交的解码器补为 200 tick 和 0。未写容器时，取输出物的合成余物作为容器；余物也为空时才无需容器。', '',
              '|配方|输入|输出|容器|tick / 经验|加载条件|', '|---|---|---|---|---|---|']
    middle = ['', f'## 砧板 · {len(cutting)} 份', '', '结果项数分布：' + '；'.join(f'{k} 项 {v} 份' for k, v in sorted(results.items())) + '。', '',
              '|配方|材料|工具|结果与基础阈值|音效|加载条件|', '|---|---|---|---|---|---|']
    target = here.parents[1] / 'references/community/mainline/farmers-delight-recipes.md'
    target.write_text('\n'.join(header + cooking + middle + cutting) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
