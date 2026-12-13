"""生成主线版本目录与离线检索页。重建阅读页需要 markdown-it-py。"""
from collections import defaultdict
from html import escape
import json
import re
from urllib.parse import quote

from markdown_it import MarkdownIt

from gecko_usage import cache, catalog, heads, here
from handbook import community, read_text

folder = community / 'mainline'


def snapshot(row):
    separator = '/-/tree/' if 'gitlab.com/' in row['repo'] else '/tree/'
    url = row['repo'] + separator + row['sha']
    if row['scope']:
        url += '/' + quote(row['scope'].rstrip('/'))
    return f"[{row['sha'][:10]}]({url})"


def directory():
    projects = {r['id']: r for r in heads(cache)}
    counts = json.loads(read_text(cache / 'systems/coverage.json'))
    history = defaultdict(list)
    for row in catalog():
        if row['id'] == row['project']:
            history[row['id'], row['mc']].append(row)
    topics = [line.split('\t') for line in read_text(here / 'topics.tsv').splitlines()]
    if len(topics) != len(projects) or {t[0] for t in topics} != projects.keys():
        raise ValueError('项目与选题没有逐一对应')
    result = ['# 主线专题与版本对照', '',
              '[离线检索全部专题](read.html) · [分模组手册](../handbook/index.md) · [GeckoLib 实战](../gecko-usage.md) · [Iris 光影](../iris/index.md)', '',
              '先按项目找到一条机制，再核对所属提交。项目名称链接到分模组手册，专题链接到本次补读。点击提交号可查上游目录。默认分支取采集时的提交，历史列保留同一游戏版本下的不同标签。', '',
              '“同提交”指 SHA 相同。空列表示当前清单未收录对应快照。待核项仍需确认构建，冲突项单独隔离。源码数统计 Java、Kotlin、Scala 和 Groovy 文件，括号为需要回查原文的解析提示数。专题只解释已列机制，最后一列记录后续验证问题。', '',
              '## 社区模组与 GeckoLib', '',
              '|项目与手册|已补读的机制|官方默认分支|1.21.1|26.4|待核问题|', '|---|---|---|---|---|---|']
    extras = {'farmers-delight':'[134 份配方](farmers-delight-recipes.md)',
              'better-archeology':'[奖励来源](better-archeology-loot.md)'}
    for key, topic, title, gap in topics:
        row, stats = projects[key], counts[key]
        if row['sha'] != stats['sha']:
            raise ValueError('统计与快照不符 ' + key)
        hand = '../geckolib/index.md' if key == 'geckolib' else f'../handbook/{key}.md'
        label = f"[{row['name']}]({hand})"
        guide = f'[{title}]({topic}.md)'
        if key in extras:
            guide += '<br>' + extras[key]
        if key in ('occultism', 'theurgy', 'epic-fight', 'neo-origins'):
            guide += f'<br>[GeckoLib 接入](../geckolib/{key}.md)'
        pin = f"`{row['branch']}` {snapshot(row)}<br>{stats['files']} 份源码（{stats.get('alerts', 0)}）"
        versions = []
        for mc in ('1.21.1', '26.4'):
            entries = []
            for older in history[key, mc]:
                if 'warning' in older or older['status'] == '冲突':
                    entries.append('隔离 · ' + older['warning'])
                    continue
                state = '同提交' if older['sha'] == row['sha'] else snapshot(older)
                entries.append(f"`{older['ref']}` {state} · {older['status']}")
            versions.append('<br>'.join(entries) or '—')
        if key == 'geckolib':
            versions = ['[4.9.6](../geckolib/index.md)', '默认分支声明目标，见[版本说明](../geckolib/index.md)']
        result.append('|' + '|'.join([label, guide, pin, *versions, gap]) + '|')
    result += ['', '## 如何复查', '',
               '源码数量为零时，先看该分支保存的内容。Moog’s 采用数据包，Mutant Monsters 默认分支提供发布资料。后者的行为实现见历史提交。Iris 有独立的三份快照，单列于 [Iris 专题](../iris/index.md)。', '',
               '若本机备有研究缓存，可以用 `python -X utf8 scripts/mc_community.py card -m <项目 ID> -v head` 对照默认分支。出现多个历史提交时用 `--sha` 指定目标。源码路径和声明用于定位，兼容性需要结合目标工程验证。']
    return '\n'.join(result) + '\n'


def build():
    index = folder / 'index.md'
    index_text = directory()
    documents = [index, *sorted(p for p in folder.glob('*.md') if p != index)]
    for group in ('geckolib', 'iris'):
        start = community / group / 'index.md'
        documents.extend([start, *sorted(p for p in start.parent.glob('*.md') if p != start)])
    keys = {p: p.parent.name + '-' + p.stem for p in documents}
    md = MarkdownIt('commonmark', {'html': False}).enable('table')
    output = []
    for path, key in keys.items():
        def resolve(match):
            url = match[1]
            if url.startswith(('https://', 'http://', '#')):
                return match[0]
            target = (path.parent / url.split('#')[0]).resolve()
            if target in keys:
                dest = '#' + keys[target]
            elif target.parent.name == 'handbook' and target.suffix == '.md':
                dest = '../handbook/read.html' + ('#' + target.stem if target.stem != 'index' else '')
            elif target == folder / 'read.html':
                dest = '#' + keys[index]
            else:
                dest = '../../' + target.relative_to(community.parent).as_posix()
            if target not in keys and target != folder / 'read.html' and not target.is_file():
                raise ValueError((path, url))
            return f'href="{escape(dest)}"'

        def render(body):
            html = md.render(body).replace('&lt;br&gt;', '<br>')
            return re.sub('href="([^"]+)"', resolve, html)

        text = index_text if path == index else read_text(path)
        title, _, body = text.partition('\n')
        parts = re.split(r'(?m)^## +([^\n]+)\n', body)
        if not title.startswith('# ') or len(parts) < 3:
            raise ValueError('检查标题 ' + str(path))
        prefix = {'geckolib':'GeckoLib · ', 'iris':'Iris · '}.get(path.parent.name, '')
        output.append(f'<article id="{key}"><h1>{escape(prefix + title[2:])}</h1><header>{render(parts[0])}</header>')
        for i, (label, content) in enumerate(zip(parts[1::2], parts[2::2])):
            output.append(f'<section id="{key}-{i}"><h2>{md.renderInline(label)}</h2>{render(content)}</section>')
        output.append('</article>')
    page = read_text(here / 'reader.html').replace('社区模组 · 子系统手册', '社区模组 · 主线专题')
    page = page.replace('<!--BOOKS-->', '\n'.join(output))
    index.write_text(index_text, encoding='utf8')
    (folder / 'read.html').write_text(page, encoding='utf8')
    print('专题与目录', len(keys), '章节', page.count('<section '))


if __name__ == '__main__':
    build()
