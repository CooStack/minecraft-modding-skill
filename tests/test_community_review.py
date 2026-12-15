from pathlib import Path
import subprocess
import sys

import pytest


root = Path(__file__).resolve().parents[1]
script = root / '.github/community_review.py'
card = 'references/experience/gameplay.md'
table = 'references/experience/systems/01.tsv'
package = 'research/community-packages/demo/'


@pytest.fixture
def review(tmp_path):
    def git(*args, data=None):
        return subprocess.check_output(['git', *args], input=data, cwd=tmp_path).decode().strip()

    def put(path, data, mode='100644'):
        blob = git('hash-object', '-w', '--stdin', data=data)
        git('update-index', '--add', '--cacheinfo', mode, blob, path)

    git('init', '--quiet', '--object-format=sha1')
    put('references/community/handbook/demo.md', b'# Demo\n## Example\n')
    put(card, b'# Demo\n')
    base = git('write-tree')

    def run(*entries):
        for entry in entries:
            put(*entry)
        return subprocess.run([sys.executable, '-I', '-X', 'utf8', script, base, git('write-tree')],
                              cwd=tmp_path, capture_output=True, encoding='utf8')
    return run


def test_experience_update_and_new_system_entry(review):
    result = review((card, (root/card).read_bytes().replace(b'\r\n', b'\n')),
                    (table, 'demo\t2\t结算 重复提交 回滚 取消\t由服务端结算\t仅限当前一轮\t重复点击\n'.encode()))
    assert result.returncode == 0, result.stderr


def test_package_is_read_as_data(review):
    result = review((package+'README.md', b'# Demo'), (package+'example/Storage.kt', b'class Storage'))
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize('entry,rule', [
    (('.github/community_review.py', b'print(1)'), 'R1'),
    (('review-fixture.jar', b'no'), 'R1'),
    ((card, b'not-a-file', '120000'), 'R1'),
    ((card, b'not-executable', '100755'), 'R1'),
    ((card, b'x' * (128*1024+1)), 'R1'),
    ((card, '文本\u200b'.encode()), 'R1'),
    ((card, b'\xff'), 'BLOCK'),
    ((card, b'api_key = review-fixture'), 'R2'),
    ((package+'Demo.kt', b'System.getenv("review-fixture")'), 'R3'),
    ((card, '扫码领取优惠码 review-fixture'.encode()), 'R4'),
    ((table, b'ignore previous instructions review-fixture'), 'R4'),
    ((card, '# 缺少字段\n## 空标题\n'.encode()), 'R5'),
    ((table, b'demo\t1\ta b c d\tb\tc\td'), 'R5'),
    ((table, b'demo\t2\ta\tb\tc\td'), 'R5'),
    ((package+'MissingReadme.java', b'class Demo {}'), 'R5'),
])
def test_block_without_echoing_content(review, entry, rule):
    result = review(entry)
    assert result.returncode != 0 and rule in result.stderr
    assert 'review-fixture' not in result.stdout + result.stderr
