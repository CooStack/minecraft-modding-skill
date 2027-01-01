"""Minecraft delivery review: local, evidence-backed checklist, not a quality oracle."""
import argparse
import json
from pathlib import Path
import sys

if __package__:
    from .mc_assets import ledger
    from .mc_assets.scope import private_dirs, review_scope
    from .mc_assets.store import require
    from .mc_checks.rules import ROOT, binding, checklist, load_catalog, recorded_binding, rule_binding, rule_digest, token
    from .mc_checks.records import record, report
    from .mc_review_detect import MOTION, detect, source_index
    from .mc_review_service import ReviewService, ScopeUpdate, exclusive
    from .mc_review_snapshot import RUN_FILES, RUN_OUTPUTS, SOURCE_DIRS, digest, snapshot
else:
    from mc_assets import ledger
    from mc_assets.scope import private_dirs, review_scope
    from mc_assets.store import require
    from mc_checks.rules import ROOT, binding, checklist, load_catalog, recorded_binding, rule_binding, rule_digest, token
    from mc_checks.records import record, report
    from mc_review_detect import MOTION, detect, source_index
    from mc_review_service import ReviewService, ScopeUpdate, exclusive
    from mc_review_snapshot import RUN_FILES, RUN_OUTPUTS, SOURCE_DIRS, digest, snapshot


# 既有调用者可继续从原入口导入这些检查函数；内部协作直接依赖审查服务和领域模块。
__all__ = ['main', 'ReviewService', 'ScopeUpdate', 'ledger', 'exclusive', 'digest', 'snapshot',
           'private_dirs', 'review_scope', 'detect', 'source_index', 'record', 'report', 'token',
           'binding', 'recorded_binding', 'rule_binding', 'rule_digest', 'checklist', 'load_catalog',
           'ROOT', 'MOTION', 'RUN_FILES', 'RUN_OUTPUTS', 'SOURCE_DIRS']


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['list', 'init', 'sync', 'record', 'status', 'gate'])
    parser.add_argument('--category', default='')
    parser.add_argument('--check', action='append', default=[], help='选择实际适用的专项 ID，可重复')
    parser.add_argument('--correct', nargs=3, action='append', default=[], metavar=('TARGET', 'WHY', 'PROOF'), help='凭独立依据纠正误判项或已选领域')
    parser.add_argument('--invalidate-check', action='append', default=[], help='局部环境或输入改变，指定检查项失效')
    parser.add_argument('--revision', help='轻量记录使用本次 revision')
    parser.add_argument('--note', help='core.verify 的验证方法和结果')
    parser.add_argument('--evidence', action='append', default=[], help='core.verify 的证据，可重复')
    parser.add_argument('--stage', choices=['acceptance'], default='acceptance')
    parser.add_argument('--root', type=Path)
    parser.add_argument('--workspace', type=Path, help='DSH 交付检查：核对台账工程归属')
    parser.add_argument('--state', type=Path, help='工程外独立任务目录；完整台账在 review.sqlite，旧 JSON 下次成功核查后迁移为库和可读摘要')
    parser.add_argument('--prompt', default='')
    parser.add_argument('--texture-scope', action='append', default=[], metavar='PATH',
                        help='sync 追加局部要求时列全受影响的纹理逻辑路径，可重复；省略按全局处理')
    parser.add_argument('--file', action='append', default=[], help='工程相对路径，追加跟踪原有或生成的交付物')
    parser.add_argument('--work-order', help='绑定资产工作单，绑定后不可切换')
    parser.add_argument('--joint', action='store_true', help='联合验收，纳入其他工作单的正式变化，不能缩回')
    parser.add_argument('--candidate', action='store_true', help='仅供 gate 核对提交前候选版本；实际交付使用普通 gate')
    parser.add_argument('--run-dir', action='append', default=[], help='已核实的游戏工作目录（工程相对路径），仅略过已知运行产物')
    parser.add_argument('--replace-file', action='append', nargs=3, default=[], metavar=('OLD', 'NEW', 'REASON'), help='留痕替换已更名的交付物')
    parser.add_argument('--add', action='append', default=[], help='自定义项 name=验收要求')
    parser.add_argument('--invalidate', action='store_true', help='外部环境或未落盘动作变化后强制作废')
    parser.add_argument('--input', type=Path, help='逐项记录 JSON；省略从 stdin 读取')
    args = parser.parse_args(argv)
    require(not args.texture_scope or args.action == 'sync' and args.prompt.strip(),
            '--texture-scope 仅用于 sync --prompt 追加局部要求')
    require(not args.candidate or args.action == 'gate', '仅提交前 gate 可用 --candidate')
    require(args.action in ('init', 'sync') or args.work_order is None and not args.joint, '绑定工作单和联合验收用 init 或 sync')
    if args.action != 'list':
        require(not (args.revision or args.note or args.evidence) or args.action == 'record' and
                args.revision and args.note and args.evidence and not args.input, '轻量 record 需同时指定 --revision --note --evidence，不与 --input 混用')
        require(args.action == 'sync' or not (args.correct or args.invalidate_check), '纠偏与局部失效用 sync')
        require(args.action in ('init', 'sync') or not args.check, '追加检查用 sync')
        require(args.state, '必须指定 --state')
        require(args.action == 'init' or not args.root, '不能更换工程')
        require(args.action in ('init', 'sync') or not (args.prompt or args.category or args.file or args.run_dir or
                                                        args.replace_file or args.add or args.invalidate), '增补范围用 sync')
    return args


def main(argv=None):
    args = parse_args(argv)
    # 保持原入口可替换的工作单、扫描及指导来源，服务本身不依赖命令行模块。
    service = ReviewService(skill_root=ROOT, scope=review_scope, private=private_dirs, scan=snapshot, read_rule=rule_digest)
    groups = tuple(s.strip() for s in args.category.split(',')) if args.category else ()
    if args.action == 'list':
        return service.list(groups), 0
    if args.action in ('init', 'sync'):
        changes = ScopeUpdate(prompt=args.prompt, texture_scope=tuple(args.texture_scope), categories=groups,
                              checks=tuple(args.check), custom=tuple(args.add), files=tuple(args.file),
                              replacements=tuple(map(tuple, args.replace_file)), run_dirs=tuple(args.run_dir),
                              corrections=tuple(map(tuple, args.correct)), invalidate=args.invalidate,
                              invalidate_checks=tuple(args.invalidate_check), work_order=args.work_order, joint=args.joint)
        if args.action == 'init':
            return service.init(args.state, args.root, changes), 0
        return service.sync(args.state, changes, workspace=args.workspace), 0
    if args.action == 'record':
        if args.note:
            data = dict(revision=args.revision, results=[dict(id='core.verify', status='PASS', note=args.note, evidence=args.evidence)])
        else:
            data = json.loads(args.input.read_text(encoding='utf8') if args.input else sys.stdin.buffer.read().decode('utf8'))
        return service.record(args.state, data, source=args.input, workspace=args.workspace), 0
    if args.action == 'status':
        return service.status(args.state, workspace=args.workspace), 0
    result = service.gate(args.state, workspace=args.workspace, candidate=args.candidate)
    return result, int(not result['complete'])


if __name__ == '__main__':
    try:
        value, code = main()
        print(json.dumps(value, ensure_ascii=False, indent=2))
        sys.exit(code)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print('审查未通过：' + str(exc), file=sys.stderr)
        sys.exit(2)
