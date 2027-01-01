"""程序侧的行为和身份关系。只解释当前委托，不对整段请求撤销领域。"""
import re

from .terms import MEDIA_DOMAINS

if '.' in __package__:
    from ..mc_prompt_scope import EXTERNAL_KEY
else:
    from mc_prompt_scope import EXTERNAL_KEY


def explicit_contracts(task):
    text = task.positive
    cues = {}
    for clause in re.split(r'[，,]', text):
        key = EXTERNAL_KEY.search(clause)
        if key and re.search(r'改|更名|重命名|迁移|替换|rename|migrate', clause, re.I):
            cues['rename'] = [key[0]]
    if late := re.search(r'\b(?:join(?:ed|ing)? late|late join(?:er|ers)?|on reconnect)\b|晚加入|中途加入', text, re.I):
        cues['sync'] = [late[0]]
    if cmd := re.search(r'(?<![a-z0-9_./])/[a-z][\w.-]*(?=\s+\w+)', text, re.I):
        cues['command'] = [cmd[0]]
    if 'test' in task.aliases and (trigger := re.search(
            r'(?:在|进入?)?游戏[里中内](?:实际|快速)?(?:验收|验证|测试|复测|实测)|真实(?:玩家)?输入|实际按键|玩家操作链路|\bin[- ]game test', text, re.I)):
        cues['ingame_regression'] = [trigger[0]]
    if 'runclient' in task.aliases.get('build', ()) and re.search(r'离屏|隐藏窗口|启动|实测|验收|offscreen', task.normalized):
        cues['client_setup'] = ['runclient']
    if 'api' in task.aliases and re.search(
            r'(?:给|供|向|让)(?:其他|其它|别的|第三方|外部)模组', text) and re.search(r'查询|调用|访问|对接|提供|开放', text):
        cues['provider_api'] = task.aliases['api']
    return cues


def class_loading(task, facts):
    return 'side' in facts and 'diagnose' in task.intents and re.search(r'classnotfound|noclassdef|类加载', task.normalized)


def _migration(task, facts):
    if facts['migration'] != ['映射']:
        return True
    # 按实际接受映射的对象判断；骨骼和按键映射不涉及版本迁移。
    return any(not re.search(r'手臂|双臂|映射臂|预览臂|左右臂|真手|[左右双]手|键位|按键', part)
               or re.search(r'版本|旧版|新版|混淆|类名|方法名|\bapi\b', part, re.I)
               for part in task.clauses if '映射' in part)


def _storage_target(task, facts):
    if facts['save'] != ['保存']:
        return True
    # 同一语段内也可能同时保存多个对象。逐处检查动词指向，不能凭一处非存档操作排除其他目标。
    for clause in task.clauses:
        for match in re.finditer('保存', clause):
            target = clause[match.end():].split('保存', 1)[0]
            if re.match(r'[^，,]{0,16}(?:脚本|测试|回归入口|回归场景)', target):
                continue
            if 'bb_io' in facts and re.match(r'\s*(?:工程|[^，,]*?bbmodel)', target, re.I):
                continue
            return True
    return False


def _interaction(task, facts):
    if facts['interaction'] == ['点击']:
        return 'gui' not in facts
    if facts['interaction'] != ['朝向'] or '方块' in task.positive:
        return True
    return not facts.keys() & {'tool_icon', 'orientation'}


def _test(task, facts):
    terms = set(facts['test'])
    if task.dedicated_test and terms <= {'测试', '验收', '回归', '复测', '回归入口', '回归场景', '验证'}:
        return False
    return not (facts.keys() & MEDIA_DOMAINS and terms <= {'验收', '测试', '验证'})


def _side(task, facts):
    return not (task.dedicated_test and set(facts['side']) <= {'客户端', 'client'} or
                facts['side'] == ['client'] and 'runclient' in task.normalized and not re.search(r'\bclient\b', task.positive, re.I))


def _build(task, facts):
    terms = set(facts['build'])
    return not (task.dedicated_test and terms <= {'runclient'} or 'datagen' in facts and terms == {'gradle'})


# 判断只读取冻结在本阶段入口的线索，不依赖上一个判断是否接受了相邻领域。
FILTERS = {
    'migration': _migration,
    'save': _storage_target,
    'interaction': _interaction,
    'test': _test,
    'side': _side,
    'build': _build,
    'architecture': lambda t, f: not ('rename' in f and f['architecture'] == ['重构'] and '等价重构' in t.positive),
    'mixin': lambda t, f: not ('bb_io' in f and f['mixin'] == ['拦截'] and
                                re.search(r'宿主拦截|拦截写入|写入.{0,3}拦截|blockbench\s*mcp\s*被拦截', t.positive, re.I)),
    'crash': lambda t, f: not (class_loading(t, f) or f['crash'] == ['退出'] and '退出游戏' in t.positive),
    'api': lambda t, f: not (f['api'] == ['接口'] and f.keys() & {'energy', 'storage'} or
                             f['api'] == ['扩展'] and 'mob_family' in f and not t.technical),
    'registry': lambda t, f: not (f['registry'] == ['注册'] and '动画控制器' in t.positive and '注册表' not in t.positive),
    'datagen': lambda t, f: not ('tag' in f and re.search(r'数据包|data pack|datapack', t.positive, re.I)),
    'command': lambda t, f: not (f['command'] == ['指令'] and '创造栏' in t.positive and re.search(r'指令.*(?:拿到|获取|获得)', t.positive)),
    'tick': lambda t, f: not (f['tick'] == ['卡顿'] and re.search(r'动作|动画|出手|录像|录下来', t.positive)),
}
