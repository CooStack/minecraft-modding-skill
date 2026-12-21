"""比较同题 A/B 的逐次用量、费用与交付质量。输入模板见 references/mod-cost.md。"""
import argparse
import json
from pathlib import Path
from statistics import median
import sys


STAGES = '设计 检索 建模 动画 代码 构建 验证'.split()
USAGE = 'input cached output tool_chars compactions retries ms fee'.split()
QUALITY = 'installed flicker clipping recognized trials stuck client server missed known'.split()


def records(rows, label):
    if not isinstance(rows, list):
        raise ValueError(f'{label} 应为数组')
    seen = set()
    for index, row in enumerate(rows):
        if not isinstance(row, dict) or not isinstance(row.get('id'), str) or not row['id'].strip():
            raise ValueError(f'{label}[{index}] 应为包含非空字符串 id 的对象')
        if row['id'] in seen:
            raise ValueError(f'{label} 重复 id {row["id"]}')
        seen.add(row['id'])
        yield row


def counts(row, fields):
    result = {key: row.get(key) for key in fields}
    for key, value in result.items():
        if value is not None and (type(value) is not int or value < 0):
            raise ValueError(f'{row["id"]} 的 {key} 应为非负整数或 null')
    return result


def ratio(row, part, total):
    if row[part] is None or row[total] is None:
        return None
    if row[part] > row[total]:
        raise ValueError(f'{part}={row[part]} 超过 {total}={row[total]}')
    return row[part] / row[total] if row[total] else None


def summarize(run):
    if run.get('group') not in ('A', 'B'):
        raise ValueError(f'{run["id"]} 的 group 应为 A 或 B')
    for field in ('protocol', 'billing', 'skills'):
        value = run.get(field)
        if value is not None and (not isinstance(value, str) or not value.strip()):
            raise ValueError(f'{run["id"]} 的 {field} 应为非空文本或 null')
    calls = []
    for call in records([] if run.get('calls') is None else run['calls'], f'{run["id"]}.calls'):
        stage, agent = call.get('stage'), call.get('agent')
        if stage is not None and stage not in STAGES:
            raise ValueError(f'{call["id"]}.stage 可填 {"、".join(STAGES)} 或 null')
        if agent is not None and (not isinstance(agent, str) or not agent.strip()):
            raise ValueError(f'{call["id"]} 的 agent 应为非空文本或 null')
        row = counts(call, USAGE)
        if row['retries'] not in (0, 1, None):
            raise ValueError(f'{call["id"]} 的 retries 应为 0、1 或 null')
        if None not in (row['cached'], row['input']) and row['cached'] > row['input']:
            raise ValueError(f'{call["id"]} 的 cached={row["cached"]} 超过 input={row["input"]}')
        tokens = None if None in (row['input'], row['output']) else row['input'] + row['output']
        calls.append(dict(row, id=call['id'], stage=stage, agent=agent, tokens=tokens,
                          subcalls=None if agent is None else int(agent != 'main')))

    complete = run.get('complete')
    if complete is not None and type(complete) is not bool:
        raise ValueError(f'{run["id"]}.complete 应为 true、false 或 null')
    assigned = all(call['stage'] for call in calls)

    def totals(rows, covered):
        return {key: sum(row[key] for row in rows) if covered and all(row[key] is not None for row in rows)
                else None for key in [*USAGE, 'tokens', 'subcalls']}

    covered = bool(complete and calls)
    metrics = totals(calls, covered)
    metrics.update(counts(run, ['wall_ms', 'reworks', *QUALITY]))
    for field in ('installed', 'client', 'server'):
        if metrics[field] not in (0, 1, None):
            raise ValueError(f'{run["id"]}.{field} 应为 0、1 或 null')
    metrics['miss_rate'] = ratio(metrics, 'missed', 'known')
    metrics['recognition'] = ratio(metrics, 'recognized', 'trials')
    stages = {stage: totals([c for c in calls if c['stage'] == stage], covered and assigned)
              for stage in STAGES}
    return {key: run.get(key) for key in ('id', 'group', 'protocol', 'billing', 'skills', 'complete')} | {
        'metrics': metrics, 'stages': stages, 'calls': calls}


