"""构建技能文档与开发经验的离线检索索引。"""
import argparse
from collections import Counter
from contextlib import closing
from hashlib import sha256
from pathlib import Path
import re
import sqlite3
from tempfile import NamedTemporaryFile
import time

if __package__:
    from .mc_recall.cards import MIN_WEIGHT, card_id, system_cards
else:
    from mc_recall.cards import MIN_WEIGHT, card_id, system_cards


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT/'assets/mc_hook.sqlite'
VERSION = re.compile(r'(?<![\d.])(?:1\.(?:1\d|2[01])|2[6-9]\.\d+)(?:\.\d+)?(?!\d|\.[\dx*])')
LOADER = re.compile(r'(?<![a-z])(neoforge|forge|fabric|quilt)(?![a-z])')
WORDS = re.compile(r'[a-z_][a-z_0-9]+|[一-鿿]{2,}')


def sources():
    refs = ROOT/'references'
    return [ROOT/'SKILL.md', *sorted(refs.rglob('*.md'), key=Path.as_posix),
            *sorted((refs/'experience/systems').glob('*.tsv'), key=Path.as_posix)]


def fingerprint(paths):
    digest = sha256()
    digest.update(card_id('owner', 'section', 2).encode() + b'\0')
    for path in [*paths, ROOT/'scripts/mc_index.py', ROOT/'scripts/mc_recall/cards.py']:
        digest.update(path.relative_to(ROOT).as_posix().encode() + b'\0')
        digest.update(sha256(path.read_bytes().replace(b'\r\n', b'\n')).digest())
    return digest.hexdigest()


def terms(title, summary, hints, body):
    weights = {}
    # 原文仍纳入版本和摘要哈希，权重 1–2 的正文片段从未进入查询，构建时不再展开。
    for text, weight in ((summary, MIN_WEIGHT), (title.split(' · ')[-1], 7), (hints, 9)):
        for word in WORDS.findall(text.casefold()):
            if word.isascii():
                weights[word] = weight + 1
            else:
                for n in range(2, 5):
                    for i in range(len(word)-n+1):
                        weights[word[i:i+n]] = weight + (n == 4)
    for hint in hints.casefold().split():
        weights[hint] = 10
    return weights


def experience(decision, boundary, test):
    return f'{decision} 边界：{boundary} 验证：{test}'


def plain(text):
    text = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', text)
    return ' '.join(text.replace('<br>', ' ').replace('`', '').replace('**', '').strip(' |').split())


def sections(path):
    title = path.stem
    heading = ''
    lines = []
    fence = None
    content = path.read_text(encoding='utf8').splitlines()
    start = content.index('---', 1) + 1 if content[:1] == ['---'] else 0
    for number, raw in enumerate(content[start:], start+1):
        line = raw.strip()
        if line.startswith(('```', '~~~')):
            fence = None if fence == line[:3] else line[:3]
        elif fence or not line or line.startswith(('<!--', '---', '|---')):
            continue
        elif re.match(r'^#{1,6} ', raw):
            if lines:
                yield title, heading, lines
                lines = []
            if raw.startswith('# '):
                title, heading = plain(raw[2:]), ''
            else:
                heading = plain(raw.lstrip('# '))
        else:
            lines.append((number, line))
    if lines:
        yield title, heading, lines


def markdown(path):
    reference = 'community' in path.parts or 'atlas' in path.parts or 'frameworks' in path.parts
    priority = 9 if path.name == 'SKILL.md' or path.name.startswith('agent-') else 6
    found = False
    for title, heading, lines in sections(path):
        label = f'{title} · {heading}' if heading else title
        fields = dict(line.split('：', 1) for _, line in lines if '：' in line)
        if '线索' in fields and 'experience' in path.parts:
            yield lines[0][0], heading, experience(fields['判断'], fields['边界'], fields['验证']), 10, fields['线索'], ''
            found = True
            continue
        if reference:
            body = ' '.join(plain(line) for _, line in lines)
            sentence = next((s for s in re.findall(r'[^。]+。', body) if 10 <= len(s) <= 180
                             and '|' not in s and not re.fullmatch(r'\s*\S+ · [0-9a-f]{40}。', s)), '')
            summary = f'查阅「{label}」，按目标版本源码核对入口和调用关系。'
            if sentence:
                summary = f'{label}：{sentence}'
            yield lines[0][0], label, summary, 2, '', body
            found = True
            continue
        for number, line in lines:
            if path.name == 'SKILL.md' and line.startswith('Skill version:'):
                continue
            text = plain(re.sub(r'^(?:[-*]|\d+[.)])\s+', '', line))
            if len(text) < 10 or text.endswith(('：', ':')) or re.fullmatch(r'[ |:-]+', text):
                continue
            if line.startswith('|'):
                if line == lines[0][1] or re.fullmatch(r'[ |:-]+', line):
                    continue
                text = f'{heading or title}：{text}'
            if len(text) > 280:
                text = re.split(r'(?<=。)|(?<=\.) ', text, maxsplit=1)[0]
            if len(text) <= 280:
                yield number, label, text, priority, '', ''
                found = True
    if not found:
        yield 1, path.stem, f'查阅「{path.stem}」原文，按目标项目核对适用条件。', 1, '', ''


