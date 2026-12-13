import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]


def read_cases(*args):
    result = subprocess.check_output([sys.executable,'-B','-X','utf8',str(root/'scripts/mc_ideas.py'),*args,'--json'],encoding='utf8')
    return [json.loads(s) for s in result.splitlines()]


def test_studies():
    cards=json.loads((root/'references/community/studies.json').read_text(encoding='utf8'))
    assert len(cards)==len({c['id'] for c in cards})==44
    assert all(c[k] for c in cards for k in 'topic flow extension texture model animation idea test sources'.split())
    assert 'animation' in read_cases('-m','create','-v','1.21.1','--focus','animation')[0]
    assert 'idea' in read_cases('堵塞','-v','1.21.1','--focus','idea')[0]
    assert read_cases('-m','create','-v','26.4')==[{'hits':0}]


def test_comparisons():
    rows=json.loads((root/'references/community/manifest.json').read_text(encoding='utf8'))
    expected={r['id'] for r in rows if r['mc']=='26.4'}
    results=read_cases('的','-v','26.4','--limit','44')
    assert all('comparison' in r and 'idea' not in r for r in results)
    for key in expected:
        assert read_cases('-m',key,'-v','26.4')[0]['mod']==key


def test_topics():
    result = read_cases('手持物消失', '-v', 'topics', '--limit', '1')[0]
    assert result['doc'] == 'geckolib/occultism.md'
    hits = read_cases('foliot_transporter arm_right', '-v', 'topics')
    assert any(h['doc'] == 'geckolib/tracks.md' and h['sources'] for h in hits)
    for hit in hits:
        lines = (root/'references/community'/hit['doc']).read_text(encoding='utf8').splitlines()
        assert 1 <= hit['line'] <= len(lines)
        assert hit['matched'] and hit['excerpt']
        assert all(url in lines[hit['line']-1] for url in hit['sources'])
    assert read_cases('no_match_3adc72bf', '-v', 'topics') == [{'hits':0}]
