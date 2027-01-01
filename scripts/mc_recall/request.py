"""委托的作用域与检索目标。独立决策前裁掉被排除的背景信息。"""
import re

from .terms import DOMAINS, FLAT_ART, LOADERS
if '.' in __package__:
    from .. import mc_environment as env
    from ..mc_prompt_scope import NO_REFERENCE, narrow_edit, scoped_tasks
else:
    import mc_environment as env
    from mc_prompt_scope import NO_REFERENCE, narrow_edit, scoped_tasks


def commissions(prompt):
    """在原有顺序中先解出环境，再按有效对象、限制和目标去重。"""
    if FLAT_ART.search(prompt) and NO_REFERENCE.search(re.sub(r'\s+', '', prompt)):
        # 封闭作画只读专页，避免通过检索提前泄露参照。
        return ()
    tasks, previous = {}, {}
    for scope in scoped_tasks(prompt):
        if scope.unrelated:
            previous = {}
            continue
        text = _narrow(scope.positive)
        target = target_stack(scope.positive)
        # “并修复”沿用已指定的环境，不能把源端加载器或旧工程重新拼到目标上。
        if not target and previous and (scope.continued or re.search(r'新版本|目标(?:端|版本|平台)|迁移后', text)):
            if not re.search(r'(?:旧|原)(?:版本?|工程|项目|平台)|源端|\b(?:old|original|source) (?:project|version|platform)\b', text, re.I):
                target = previous
        previous = target
        key = text, scope.excluded, tuple(target.items())
        if text and key not in tasks:
            tasks[key] = scope, text, target
    return tasks.values()


def _narrow(work):
    # 只裁掉文字任务里作为定语的功能，不把同轮的独立改动、兼容性或实测要求一起裁掉。
    parts = re.split(r'([，,])', work)
    for i in range(0, len(parts), 2):
        if re.fullmatch(r'\s*(?:其他|其余)?(?:注册\s*(?:ID|名)|存档|逻辑|行为|功能|动画|模型|贴图|特效|资源)\s*(?:保持)?(?:不动|不变|不改|照旧|未变)\s*', parts[i], re.I):
            parts[i] = ''
            continue
        kind = narrow_edit(parts[i])
        if kind in ('text', 'comment'):
            # “现象，只改文案”中现象是背景；保留明确要求另行修复、实测的前项。
            if (i >= 2 and parts[i-1] in ('，', ',') and re.match(r'\s*(?:只|仅)(?:需|要)?(?:改|修改|调整|换|补)', parts[i])
                    and not re.search(r'修复|修改|调整|解决|排查|实测|复测|验证|测试|检查|新增|实现|制作|优化|改成|修好', parts[i-2])
                    and narrow_edit(''.join(parts[i-2:i+1])) == kind):
                parts[i-2] = ''
            parts[i] = ''
        elif kind == 'refactor':
            parts[i] = ' '.join(re.findall('|'.join(DOMAINS['rename'].split()), parts[i], re.I))
    return ''.join(parts).strip(' ，,')


def target_stack(text):
    """只返回提及的维度。缺键可沿用工程，空值表示比较有歧义或只在来源出现。"""
    def mentions(part):
        return dict(versions=set(re.findall(r'(?<![\d.])' + env.VERSION, part)),
                    loaders=set(LOADERS.findall(part.casefold())))

    source = selected = mentions(text)
    if not any(source.values()):
        return {}
    direction = re.search(r'(?:(?:迁移?|移植|升级|降级|切换|转换|适配|改)(?:到|至|为)|目标(?:版本|平台|环境)?[为是：:]|→|->|\b(?:port|migrat\w*|upgrad\w*|downgrad\w*)\b[^,;，；\n]{0,72}?\bto\b)', text, re.I)
    if direction:
        target = re.split(r'[，。；,;\n]|\bfrom\b|原(?:来|版本|工程|项目)|旧(?:版|工程|项目)', text[direction.end():], maxsplit=1, flags=re.I)[0]
        destination = mentions(target)
        if any(destination.values()):
            selected = destination
    return {key: tuple(values) if len(values) == 1 else () for key, values in selected.items() if source[key]}
