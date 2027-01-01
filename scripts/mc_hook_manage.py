"""跨宿主 Hook 的安装、诊断、索引和实测基准入口。"""
import argparse
from contextlib import contextmanager
import json
import math
import os
from pathlib import Path
import shutil
import statistics
import subprocess
import sys
import tempfile
from threading import Event, Thread
import time

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'scripts'
sys.path.insert(0, str(SCRIPTS))

PROMPTS = (
    '请在 NeoForge Minecraft 1.21.1 模组里为机器添加物品存储，并右键打开 GUI。',
    '专用服务器崩溃，NoClassDefFoundError: net/minecraft/client/gui/screens/Screen',
    '优化 BlockEntity 每 Tick 扫描区块的性能。',
    '请帮我给项目 README 调整排版。',
    'Write a Python CSV parser for a finance report.',
)
PHASES = ('analysis', 'environment', 'index', 'retrieval', 'context', 'total')


def _percentile(values, percent):
    if not values:
        return None
    ordered = sorted(values)
    return ordered[max(0, math.ceil(percent * len(ordered) / 100) - 1)]


def _distribution(values):
    return {f'p{percent}': round(value, 3) if value is not None else None
            for percent in (50, 95, 99) if (value := _percentile(values, percent)) is not None}


@contextmanager
def _benchmark_environment():
    with tempfile.TemporaryDirectory(prefix='mc-hook-benchmark-') as cache:
        env = os.environ.copy()
        env['MC_HOOK_CACHE'] = cache
        env['PYTHONDONTWRITEBYTECODE'] = '1'
        previous_cache = os.environ.get('MC_HOOK_CACHE')
        previous_bytecode = os.environ.get('PYTHONDONTWRITEBYTECODE')
        os.environ.update(MC_HOOK_CACHE=cache, PYTHONDONTWRITEBYTECODE='1')
        try:
            yield cache, env
        finally:
            if previous_cache is None:
                os.environ.pop('MC_HOOK_CACHE', None)
            else:
                os.environ['MC_HOOK_CACHE'] = previous_cache
            if previous_bytecode is None:
                os.environ.pop('PYTHONDONTWRITEBYTECODE', None)
            else:
                os.environ['PYTHONDONTWRITEBYTECODE'] = previous_bytecode


def _memory_bytes(process):
    try:
        import psutil
        root = psutil.Process(process.pid)
        members = [root, *root.children(recursive=True)]
        return sum(member.memory_info().rss for member in members if member.is_running())
    except Exception:
        return None


def _current_memory_bytes():
    try:
        import psutil
        return psutil.Process().memory_info().rss
    except Exception:
        return None


def _run_process(command, payload, cwd, env, timeout=15):
    process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, text=True, encoding='utf8', cwd=cwd,
                               env=env, shell=False)
    start = time.perf_counter()
    memory_samples = []
    finished = Event()

    def sample_memory():
        while not finished.is_set():
            memory = _memory_bytes(process)
            if memory is not None:
                memory_samples.append(memory)
            finished.wait(0.01)

    sampler = Thread(target=sample_memory, daemon=True)
    sampler.start()
    try:
        stdout, stderr = process.communicate(json.dumps(payload, ensure_ascii=False), timeout=timeout)
        elapsed = (time.perf_counter() - start) * 1000
        if process.returncode != 0:
            raise RuntimeError(f'子进程退出 {process.returncode}：{stderr[-1000:]}')
        if stderr.strip():
            raise RuntimeError(f'子进程写入 stderr：{stderr[-1000:]}')
        return elapsed, stdout, max(memory_samples, default=None)
    finally:
        finished.set()
        if process.poll() is None:
            process.kill()
            process.communicate()
        process.wait()
        sampler.join(timeout=1)


def _dsh_driver():
    return """import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
const { apply } = await import(pathToFileURL(resolve(process.argv[2])).href);
const listeners = [];
const cwd = process.cwd();
const session = { id: 'benchmark-session', header: {} };
const ctx = {
  workingDirectory: { host: () => null, get: () => cwd },
  systemPrompt: { section: () => {} },
  effect: setup => setup(),
  on: (name, handler, options) => {
    if (name === 'agent/pre-step') listeners[options?.prepend ? 'unshift' : 'push'](handler);
  },
};
apply(ctx);
let input = '';
for await (const part of process.stdin) input += part;
const request = JSON.parse(input);
const message = { id: 'benchmark-user', role: 'user', source: { kind: 'user' },
  content: [{ type: 'text', text: request.prompt }] };
const step = { agent: { session }, turn: 1, messages: [message], signal: new AbortController().signal };
const decision = await listeners.reduceRight((next, handler) => () => handler(step, next),
  async () => ({ kind: 'enter', messages: [message] }))();
if (decision.messages[0] !== message || message.content.length !== 1) throw Error('mutated user message');
process.stdout.write(decision.messages.find(m => m.source.kind === 'minecraft-modding-knowledge')?.content[0].text ?? '');
"""