def distribution(values):
    if not values or None in values:
        return None
    return [median(values), min(values), max(values)]


def compare(rows):
    runs = [summarize(run) for run in records(rows, '运行')]
    if not runs:
        raise ValueError('至少需要一次运行')
    groups = {g: [r for r in runs if r['group'] == g] for g in 'AB'}
    problems = []
    if not all(groups.values()):
        problems.append('缺少对照组')
    if not runs[0]['protocol'] or any(r['protocol'] != runs[0]['protocol'] for r in runs):
        problems.append('各次运行需填写相同的实验条件 protocol 才能对照')
    matched = not problems
    billed = runs[0]['billing'] and all(r['billing'] == runs[0]['billing'] for r in runs)
    if not billed:
        problems.append('比较费用需统一计价口径 billing')
    if any(not r['skills'] for r in runs):
        problems.append('缺少 skills：填写每次运行实际加载的技能')
    if any(not r['complete'] or not r['calls'] for r in runs):
        problems.append('统计完整用量需填全 calls，核对后设 complete=true')
    if any(c['stage'] is None for r in runs for c in r['calls']):
        problems.append('按阶段排名需填写每次调用的 stage')

    def stats(key, stage=None):
        if key == 'fee' and not billed:
            return None
        result = {}
        for group, items in groups.items():
            values = [(r['stages'][stage] if stage else r['metrics'])[key] for r in items]
            result[group] = distribution(values)
        if not matched or None in result.values():
            return None
        result['delta'] = result['A'][0] - result['B'][0]
        return result

    summary = {key: stats(key) for key in runs[0]['metrics']}
    top = {}
    for key in ('tokens', 'fee'):
        stages = {stage: stats(key, stage) for stage in STAGES}
        if None in stages.values():
            top[key] = None
            continue
        ranked = sorted(stages, key=lambda stage: abs(stages[stage]['delta']), reverse=True)
        top[key] = [dict(stage=stage, **stages[stage]) for stage in ranked if stages[stage]['delta']][:3]
    return dict(runs=runs, summary=summary, top=top, warnings=problems)


def show(data):
    for message in data['warnings']:
        print('注意', message)
    for run in data['runs']:
        metrics = run['metrics']
        missing = [key for key, value in metrics.items() if value is None]
        print(run['group'], run['id'], run['billing'] or '计价缺失', run['skills'] or '技能缺失',
              *(f'{key}={value}' for key, value in metrics.items() if value is not None),
              '缺失=' + ','.join(missing) if missing else '')
    print('本组样本：中位数[最小值,最大值]，差值为 A−B')
    for key in ('tokens', 'fee', 'wall_ms', 'reworks', 'miss_rate', 'recognition'):
        row = data['summary'][key]
        if row:
            print(key, *(f'{g}={row[g][0]}[{row[g][1]},{row[g][2]}]' for g in 'AB'),
                  f'差={row["delta"]:+}')
    for key, top in data['top'].items():
        if not top:
            print(key, '排名缺数据' if top is None else '各阶段无差值')
            continue
        for item in top:
            print(key, item['stage'], f'{item["delta"]:+}')
            for group in 'AB':
                calls = [(c[key], r['id'], c['id']) for r in data['runs'] if r['group'] == group
                         for c in r['calls'] if c['stage'] == item['stage']]
                if calls:
                    print(' ', group, *(f'{run}/{call}={value}' for value, run, call in sorted(calls, reverse=True)[:3]),
                          '…' if len(calls) > 3 else '')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('runs', help='JSON 文件路径，顶层为运行记录数组，每条含唯一 id 和 group（A/B）；- 从标准输入读取')
    parser.add_argument('--json', action='store_true', help='保留逐次调用和各阶段明细')
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.runs == '-' else Path(args.runs).read_text(encoding='utf8')
        data = compare(json.loads(raw))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    else:
        show(data)


if __name__ == '__main__':
    main()
