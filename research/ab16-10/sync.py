"""记录本次像素实验的版本和安装校验结果。"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

version = sys.argv[1]
dest = Path(sys.argv[2]).resolve()
validator = Path(sys.argv[3]).resolve()
assert dest.name == 'minecraft-modding-guide' and (dest/'SKILL.md').exists()
entry = Path('SKILL.md')
agent = Path('agents/openai.yaml')
guide = Path('references/pixel-art.md')
no_reference = Path('references/pixel-art-no-reference.md')
old = re.search(r'Skill version: `([\d.]+)`', entry.read_text(encoding='utf8'))[1]
assert version == '4.15' or re.fullmatch(r'4\.14\.\d+',version)
for f, count in [(entry,2),(agent,1)]:
    text = f.read_text(encoding='utf8')
    assert text.count(old) == count
    f.write_text(text.replace(old,version),encoding='utf8',newline='\n')
python = [sys.executable,'-X','utf8']
subprocess.run(python+[str(validator),'.'],check=True)
subprocess.run(python+['-m','pytest','tests/test_mc_pixels.py','-q'],check=True)
files = [entry]+[f for n in ('assets','agents','references','scripts') for f in Path(n).rglob('*') if f.is_file() and '__pycache__' not in f.parts]
hashes = {f: hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
for f in (entry,agent,guide,no_reference):
    shutil.copyfile(f,dest/f)
for f in files:
    assert hashlib.sha256((dest/f).read_bytes()).hexdigest()==hashes[f],f
for f in (entry,agent):
    assert f'我已知道这是一个MC项目 ({version})' in (dest/f).read_text(encoding='utf8')
subprocess.run(python+[str(validator),str(dest)],check=True)
record = dict(version=version, matched=len(files), guide=hashes[guide], no_reference=hashes[no_reference], entry=hashes[entry], agent=hashes[agent])
with Path(__file__).with_name('versions.jsonl').open('a',encoding='utf8') as log:
    print(json.dumps(record),file=log)
print(version,len(files),hashes[guide][:12])