def records(paths):
    books, cards = system_cards(ROOT/'references/community')
    for path in paths:
        source = path.relative_to(ROOT).as_posix()
        if path.suffix == '.md':
            for row in markdown(path):
                yield source, source, *row
        else:
            for number, row in enumerate(path.read_text(encoding='utf8').splitlines(), 1):
                mod, line, *_ = row.split('\t')
                key = mod, int(line)
                hints, decision, boundary, test = cards[key].pop(0)
                yield mod, source, number, books[mod][int(line)], experience(decision, boundary, test), 10, ' '.join(hints), ''


def game_versions(source, scope):
    versions = VERSION.findall(source)
    if not versions:
        scope = re.sub(r'(?:heads/|head·|releases/|分支\s*)[\w./-]+', '', scope)
        versions = VERSION.findall(scope)
        explicit = re.findall(r'(?:minecraft(?: java)?|\bmc)\s*(' + VERSION.pattern + ')', scope)
        if explicit:
            versions = [v for v in versions if v in explicit or v.startswith(('1.20.', '1.21.', '26.'))]
    return ' '.join(sorted(set(versions)))


def populate(db, paths):
    db.executescript('''
        create table metadata(fingerprint text);
        create table cards(id text primary key, hash text, source text, line integer, title text,
                           summary text, priority integer, versions text, loaders text, hints text) without rowid;
        create index cards_by_source on cards(source);
        create table terms(term text, id text, weight integer, primary key(term, weight desc, id)) without rowid;
    ''')
    seen = set()
    positions = Counter()
    for owner, source, line, title, summary, priority, hints, body in records(paths):
        scope = (source + ' ' + title + ' ' + summary).casefold()
        versions = game_versions(source, scope)
        loaders = ' '.join(sorted(set(LOADER.findall(scope))))
        if not versions and (priority == 2 or re.search(r'(?<![A-Za-z])[A-Z][a-z]+[A-Z]\w*|[a-zA-Z_]\w*\(', summary)):
            versions = 'unknown'
        positions[owner, title] += 1
        content = f'{summary}\0{versions}\0{loaders}'
        if content in seen:
            continue
        seen.add(content)
        digest = sha256(f'{content}\0{hints}\0{body}'.encode()).hexdigest()
        key = card_id(owner, title, positions[owner, title])
        db.execute('insert into cards values(?,?,?,?,?,?,?,?,?,?)',
                   (key, digest, source, line, title, summary, priority, versions, loaders, hints.casefold()))
        # 经验按显式线索召回。系统分片保留词片发现能力，排序时复核完整线索。
        if hints and source.endswith('.md'):
            weights = dict.fromkeys(hints.casefold().split(), 10)
        else:
            weights = terms(title, summary.partition(' 边界：')[0], hints, body)
        db.executemany('insert into terms values(?,?,?)', ((term, key, weight) for term, weight in weights.items()))
    return len(seen)


def build():
    paths = sources()
    stamp = fingerprint(paths)
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=INDEX.parent, prefix=INDEX.name + '.', delete=False) as file:
        temp = Path(file.name)
    try:
        with closing(sqlite3.connect(temp)) as db, db:
            count = populate(db, paths)
            if stamp != fingerprint(sources()):
                raise ValueError('构建期间索引来源有更新，保存修改后重跑 python -X utf8 scripts/mc_index.py')
            db.execute('insert into metadata values(?)', (stamp,))
        for attempt in range(6):
            try:
                temp.replace(INDEX)
                break
            except PermissionError as error:
                if getattr(error, 'winerror', None) not in (5, 32, 33) or attempt == 5:
                    raise
                time.sleep(0.05 * 2**attempt)
        return count
    finally:
        temp.unlink(missing_ok=True)


def check():
    with closing(sqlite3.connect(INDEX.as_uri() + '?mode=ro', uri=True)) as db:
        if db.execute('select fingerprint from metadata').fetchone() != (fingerprint(sources()),):
            raise ValueError('索引已过期，在技能根目录运行 python -X utf8 scripts/mc_index.py 重建')
        return db.execute('select count(*) from cards').fetchone()[0]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='只检查索引是否为最新')
    args = parser.parse_args()
    try:
        print('cards:', check() if args.check else build())
    except (OSError, ValueError, sqlite3.Error) as error:
        parser.error(str(error))
