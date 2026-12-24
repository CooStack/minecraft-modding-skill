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
        raise ValueError(f'{name} 须为有限数值，范围：{"(0, 1000000] 格/刻" if name == "speed" else "[0, 1000000] 格"}')
    return Decimal(str(value))


def tick(value, name):
    if type(value) is not int or not 0 <= value <= 10000:
        raise ValueError(f'{name} 须为 0–10000 的整数（{"百分之一格" if name == "sweep_cm" else "刻"}）')
    return value


def pair(values, name):
    if not isinstance(values, list) or len(values) != 2:
        raise ValueError(f'{name} 需要两个整数端点组成的数组 [起点, 终点]，含两端')
    start, end = (tick(v, name) for v in values)
    if start > end:
        raise ValueError(f'{name} 的起点 {start} 须小于或等于终点 {end}')
    return start, end


def timing(rule):
    release = tick(rule.get('release'), 'release')
    end = tick(rule.get('end'), 'end')
    speed = number(rule.get('speed'), 'speed')
    radius = number(rule.get('radius', 0), 'radius')
    if end < release or not speed:
        raise ValueError('末刻 end 须大于或等于释放刻 release，速度 speed 须大于 0 格/刻')
    precision = rule.get('precision', 'decimal')
    if precision not in ('decimal', 'float_step'):
        raise ValueError('precision 仅支持 decimal 或 float_step')
    steps = range(end - release + 1)
    if precision == 'float_step':
        if 'fixed' in rule or radius:
            raise ValueError('precision=float_step 仅支持 radius 为 0 的距离窗口；含 fixed 或非零初始半径时请核对实际精度')
        speed = c_float(float(speed)).value
        if not speed:
            raise ValueError('speed 转为单精度后为 0 格/刻，请核对速度与 precision')
        radii = [c_float(speed * t).value for t in steps]
    else:
        radii = [radius + speed * t for t in steps]
    if 'fixed' in rule:
        start, last = pair(rule['fixed'], 'fixed')
        hold = tick(rule.get('hold', 0), 'hold')
        advance = number(rule.get('advance', 0), 'advance')
        if last > end or 'lead' in rule or 'grace' in rule:
            raise ValueError('固定窗口 fixed 的终点须小于或等于 end；使用 fixed 时移除距离窗口参数 lead 和 grace')

        def sample(distance):
            hit = release + max(hold, bisect_left(radii, distance - advance))
            return start, last, hit if hit <= end else None
    else:
        lead = number(rule.get('lead'), 'lead')
        grace = number(rule.get('grace'), 'grace')
        if 'hold' in rule or 'advance' in rule:
            raise ValueError('距离窗口在越过宽限距离 grace 后判伤；hold 和 advance 仅用于固定窗口 fixed')

        def sample(distance):
            # 两个边界均可反制，严格越过后沿的第一刻才受击。
            if precision == 'float_step':
                # 先算实际间距再比较，保持与目标端相同的舍入顺序。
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
              'grace', 'cooldown', 'once', 'delay', 'cue', 'cue_mode', 'sweep_cm', 'precision'}
    if rule.keys() - fields:
        raise ValueError('未知规则字段 ' + ', '.join(sorted(rule.keys() - fields)))
    cooldown = tick(rule.get('cooldown'), 'cooldown')
    delay = tick(rule.get('delay'), 'delay')
    cue = tick(rule['cue'], 'cue') if 'cue' in rule else None
    cue_mode = rule.get('cue_mode', 'action')
    if cue_mode not in ('action', 'warning'):
        raise ValueError('cue_mode 仅支持 action（立即反制）或 warning（预告）')
    distances = rule.get('distances')
    if not isinstance(distances, list) or not 3 <= len(distances) <= 64:
        raise ValueError('distances 须为含 3–64 个站位距离的数组（格），覆盖近、中、远')
    distances = [number(d, 'distances') for d in distances]
    if distances != sorted(set(distances)):
        raise ValueError('distances 中的站位距离（格）须严格递增，去除重复值')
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
            issues.append(f"{key} 格到末刻 end={rule['end']} 仍未结算伤害")
        if start is None:
            issues.append(f'{key} 格没有反制窗口')
            continue
        if hit is not None and hit <= last:
            issues.append(f'{key} 格在第 {hit} 刻结算伤害，反制窗口到第 {last} 刻仍开放')
        if cue_mode == 'action' and hint + delay < start:
            issues.append(f'{key} 格提示后延迟 {delay} 刻仍早于窗口')
        elif hint + delay > last:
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
            issues.append(f'sweep_cm 有 {len(failures)} 处缺反制窗口或伤害时序异常，首次在 {failures[0] / 100:g} 格')
    if observed is not None:
        if not isinstance(observed, dict):
            raise ValueError('--observed 需要以场景名为键、记录数组为值的 JSON 对象，格式见 --json 输出的 cases')
        for name in sorted(cases.keys() | observed.keys()):
            if name not in observed:
                issues.append(f'缺记录 {name}')
            elif name not in cases:
                issues.append(f'未知场景 {name}')
            elif json.dumps(cases[name]) != json.dumps(observed[name]):
                issues.append(f'记录不符 {name}')
    return dict(mode='offline', precision=rule.get('precision', 'decimal'), cue_mode=cue_mode, compared=observed is not None,
                cases=cases, sweep=sweep, issues=issues)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rule', help='单招规则 JSON 文件，- 从标准输入读取')
    parser.add_argument('--observed', type=Path, help='逐场景核对独立记录，传入与 cases 同结构的 JSON 对象文件')
    parser.add_argument('--json', action='store_true', help='输出完整时序与场景记录')
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.rule == '-' else Path(args.rule).read_text(encoding='utf8')
        observed = json.loads(args.observed.read_text(encoding='utf8')) if args.observed else None
        if args.observed and observed is None:
            raise ValueError('--observed 读到 null，请提供与 cases 同结构的 JSON 对象')
        data = review(json.loads(raw), observed)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    else:
        print('离线模拟', data['precision'], data['cue_mode'], '已对照输入记录' if data['compared'] else '仅生成参考结果')
        print('距离（格） / 提示（刻） / 开窗（刻） / 末次可用（刻） / 未反制伤害（刻）')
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
