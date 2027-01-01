"""Codex 和 DSH 共用的提示词入口。任务、领域与存储实现都不依赖该入口。"""
from contextlib import closing
import json
import os
from pathlib import Path
import sqlite3
import sys
from time import perf_counter

if __package__:
    from . import mc_environment as env
    from .mc_recall import analysis, ranking
    from .mc_recall.index import Index
    from .mc_recall.scoring import preferences
    from .mc_recall.terms import BRIEF_DOMAINS, VFX
else:
    import mc_environment as env
    from mc_recall import analysis, ranking
    from mc_recall.index import Index
    from mc_recall.scoring import preferences
    from mc_recall.terms import BRIEF_DOMAINS, VFX

INDEX = Path(__file__).resolve().parents[1] / 'assets/mc_hook.sqlite'
analyze = analysis.analyze
__all__ = ['INDEX', 'VFX', 'analyze', 'inject', 'preferences']


def _admit(tasks, project, request):
    model = None
    for task in tasks:
        standalone = (not project['minecraft'] and not task.evidence and request.get('cwd')
                      and task.direct.keys() & BRIEF_DOMAINS)
        if standalone and model is None:
            model = env.model_workspace(request['cwd'])
        if analysis.admitted(task, project, request.get('host'), standalone and model):
            yield task


def _query(tasks, scopes, trace, deadline, mark):
    with closing(sqlite3.connect(INDEX.as_uri() + '?mode=ro', uri=True, timeout=0.03)) as db:
        db.row_factory = sqlite3.Row
        # 只映射实际索引长度，生命周期限本次只读连接。SQLite 不支持映射时自动走普通读取。
        db.execute(f'PRAGMA mmap_size={INDEX.stat().st_size}')
        db.set_progress_handler(lambda: int(perf_counter() > deadline), 500)
        db.execute('select fingerprint from metadata').fetchone()
        mark('index')
        index = Index(db, deadline)
        bias = preferences()
        groups = []
        for task, scope in zip(tasks, scopes):
            index.check()
            groups.append(ranking.ranked_cards(index, task, scope, bias, trace['rejected']))
    cards = ranking.combine(groups, multiple_scopes=any(s != scopes[0] for s in scopes))
    trace['candidates'] = [{k: c.get(k, []) for k in ('id', 'domain', 'matched', 'expanded', 'related', 'relevance', 'bias', 'score')}
                           for c in cards]
    return cards


def _context(request, cards, project, scopes, trace):
    direct = trace['direct']
    limit = 300 if len(direct) == 1 and 'consult' in trace['intents'] else 1500 if len(direct) >= 5 else 800
    budget = min(1500, int(os.getenv('MC_HOOK_BUDGET', '1500')), int(request.get('budget', limit)))
    trace['budget'] = budget
    header = '[Minecraft Modding Knowledge]'
    for name, info in [('工程', project), ('提示指定', trace['targets'])]:
        stack = info['versions'] + info['loaders']
        if stack:
            header += ' ' + name + ' ' + '/'.join(stack)
    multiple = len(scopes) > 1
    if multiple:
        header += ' 分项适用：' + '；'.join('/'.join(v + l) or '未指定' for v, l in scopes)
    header += '\n'
    entries = []
    for c in cards:
        requires = '/'.join(filter(None, (c['versions'], c['loaders'])))
        label = f'[{requires}] ' if multiple and requires else ''
        entries.append((c['id'] + ':' + c['hash'], f"- {label}{c['summary']}（来源：{c['source']}#L{c['line']}）\n"))
    ttl = int(request.get('ttl', os.getenv('MC_HOOK_TTL', '86400')))
    cache_scope = scopes if multiple else trace['scope']
    indices = env.claim(request, dict(project, targets=cache_scope), entries, budget - env.cost(header), ttl)
    result = (header + ''.join(entries[i][1] for i in indices)).rstrip() if indices else ''
    trace.update(selected=[cards[i] for i in indices], tokens=env.cost(result), context_chars=len(result))
    return result


def inject(request, debug=None):
    start = last = perf_counter()
    times = dict.fromkeys(('analysis', 'environment', 'index', 'retrieval', 'context'), 0)
    trace = {} if debug is None else debug
    trace.update(selected=[], intents=[], tokens=0, rejected=[], candidates=[], timings_ms=times)

    def mark(stage):
        nonlocal last
        now = perf_counter()
        times[stage] = round((now - last) * 1000, 3)
        last = now

    try:
        prompt = request.get('prompt')
        if not isinstance(prompt, str) or not prompt.strip() or int(request.get('budget', 1)) <= 0:
            return ''
        deadline = start + int(os.getenv('MC_HOOK_TIMEOUT_MS', '350')) / 1000
        tasks = analysis.plan(prompt, deadline=deadline)
        direct, inferred, excluded, intents, targets, _, unrelated = analysis.aggregate(tasks)
        trace.update(direct=direct, inferred=inferred, exclusions=excluded, intents=intents, targets=targets)
        mark('analysis')
        if unrelated or not direct:
            return ''
        cwd = request.get('cwd')
        if cwd and not Path(cwd).is_dir():
            return ''
        project = env.detect(cwd) if cwd else dict(minecraft=False, versions=[], loaders=[])
        trace['environment'] = project
        accepted = list(_admit(tasks, project, request))
        if not accepted:
            return ''
        scopes = [t.scope(project) for t in accepted]
        trace['scope'] = scopes[0] if all(s == scopes[0] for s in scopes) else {'versions': [], 'loaders': []}
        if debug is not None:
            trace['tasks'] = [dict(direct=t.direct, inferred=t.inferred, exclusions=sorted(t.negative),
                                   intents=t.intents, targets=t.targets, scope=s) for t, s in zip(accepted, scopes)]
        mark('environment')
        if len(accepted) != len(tasks):
            # 被拒绝的语段不能参与其他任务的预算、指明版本或权重。
            direct, inferred, _, intents, targets, _, _ = analysis.aggregate(accepted)
            trace.update(direct=direct, inferred=inferred, intents=intents, targets=targets)
        cards = _query(accepted, scopes, trace, deadline, mark)
        mark('retrieval')
        if not cards or perf_counter() >= deadline:
            return ''
        unique = sorted({(tuple(s['versions']), tuple(s['loaders'])) for s in scopes})
        result = _context(request, cards, project, unique, trace)
        mark('context')
        return result
    except Exception as error:
        trace['error'] = type(error).__name__
        return ''
    finally:
        times['total'] = round((perf_counter() - start) * 1000, 3)


if __name__ == '__main__':
    try:
        sys.stdout.buffer.write(inject(json.load(sys.stdin.buffer)).encode())
    except Exception:
        pass