def _case_prompt(number):
    return PROMPTS[number % len(PROMPTS)]


def _request(prompt, host):
    return {'prompt': prompt, 'cwd': str(ROOT), 'session_id': 'benchmark-session', 'host': host}


def _measure_core(iterations):
    import mc_hook
    records = []
    for number in range(iterations):
        trace = {}
        start = time.perf_counter()
        result = mc_hook.inject(_request(_case_prompt(number), 'benchmark'), trace)
        elapsed = (time.perf_counter() - start) * 1000
        timings = trace.get('timings_ms', {})
        records.append({'elapsed_ms': elapsed, 'chars': len(result),
                        'memory_bytes': _current_memory_bytes(),
                        'timings': timings, 'tokens': trace.get('tokens')})
    return records


def _process_command(kind, cache, env):
    if kind == 'codex':
        from mc_codex import MARKER
        return [sys.executable, '-E', '-s', '-B', '-X', 'utf8', str(SCRIPTS / 'mc_codex.py'), MARKER], env
    node = shutil.which('node')
    if not node:
        raise RuntimeError('DSH 性能基准需要 Node.js，请将 node 所在目录加入 PATH')
    driver = Path(cache) / 'dsh-driver.mjs'
    driver.write_text(_dsh_driver(), encoding='utf8')
    run_env = env.copy()
    run_env['MC_DSH_PYTHON'] = sys.executable
    return [node, str(driver), str(SCRIPTS / 'dsh' / 'index.js')], run_env


def _measure_subprocess(kind, iterations, cache, env):
    command, run_base = _process_command(kind, cache, env)
    make_payload = lambda number: (
        {'hook_event_name': 'UserPromptSubmit', **_request(_case_prompt(number), 'codex')}
        if kind == 'codex' else _request(_case_prompt(number), 'dsh'))
    cold_cache = Path(cache) / 'cold' / kind
    cold_cache.mkdir(parents=True)
    cold_env = run_base.copy()
    cold_env['MC_HOOK_CACHE'] = str(cold_cache)
    cold_elapsed, _, cold_memory = _run_process(command, make_payload(-1), ROOT, cold_env)
    records = []
    for number in range(iterations):
        run_cache = Path(cache) / 'runs' / f'{kind}-{number}'
        run_cache.mkdir(parents=True)
        run_env = run_base.copy()
        run_env['MC_HOOK_CACHE'] = str(run_cache)
        elapsed, output, memory = _run_process(command, make_payload(number), ROOT, run_env)
        records.append({'elapsed_ms': elapsed, 'chars': len(output), 'memory_bytes': memory})
    return records, {'elapsed_ms': cold_elapsed, 'memory_bytes': cold_memory}


def _summarize(records):
    elapsed = [row['elapsed_ms'] for row in records]
    memory = [row['memory_bytes'] for row in records if row.get('memory_bytes') is not None]
    return {'iterations': len(records), 'elapsed_ms': _distribution(elapsed),
            'sampled_peak_working_set_bytes': max(memory) if memory else None,
            'mean_output_chars': round(statistics.mean(row['chars'] for row in records), 1)}


def benchmark(iterations=100, process_iterations=20):
    """以真实进程分别测共享核心、Codex 适配器和 DSH 插件回调。"""
    import mc_index
    import mc_environment

    mc_index.check()
    if iterations < 1 or process_iterations < 1:
        raise ValueError('iterations 和 process_iterations 均须大于 0')
    with _benchmark_environment() as (cache, env):
        mc_environment.clear_cache()
        core = _measure_core(iterations)
        codex, codex_cold = _measure_subprocess('codex', process_iterations, cache, env)
        dsh, dsh_cold = _measure_subprocess('dsh', process_iterations, cache, env)
        phases = {}
        for name in PHASES:
            vals = [row['timings'][name] for row in core if name in row['timings']]
            phases[name] = _distribution(vals)
        cold_start = {'codex': codex_cold, 'dsh': dsh_cold}
        import mc_index as index_module
        return {'iterations': {'core': iterations, 'codex_process': process_iterations,
                               'dsh_callback_process': process_iterations},
                'core_in_process': _summarize(core), 'codex_adapter_process': _summarize(codex),
                'dsh_index_callback_plus_python_process': _summarize(dsh),
                'independent_cold_start_ms': cold_start,
                'core_stage_timings_ms': phases,
                'index_bytes': index_module.INDEX.stat().st_size,
                'memory_note': '采样峰值 RSS 包含运行时可见的父子进程；psutil 不可用时为 null。',
                'cache': '每次基准使用独立临时缓存。'}


