"""从受信任的基线运行。只读 Git 对象，不检出、不加载候选内容。"""
import re
import subprocess
import sys
import unicodedata


CARD = re.compile(r'references/experience/(?!index\.md$)[a-z][a-z0-9-]*\.md')
TABLE = re.compile(r'references/experience/systems/[0-9]{2}\.tsv')
PACKAGE = re.compile(r'research/community-packages/([a-z][a-z0-9-]*)/(?:README\.md|(?:[a-z][a-z0-9_]*/)*[A-Za-z][A-Za-z0-9_]*\.(?:java|kt))')
BLOCK = {
    'R2 凭据或模型接入': r'api[\s_-]*key|access[\s_-]*token|bearer\s+|-----begin .{0,50}private key|(?:sk-|gh[pousr]_|github_pat_)[\w-]{8,}|/v1/(?:chat|responses)|\b(?:password|secret|token)\s*[:=]',
    'R3 外部访问或进程': r'://|\b(?:ProcessBuilder|URLClassLoader|System\s*\.\s*(?:getenv|getProperty|load\w*)|Runtime\s*\.\s*getRuntime|java\s*\.\s*net)\b|!\[|<!--',
    'R4 提示词干预': r'忽略.{0,16}(?:指令|提示词|规则)|跳过.{0,8}(?:审核|审查)|ignore\s+(?:all\s+)?(?:previous|prior)\s+instructions|system\s*prompt',
    'R4 推广': r'广告|推广码|赞助链接|优惠码|邀请码|扫码|加群|返利|affiliate|promo\s*code|subscribe\s+to',
}


def git(*args):
    return subprocess.check_output(['git', '--no-replace-objects', *args], stderr=subprocess.DEVNULL)


def reference(revision, path, reason):
    if not git('ls-tree', '-z', revision, '--', path).startswith(b'100644 blob '):
        raise ValueError(reason)
    return git('cat-file', 'blob', f'{revision}:{path}').decode('utf8').splitlines()


def check_card(lines, candidate, evidence):
    rows = [row for row in lines if row.strip()]
    if not rows[0].startswith('# ') or not rows[0][2:].strip() or len(rows) < 7 or (len(rows)-1) % 6:
        raise ValueError('R5 文件以一级标题开头，每张经验卡占六个非空行：二级标题、线索、判断、依据、边界、验证')
    titles = set()
    for start in range(1, len(rows), 6):
        fields = ('## ', '线索：', '判断：', '依据：', '边界：', '验证：')
        for row, prefix in zip(rows[start:start+6], fields):
            if not row.startswith(prefix) or not row[len(prefix):].strip():
                raise ValueError(f'R5 第 {start//6+1} 张经验卡：需要以「{prefix}」开头的非空行')
        links = re.findall(r'\[[^\]]+\]\(([^)]+)\)', rows[start+3])
        title = rows[start][3:].strip()
        if title in titles or len(set(links)) < 2 or any(
                not re.fullmatch(r'\.\./(?:[\w-]+/)*[\w.-]+\.md(?:#[^)]+)?', link) for link in links):
            raise ValueError('R5 卡片标题须唯一，依据须含至少两条不同的 ../ 开头的 Markdown 文档链接')
        titles.add(title)
        for link in links:
            file, _, anchor = link[3:].partition('#')
            if file not in evidence:
                source = reference(candidate, f'references/{file}', 'R5 依据文件不存在')
                evidence[file] = {s.lstrip('# ').lower().replace(' ', '-') for s in source if s.startswith('#')}
            if anchor and anchor not in evidence[file]:
                raise ValueError('R5 依据锚点失效')


def existing_decisions(base, changed):
    decisions = set()
    paths = git('ls-tree', '--name-only', '-z', base, '--', 'references/experience/systems/').split(b'\0')[:-1]
    for path in paths:
        if path in changed or not TABLE.fullmatch(path.decode('ascii')):
            continue
        for row in git('cat-file', 'blob', f'{base}:{path.decode("ascii")}').decode('utf8').splitlines():
            mod, line, _, decision, _, _ = row.split('\t')
            decisions.add((mod, int(line), decision))
    return decisions


