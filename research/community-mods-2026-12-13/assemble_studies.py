"""合并分组研究结果，核对引用范围后发布两个阅读入口。"""
import argparse
import json
from pathlib import Path
import re
import zipfile

root = Path(__file__).resolve().parents[2]
cache = root/'research/community-cache'
out = root/'references/community'


def extract(path):
    text = path.read_text(encoding='utf8')
    for match in re.finditer(r'\{\s*"animation"\s*:', text):
        try:
            card, _ = json.JSONDecoder().raw_decode(text[match.start():])
        except json.JSONDecodeError:
            continue
        yield card


def validate(cards, rows):
    lookup = {r['id']:r for r in reversed(rows) if r['mc']=='1.21.1' and r['id']==r['project']}
    issues = []
    total = 0
    for card in cards:
        key = card['id']
        r = lookup[key]
        if card['sha']!=r['sha']:
            issues.append((key,card['sha'],r['sha']))
            continue
        with zipfile.ZipFile(cache/(r['sha']+'.zip')) as archive:
            paths = {e.filename.partition('/')[2]:e for e in archive.infolist() if not e.is_dir()}
            for ref in card['sources']:
                path,_,span = ref.partition(':')
                if path not in paths or not path.startswith(r['scope']):
                    issues.append((key,ref,'路径不符'))
                    continue
                if span:
                    length = len(archive.read(paths[path]).splitlines())
                    if not re.fullmatch(r'\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*',span) or any(not 1<=int(n)<=length for n in re.findall(r'\d+',span)):
                        issues.append((key,ref,length))
                total+=1
    print('cards',len(cards),'sources',total,'issues',issues)
    if issues or len(cards)!=len(lookup) or {c['id'] for c in cards}!=set(lookup):
        raise SystemExit('研究卡缺失或引用未核准')


if __name__=='__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('inputs',nargs='*',type=Path)
    args = ap.parse_args()
    rows = json.loads((out/'manifest.json').read_text(encoding='utf8'))
    cards = []
    for path in args.inputs or [out/'studies.json']:
        cards.extend(extract(path) if path.suffix=='.txt' else json.loads(path.read_text(encoding='utf8')))
    validate(cards,rows)
    if args.inputs:
        (out/'studies.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
        lines = ['# 社区模组设计案例 · 1.21.1','', '每个模组选取一个机制，按所列提交分析源码和资源。“原创变体”是设计提案，“待验场景”列出测试条件与预期结果。复用资源前须另核许可。','']
        for c in cards:
            row = next(r for r in rows if r['id']==c['id'] and r['sha']==c['sha'])
            base = row['repo']+('/-/blob/' if 'gitlab.com' in row['repo'] else '/blob/')+row['sha']+'/'
            lines.extend(['## '+row['name'],'',c['topic'],''])
            for field,label in [('flow','实现'),('extension','扩展边界'),('texture','纹理'),('model','模型'),('animation','动画与反馈'),('idea','原创变体'),('test','待验场景')]:
                lines.extend(['**'+label+'**：'+c[field],''])
            links=[]
            for ref in c['sources']:
                path,_,span=ref.partition(':')
                anchor='#L'+re.split('[-,]',span)[0] if span else ''
                links.append('['+path.split('/')[-1]+'](<'+base+path+anchor+'>)')
            lines.extend(['依据 `'+c['sha'][:12]+'`：'+'、'.join(links),''])
        (out/'ideas.md').write_text('\n'.join(lines),encoding='utf8')
