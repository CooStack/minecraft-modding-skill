"""离线核对等速波的反制时序和双人场景。输入与边界见 references/encounter-review.md。"""
import argparse
from bisect import bisect_left, bisect_right
from ctypes import c_float
from decimal import Decimal
import json
from pathlib import Path
import sys


def number(value, name):
    if type(value) not in (int, float) or not 0 <= value <= 1000000:
        raise ValueError(f'{name} 需要 0 到 1000000 之间的有限数值')
    return Decimal(str(value))


def tick(value, name):
    if type(value) is not int or not 0 <= value <= 10000:
        raise ValueError(f'{name} 需要 0 到 10000 的整数')
    return value


def pair(values, name):
    if not isinstance(values, list) or len(values) != 2:
        raise ValueError(f'{name} 需要两个整数端点')
    start, end = (tick(v, name) for v in values)
    if start > end:
        raise ValueError(f'{name} 的起点不能晚于终点')
    return start, end


def timing(rule):
    release = tick(rule.get('release'), 'release')
    end = tick(rule.get('end'), 'end')
    speed = number(rule.get('speed'), 'speed')
    radius = number(rule.get('radius', 0), 'radius')
    if end < release or not speed:
        raise ValueError('末刻不得早于释放，速度须大于零')
    precision = rule.get('precision', 'decimal')
    if precision not in ('decimal', 'float_step'):
        raise ValueError('precision 仅支持 decimal 或 float_step')
    steps = range(end - release + 1)
    if precision == 'float_step':
        if 'fixed' in rule or radius:
            raise ValueError('float_step 仅用于从零开始的距离窗口')
        speed = c_float(float(speed)).value
        if not speed:
            raise ValueError('速度转换为单精度后为零')
        radii = [c_float(speed * t).value for t in steps]
    else:
        radii = [radius + speed * t for t in steps]
    if 'fixed' in rule:
        start, last = pair(rule['fixed'], 'fixed')
        hold = tick(rule.get('hold', 0), 'hold')
        advance = number(rule.get('advance', 0), 'advance')
        if last > end or 'lead' in rule or 'grace' in rule:
            raise ValueError('固定窗口不能越过末刻或混入距离窗口参数')

        def sample(distance):
            hit = release + max(hold, bisect_left(radii, distance - advance))
            return start, last, hit if hit <= end else None
    else:
        lead = number(rule.get('lead'), 'lead')
        grace = number(rule.get('grace'), 'grace')
        if 'hold' in rule or 'advance' in rule:
            raise ValueError('距离窗口在越过宽限距离后判定，不能混入固定窗口参数')

        def sample(distance):
            # 两个边界均可反制，严格越过后沿的第一刻才受击。
            if precision == 'float_step':
                # 保留先算实际间距再比较的舍入顺序；不能把阈值移到减号右边。
                position = float(distance)
                first = release + bisect_left(radii, -float(lead), key=lambda r: r - position)
                hit = release + bisect_right(radii, float(grace), key=lambda r: r - position)
            else:
                first = release + bisect_left(radii, distance - lead)
                hit = release + bisect_right(radii, distance + grace)
            if first >= hit:
                return None, None, hit if hit <= end else None
            return first, hit - 1, hit if hit <= end else None
    return sample


def attempts(rule, windows, inputs):
    ready = {}
    resolved = False
    log = []
    for time, player in inputs:
        start, last = windows[player]
        if time < ready.get(player, 0):
            result = 'cooldown'
        elif resolved:
            result = 'resolved'
        elif time > rule['end']:
            result = 'ended'
        elif rule['once'] and player in ready:
            result = 'spent'
        else:
            ready[player] = time + rule['cooldown']
            result = 'early' if time < start else 'late' if time > last else 'success'
            resolved = result == 'success'
        log.append([time, player, result])
    return log


def lifecycle():
    """示例约定为短时空场取消本招，保存阶段。快照中只存战斗数据，在线名单由外部维护。"""
    players = {'p1'}
    state = dict(phase=1, move='idle', hits=[], rewards=0)
    log = []
    events = ('phase2', 'cast', 'join:p2', 'hit:p2', 'leave:p2', 'join:p2', 'reload',
              'hit:p2', 'leave:p1', 'leave:p2', 'reload', 'join:p1', 'hit:p1',
              'cast', 'hit:p1', 'death', 'reload', 'death')
    for event in events:
        action, _, player = event.partition(':')
        if action == 'phase2':
            state['phase'] = 2
        elif action == 'cast':
            state.update(move='active', hits=[])
        elif action == 'join':
            players.add(player)
        elif action == 'leave':
            players.remove(player)
            if not players:
                state['move'] = 'idle'
        elif action == 'reload':
            state = json.loads(json.dumps(state))
        elif action == 'hit' and state['move'] == 'active' and player in players and player not in state['hits']:
            state['hits'].append(player)
        elif action == 'death' and state['move'] != 'dead':
            state['move'] = 'dead'
            state['rewards'] += 1
        log.append([event, state['phase'], state['move'], state['hits'].copy(), state['rewards']])
    return log