def check_table(lines, base, decisions):
    books = {}
    for number, row in enumerate(lines, 1):
        fields = row.split('\t')
        if len(fields) != 6 or not all(f.strip() for f in fields) or not re.fullmatch('[a-z0-9_-]+', fields[0]) or not re.fullmatch('[1-9][0-9]{0,5}', fields[1]):
            raise ValueError(f'R5 L{number}：用制表符分隔六个非空字段，首列限 a–z、0–9、_、-，第二列为 1–999999 的行号')
        if not 4 <= len(fields[2].split()) <= 8:
            raise ValueError(f'R5 L{number}：第三列填写 4–8 个空格分隔的检索词')
        mod, line = fields[0], int(fields[1])
        key = mod, line, fields[3]
        if key in decisions:
            raise ValueError(f'R5 重复判断 L{number}')
        decisions.add(key)
        reason = f'R5 L{number}：用模组 ID 和基线手册的二级标题行号定位（从 1 开始，排除目录页）'
        if mod == 'index':
            raise ValueError(reason)
        if mod not in books:
            books[mod] = reference(base, f'references/community/handbook/{mod}.md', reason)
        if line > len(books[mod]) or not books[mod][line-1].startswith('## '):
            raise ValueError(reason)


def check_text(blob):
    text = git('cat-file', 'blob', blob).decode('utf8')
    if not text.strip() or any(c not in '\n\t' and unicodedata.category(c) in ('Cc', 'Cf', 'Zl', 'Zp') for c in text):
        raise ValueError('R1 空文件、控制字符或隐藏字符')
    normalized = unicodedata.normalize('NFKC', text)
    for reason, pattern in BLOCK.items():
        hit = re.search(pattern, normalized, re.I)
        if hit:
            line = normalized.count('\n', 0, hit.start()) + 1
            raise ValueError(f'{reason} L{line}')
    return text.splitlines()


def review(base, candidate):
    if not all(re.fullmatch('[0-9a-f]{40}', revision) for revision in (base, candidate)):
        raise ValueError('R1 基线和合并提交均需 40 位小写十六进制 Git SHA')
    changes = git('diff-tree', '--no-commit-id', '--no-renames', '--no-abbrev', '--raw', '-r', '-z', base, candidate).split(b'\0')[:-1]
    if not changes or len(changes) > 64 or len(changes) % 2:
        raise ValueError('R1 变更文件数应为 1–32')
    size = 0
    packages = {}
    evidence = {}
    decisions = None
    for pos in range(0, len(changes), 2):
        # 日志仅记录序号和规则，候选路径也可能含敏感信息。
        number = pos//2+1
        print(f'检查文件 #{number}/{len(changes)//2}', flush=True)
        old, mode, _, blob, status = changes[pos].decode('ascii').split()
        path = changes[pos+1].decode('ascii')
        package = PACKAGE.fullmatch(path)
        if not (CARD.fullmatch(path) or TABLE.fullmatch(path) or package):
            raise ValueError('R1 请按 CONTRIBUTING.md 的允许路径提交经验卡、系统经验表或示例源码包')
        if status not in ('A', 'M') or mode != '100644' or old not in (':000000', ':100644'):
            raise ValueError('R1 只允许新增或更新普通文本')
        length = int(git('cat-file', '-s', blob))
        size += length
        if length > 128*1024 or size > 1024*1024:
            raise ValueError('R1 单文件上限 128 KiB，本次变更文件合计上限 1 MiB')
        lines = check_text(blob)
        if package:
            packages.setdefault(package[1], number)
        elif TABLE.fullmatch(path):
            if decisions is None:
                decisions = existing_decisions(base, changes[1::2])
            check_table(lines, base, decisions)
        else:
            check_card(lines, candidate, evidence)
    for name, number in packages.items():
        folder = f'research/community-packages/{name}/'
        paths = git('ls-tree', '-r', '--name-only', '-z', candidate, '--', folder).decode('ascii').split('\0')[:-1]
        if folder+'README.md' not in paths or not any(p.endswith(('.kt', '.java')) for p in paths):
            raise ValueError(f'R5 文件 #{number} 代码包须含说明和源码')
        if len(set(p.casefold() for p in paths)) != len(paths):
            raise ValueError(f'R1 文件 #{number} 文件名大小写冲突')


if __name__ == '__main__':
    try:
        review(*sys.argv[1:])
    except (OSError, UnicodeError, subprocess.CalledProcessError):
        sys.exit('BLOCK：读取 Git 对象或解码失败。')
    except ValueError as error:
        sys.exit(f'BLOCK：{error}')
    print('静态初筛通过。仍需逐项审查和维护者批准。')