def _preflight(action, target, root):
    import mc_index
    mc_index.check()
    from mc_codex import manage as codex_manage
    from mc_dsh import manage as dsh_manage
    handlers = {'codex': codex_manage, 'dsh': dsh_manage}
    targets = ('codex', 'dsh') if target == 'all' else (target,)
    results = []
    for name in targets:
        if name == 'dsh':
            bundle = SCRIPTS / 'dsh'
            required = (bundle / 'package.json', bundle / 'index.js', SCRIPTS / 'mc_hook.py')
            missing = [str(path) for path in required if not path.is_file()]
            if missing:
                raise FileNotFoundError('DSH 目标缺少文件：' + ', '.join(missing))
            python = os.getenv('MC_DSH_PYTHON') or ('python' if os.name == 'nt' else 'python3')
            if not shutil.which(python):
                raise FileNotFoundError(f'找不到 {python}，请用 MC_DSH_PYTHON 指定 Python 3.10+ 解释器路径')
        results.append(handlers[name](action, root, True))
    return results


def _manage(action, target, root, apply):
    from mc_codex import manage as codex_manage
    from mc_dsh import manage as dsh_manage
    handlers = {'codex': codex_manage, 'dsh': dsh_manage}
    preflight = _preflight(action, target, root)
    if not apply or action == 'doctor':
        return preflight
    targets = ('dsh', 'codex') if target == 'all' else (target,)
    # DSH 返回插件管理器操作步骤，Codex 写入配置。
    return [handlers[name](action, root, False) for name in targets]


def explain(prompt, cwd=None, host='explain', budget=None):
    import mc_hook
    request = {'prompt': prompt, 'cwd': str(cwd or Path.cwd()), 'session_id': '', 'host': host}
    if budget is not None:
        request['budget'] = budget
    debug = {}
    context = mc_hook.inject(request, debug)
    return {'context': context, 'debug': debug}


def _clear_cache():
    import mc_environment
    mc_environment.clear_cache()
    return 'Hook 会话与项目环境缓存已清除；磁盘索引未更改。'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('install', 'update', 'uninstall', 'doctor',
                                           'build-index', 'benchmark', 'clear-cache', 'explain'))
    parser.add_argument('--target', choices=('codex', 'dsh', 'all'), default='all',help='安装、更新、卸载或检查的宿主，默认 all；DSH 返回配置档操作步骤')
    parser.add_argument('--root', type=Path, help='--target codex 的项目根目录，配置写入 .codex/hooks.json；省略时使用用户配置')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--apply', action='store_true', help='通过预检后执行 Codex 配置变更；默认 dry run')
    mode.add_argument('--dry-run', action='store_true', help='预览 install、update 或 uninstall 的配置变化（默认）；build-index 和 clear-cache 不提供预览')
    parser.add_argument('--prompt', help='explain 所用的提示词')
    parser.add_argument('--cwd', type=Path, help='explain 识别工程的起始目录，默认当前目录')
    parser.add_argument('--budget', type=int, help='explain 注入预算（按 UTF-8 字节数/3 向上取整）；上限为 1500 与 MC_HOOK_BUDGET 的较小值，≤0 关闭注入')
    parser.add_argument('--iterations', type=int, default=100, help='共享核心基准迭代数，默认 100，最少 1')
    parser.add_argument('--process-iterations', type=int, default=20,
                        help='Codex 和 DSH 每项子进程基准迭代数，默认 20，最少 1')
    args = parser.parse_args()
    if args.dry_run and args.action in ('build-index','clear-cache'):
        effect = '重建并替换本地索引' if args.action == 'build-index' else '清空项目探测和已推送记录缓存'
        parser.error(f'{args.action} 会{effect}，不支持 --dry-run；本次未执行')
    try:
        if args.action == 'build-index':
            import mc_index
            result = f"cards: {mc_index.build()}"
        elif args.action == 'benchmark':
            result = json.dumps(benchmark(max(1, args.iterations), max(1, args.process_iterations)),
                                ensure_ascii=False, indent=2)
        elif args.action == 'clear-cache':
            result = _clear_cache()
        elif args.action == 'explain':
            if not args.prompt:
                parser.error('explain 需要 --prompt')
            result = json.dumps(explain(args.prompt, args.cwd, 'explain', args.budget),
                                ensure_ascii=False, indent=2)
        else:
            values = _manage(args.action, args.target, args.root, args.apply)
            result = '\n'.join(values)
        print(result)
    except Exception as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
