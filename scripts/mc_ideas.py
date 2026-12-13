"""检索人工研究卡，并把设计建议与上游观察分开呈现。"""
import argparse
import json
from pathlib import Path
import re

from mc_community import catalog, rank


def studies(root, version):
    if version == '1.21.1':
        yield from json.loads((root/'studies.json').read_text(encoding='utf8'))
    else:
        for path in sorted((root/'versions').glob('group-*.md')):
            sections = re.split(r'(?m)^##\s+([^\n]+)\n',path.read_text(encoding='utf8'))
            for heading,body in zip(sections[1::2],sections[2::2]):
                yield {'id':heading.strip(' `'), 'comparison':body.strip()}


def matches(phrase, row, card):
    if not phrase:
        return 1
    text = ' '.join(str(v) for k,v in card.items() if k!='sources').casefold()
    terms = phrase.casefold().split()
    return sum(rank(row,t) + 5*(t in text) + 10*(t in card.get('topic','')) for t in terms)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('phrase', nargs='?', default='')
    ap.add_argument('-v','--version',required=True,choices=['1.21.1','26.4'])
    ap.add_argument('-m','--mod')
    ap.add_argument('--focus',choices=['flow','extension','texture','model','animation','idea','test','sources','all'])
    ap.add_argument('--limit',type=int,default=4)
    ap.add_argument('--json',action='store_true')
    a = ap.parse_args()
    if not (a.mod or a.phrase) or not 1 <= a.limit <= 44:
        ap.error('指定检索词或 -m，并将条数限制在 1 到 44')
    if a.version=='26.4' and a.focus not in (None,'all'):
        ap.error('26.4 仅提供版本对照，不能套用旧版专题')
    rows = [r for r in catalog() if r['mc']==a.version]
    root = Path(__file__).resolve().parents[1]/'references/community'
    results = []
    for card in studies(root,a.version):
        if a.mod and a.mod!=card['id']:
            continue
        row = next(r for r in rows if r['id']==card['id'] and r['sha'].startswith(card.get('sha','')))
        score = matches(a.phrase,row,card)
        if not score:
            continue
        data = dict(mod=row['id'],mc=row['mc'],status=row['status'])
        if 'comparison' in card:
            data.update(comparison=card['comparison'])
        else:
            data.update(sha=row['sha'][:12],topic=card['topic'])
            if a.focus=='all':
                data.update(card)
            elif a.focus:
                data[a.focus]=card[a.focus]
            else:
                data.update(flow=card['flow'],idea=card['idea'])
        results.append((score,data))
    for _,data in sorted(results,key=lambda item:-item[0])[:a.limit]:
        if a.json:
            print(json.dumps(data,ensure_ascii=False))
        else:
            print(' | '.join(f'{k}={v}' for k,v in data.items()))
    if not results:
        print('{"hits":0}' if a.json else '没有匹配的研究卡。可改用短关键词或查询源码图谱。')


if __name__=='__main__':
    main()
