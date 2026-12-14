from hashlib import sha256
import json
import subprocess
import sys
from zipfile import ZipFile

import pytest

from scripts import build_evidence


def invoke(cold, warm, *args, code=0):
    result = subprocess.run([sys.executable, '-B', '-S', '-X', 'utf8', build_evidence.__file__, cold, warm, *args],
                            capture_output=True, encoding='utf8')
    assert result.returncode == code, result.stderr
    assert 'Traceback' not in result.stderr
    return result.stderr if code == 2 else result.stdout


@pytest.fixture
def builds(tmp_path):
    cold, warm = tmp_path / '冷.jar', tmp_path / '热.jar'
    with ZipFile(cold, 'x') as jar:
        jar.writestr('Main.class', b'old')
        jar.writestr('assets/old', b'old')
    return cold, warm


def test_same_bytes_require_distinct_inputs(builds):
    cold, warm = builds
    warm.write_bytes(cold.read_bytes())
    assert '两个独立产物' in invoke(cold, cold, code=2)
    assert '整包字节相同' in invoke(cold, warm)


@pytest.mark.parametrize('change', ['comment', 'order'])
def test_packaging_only_change_is_not_bit_identical(builds, change):
    cold, warm = builds
    with ZipFile(cold) as source, ZipFile(warm, 'x') as jar:
        entries = source.infolist()
        if change == 'comment':
            jar.comment = b'new'
        else:
            entries.reverse()
        for entry in entries:
            jar.writestr(entry, source.read(entry))
    data = json.loads(invoke(cold, warm, '--json', code=1))
    assert not data['identical'] and not data['differences']


def test_content_change_and_bounded_output(builds):
    cold, warm = builds
    with ZipFile(warm, 'x') as jar:
        jar.writestr('Main.class', b'new')
        for i in range(5):
            jar.writestr(f'assets/new{i}', b'added')
    assert '…' in invoke(cold, warm, code=1)
    diff = json.loads(invoke(cold, warm, '--json', code=1))['differences']
    assert len(diff) == 7
    assert diff['Main.class'] == dict(cold=sha256(b'old').hexdigest(), warm=sha256(b'new').hexdigest())
    assert diff['assets/old']['warm'] is None and diff['assets/new0']['cold'] is None


@pytest.mark.parametrize('kind', ['empty', 'duplicate', 'invalid'])
def test_rejects_ambiguous_or_broken_input(builds, kind):
    cold, warm = builds
    if kind == 'invalid':
        warm.write_bytes(b'not a jar')
    else:
        with ZipFile(warm, 'x') as jar:
            if kind == 'duplicate':
                jar.writestr('Main.class', b'old')
                with pytest.warns(UserWarning):
                    jar.writestr('Main.class', b'new')
    invoke(cold, warm, code=2)