def review(rule, observed=None):
    if not isinstance(rule, dict) or type(rule.get('once')) is not bool:
        raise ValueError('规则须为对象，once 须为布尔值')
    fields = {'distances', 'release', 'end', 'speed', 'radius', 'fixed', 'hold', 'advance', 'lead',
              'grace', 'cooldown', 'once', 'delay', 'cue', 'sweep_cm', 'precision'}
    if rule.keys() - fields:
        raise ValueError('未知规则字段 ' + ', '.join(sorted(rule.keys() - fields)))
    cooldown = tick(rule.get('cooldown'), 'cooldown')
    delay = tick(rule.get('delay'), 'delay')
    cue = tick(rule['cue'], 'cue') if 'cue' in rule else None
    distances = rule.get('distances')
    if not isinstance(distances, list) or not 3 <= len(distances) <= 64:
        raise ValueError('distances 需要近、中、远等 3 到 64 个站位')
    distances = [number(d, 'distances') for d in distances]
    if distances != sorted(set(distances)):
        raise ValueError('站位距离须递增且不重复')
    sample = timing(rule)
    cases = {'lifecycle': lifecycle()}
    issues = []
    windows = {}
    for distance in distances:
        key = format(distance.normalize(), 'f')
        start, last, hit = sample(distance)
        windows[key] = (start, last)
        hint = start if cue is None else cue
        cases[f'{key}/timing'] = [hint, start, last, hit]
        if hit is None:
            issues.append(f'{key} 格在末刻前未结算伤害')
        if start is None:
            issues.append(f'{key} 格没有反制窗口')
            continue
        if hit is not None and hit <= last:
            issues.append(f'{key} 格伤害未等窗口关闭')
        if hint + delay > last:
            issues.append(f'{key} 格提示后延迟 {delay} 刻已错过窗口')
        if not start:
            issues.append(f'{key} 格从零刻开放，无法在本招内测试抢拍')
        trials = {
            'late': [(last + 1, 'p1')],
            'delayed': [(hint + delay, 'p1')],
            'together': [(start, 'p1'), (start, 'p2')],
            'swapped': [(start, 'p2'), (start, 'p1')],
        }
        if start:
            early = start - 1
            trials['repeat'] = [(early, 'p1'), (start, 'p1'), (max(start + 1, early + cooldown), 'p1')]
            trials['rescue'] = [(early, 'p1'), (start, 'p2')]
        for name, inputs in trials.items():
            cases[f'{key}/{name}'] = attempts(rule, {'p1': (start, last), 'p2': (start, last)}, inputs)
    first, *_, final = windows
    near, far = windows[first], windows[final]
    if near[0] and far[0] is not None:
        first_miss = near[0] - 1
        cases['split/rescue'] = attempts(rule, {'p1': near, 'p2': far},
                                         [(first_miss, 'p1'), (max(first_miss, far[0]), 'p2')])
    sweep = None
    if 'sweep_cm' in rule:
        first, final = pair(rule['sweep_cm'], 'sweep_cm')
        failures = []
        for cm in range(first, final + 1):
            start, last, hit = sample(Decimal(cm) / 100)
            if start is None or hit is None or hit <= last:
                failures.append(cm)
        sweep = dict(samples=final - first + 1, failed_cm=failures)
        if failures:
            issues.append(f'逐百分之一格检查有 {len(failures)} 处异常，首次在 {failures[0]} / 100 格')
    if observed is not None:
        if not isinstance(observed, dict):
            raise ValueError('对照记录须为场景名到记录数组的对象')
        for name in sorted(cases.keys() | observed.keys()):
            if name not in observed:
                issues.append(f'缺记录 {name}')
            elif name not in cases:
                issues.append(f'未知场景 {name}')
            elif json.dumps(cases[name]) != json.dumps(observed[name]):
                issues.append(f'记录不符 {name}')
    return dict(mode='offline', precision=rule.get('precision', 'decimal'), compared=observed is not None,
                cases=cases, sweep=sweep, issues=issues)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rule', help='单招规则 JSON 文件，- 从标准输入读取')
    parser.add_argument('--observed', type=Path, help='逐场景核对独立记录')
    parser.add_argument('--json', action='store_true', help='输出完整时序与场景记录')
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.rule == '-' else Path(args.rule).read_text(encoding='utf8')
        observed = json.loads(args.observed.read_text(encoding='utf8')) if args.observed else None
        if args.observed and observed is None:
            raise ValueError('对照记录不能为 null')
        data = review(json.loads(raw), observed)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    else:
        print('离线规则模拟，未运行游戏。', data['precision'], '已对照输入记录' if data['compared'] else '未对照外部记录')
        print('距离 / 提示 / 开窗 / 末次可用 / 未反制伤害（刻）')
        for name, row in data['cases'].items():
            if name.endswith('/timing'):
                print(name.split('/')[0], *row)
        if data['sweep']:
            print('连续站位采样数', data['sweep']['samples'])
        for issue in data['issues'][:10]:
            print(issue)
        if len(data['issues']) > 10:
            print('其余问题见 --json')
    return int(bool(data['issues']))


if __name__ == '__main__':
    sys.exit(main())
