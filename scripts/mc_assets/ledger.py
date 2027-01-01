"""每个交付任务独立存储；只有持有 review.lock 的审查入口可以提交。"""
from contextlib import closing, contextmanager
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
from tempfile import NamedTemporaryFile
import zlib

from .store import checked, code, flush_dir, require, stamp, write_json


APPLICATION_ID = int.from_bytes(b'MCRV', 'big')


def is_record(path):
    """按格式识别旧版本、异单和改名副本，不误拦其他工具生成的 SQLite 结果。"""
    with path.open('rb') as stream:
        head = stream.read(4096)
        if head.startswith(b'SQLite format 3\0'):
            # SQLite 文件头偏移 68 保存四字节大端 application_id。
            return int.from_bytes(head[68:72], 'big') == APPLICATION_ID
        if not head.removeprefix(b'\xef\xbb\xbf').lstrip().startswith(b'{'):
            return False
        if not any(key in head for key in (b'"root"', b'"blocked"', b'"database"', b'"checks"', b'"baseline"')):
            return False
        try:
            data = json.loads(head + stream.read())
        except (ValueError, RecursionError):
            return False
    return isinstance(data, dict) and ({'root', 'baseline', 'history', 'checksum'} <= data.keys() or
            data.get('database') == 'review.sqlite' and {'root', 'revision', 'checks'} <= data.keys())


def exists(folder):
    return (folder / 'review.sqlite').is_file() or (folder / 'review.json').is_file()


def require_new(folder):
    for name in ('review.sqlite', 'review.json'):
        require(not checked(folder, name).exists(), '不得覆盖既有审查，请使用 sync')


@contextmanager
def _connect(path, mode):
    try:
        with closing(sqlite3.connect(path.as_uri() + '?mode=' + mode, uri=True)) as db:
            db.execute('PRAGMA trusted_schema=OFF')
            with db:
                db.execute('BEGIN')
                yield db
    except sqlite3.Error as exc:
        raise ValueError(f'无法读写审查台账：{exc}') from exc


class _Sources:
    """基线绑定每份索引的摘要；只解压实际参与差异判断的文件。"""
    def __init__(self, db, hashes):
        self.db, self.hashes = db, hashes

    def get(self, name):
        if name not in self.hashes:
            return None
        row = self.db.execute('SELECT data FROM sources WHERE path=?', (name,)).fetchone()
        require(row and isinstance(row[0], bytes) and sha256(row[0]).hexdigest() == self.hashes[name],
                '台账源码索引异常：' + name)
        return json.loads(zlib.decompress(row[0]))


def _legacy(path):
    state = json.loads(path.read_bytes())
    require(isinstance(state, dict) and 'database' not in state, '缺少审查数据库，不能用摘要恢复台账')
    require('legacyDelivery' not in state and
            state.pop('checksum', None) == sha256(json.dumps(state, sort_keys=True).encode()).hexdigest(),
            '台账内容异常，请核对原始记录')
    return state


def _metadata(state):
    return {k: v for k, v in state.items() if k not in ('baseline', 'sources', 'history')}


def _matches_project(db, root, legacy_only):
    """只提前排除无关库；命中后仍按完整元数据、基线和历史校验，不能凭预筛授权。"""
    try:
        row = db.execute("SELECT json_extract(body, '$.root'), json_type(body, '$.legacyDelivery') "
                         "FROM review WHERE id=1").fetchone()
    except sqlite3.OperationalError:
        # 缺 JSON1 或数据库中的值不被它接受时，仍走原有的完整读取。
        return True
    if not row or not isinstance(row[0], str):
        return True
    if root is not None:
        require(Path(row[0]).resolve() == root, '验收台账异常或不属于本项目')
    return not legacy_only or row[1] is not None


class Ledger:
    def __init__(self, folder, db):
        self.folder, self.db = folder, db
        self.journal = sha256()

    def _history_line(self, body):
        # 按序绑定库中原始行。每次追加只需续算新行，不重新序列化已有历史。
        self.journal.update(body.encode() + b'\n')

    def load(self, root=None, *, legacy_only=False):
        db = self.db
        if db is None:
            state = _legacy(checked(self.folder, 'review.json'))
        else:
            require(db.execute('PRAGMA application_id').fetchone() == (APPLICATION_ID,) and
                    db.execute('PRAGMA user_version').fetchone() == (1,), '未知审查数据库版本')
            if (root is not None or legacy_only) and not _matches_project(db, root, legacy_only):
                return None
            row = db.execute('SELECT body, checksum FROM review WHERE id=1').fetchone()
            require(row, '缺少审查台账')
            state, self.checksum = json.loads(row[0]), row[1]
            require(isinstance(state, dict), '审查台账格式异常')
        if root is not None:
            require(Path(state['root']).resolve() == root, '验收台账异常或不属于本项目')
        if db is None:
            return state
        if legacy_only and 'legacyDelivery' not in state:
            return None

        baseline, hashes = {}, {}
        for name, digest, index_hash in db.execute('SELECT path, digest, source_hash FROM baseline'):
            baseline[name] = digest
            if index_hash is not None:
                hashes[name] = index_hash
        history = []
        for seq, body in db.execute('SELECT seq, body FROM history ORDER BY seq'):
            require(seq == len(history) and isinstance(body, str), '审查历史异常')
            self._history_line(body)
            history.append(json.loads(body))
        self.snapshot = stamp([baseline, hashes])
        self.count = len(history)
        require(stamp([self.snapshot, state, self.journal.hexdigest()]) == self.checksum and
                db.execute('SELECT count(*) FROM sources').fetchone() == (len(hashes),), '台账内容异常，请核对原始记录')
        return dict(state, baseline=baseline, sources=_Sources(db, hashes), history=history)

    def _create(self, state):
        db = self.db
        db.execute(f'PRAGMA application_id={APPLICATION_ID}')
        db.execute('PRAGMA user_version=1')
        db.execute('CREATE TABLE review(id INTEGER PRIMARY KEY CHECK(id=1), body TEXT NOT NULL, checksum TEXT NOT NULL)')
        db.execute('CREATE TABLE baseline(path TEXT PRIMARY KEY, digest TEXT, source_hash TEXT) WITHOUT ROWID')
        db.execute('CREATE TABLE sources(path TEXT PRIMARY KEY, data BLOB NOT NULL)')
        db.execute('CREATE TABLE history(seq INTEGER PRIMARY KEY, body TEXT NOT NULL)')
        hashes = {}
        for name, info in state.get('sources', {}).items():
            data = zlib.compress(code(info))
            hashes[name] = sha256(data).hexdigest()
            db.execute('INSERT INTO sources VALUES (?,?)', (name, data))
        baseline = state['baseline']
        require(hashes.keys() <= baseline.keys(), '源码索引缺少对应基线')
        db.executemany('INSERT INTO baseline VALUES (?,?,?)',
                       ((name, digest, hashes.get(name)) for name, digest in baseline.items()))
        self.snapshot, self.count, self.checksum = stamp([baseline, hashes]), 0, None
        self._update(state)

    def _update(self, state):
        body, history = _metadata(state), state['history']
        for seq in range(self.count, len(history)):
            line = code(history[seq]).decode()
            self.db.execute('INSERT INTO history(seq, body) VALUES (?,?)', (seq, line))
            self._history_line(line)
        checksum = stamp([self.snapshot, body, self.journal.hexdigest()])
        if self.checksum == checksum:
            return
        self.db.execute('INSERT INTO review VALUES (1,?,?) ON CONFLICT(id) DO UPDATE SET '
                        'body=excluded.body, checksum=excluded.checksum', (code(body).decode(), checksum))

    def save(self, state):
        if self.db is not None:
            self._update(state)
            return
        # 首建和迁移都先完整提交到同目录临时库。验证通过前，旧账仍是唯一可见版本。
        path = checked(self.folder, 'review.sqlite')
        with NamedTemporaryFile(dir=self.folder, prefix='review-', suffix='.tmp', delete=False) as file:
            temp = Path(file.name)
        try:
            with _connect(temp, 'rw') as db:
                Ledger(self.folder, db)._create(state)
            with _connect(temp, 'ro') as db:
                saved = Ledger(self.folder, db).load()
                index = saved.pop('sources')
                require(saved == {k: v for k, v in state.items() if k != 'sources'} and
                        all(index.get(k) == v for k, v in state.get('sources', {}).items()), '台账写入校验失败')
            require(not path.exists(), '任务已存在')
            temp.replace(path)
            try:
                flush_dir(self.folder)
            except OSError as exc:
                raise ValueError(f'台账已可见，目录持久化确认失败；请用 status 核实，勿重复提交：{exc}') from exc
        finally:
            temp.unlink(missing_ok=True)


@contextmanager
def opened(folder, *, writable=False):
    path = checked(folder, 'review.sqlite')
    if not path.exists():
        yield Ledger(folder, None)
        return
    require(path.is_file() and path.stat().st_nlink == 1, '审查数据库路径异常')
    with _connect(path, 'rw' if writable else 'ro') as db:
        yield Ledger(folder, db)


def read(folder, root=None, *, legacy_only=False):
    """资产流程只读已提交的台账，不建库、不升级、不加载源码索引。"""
    with opened(folder) as ledger:
        state = ledger.load(root, legacy_only=legacy_only)
        if state is not None:
            state.pop('sources', None)
        return state


def summary(folder, report):
    # 保留宿主已有的可读链接。候选通过不等于已发布，摘要始终显示普通交付条件。
    path = checked(folder, 'review.json')
    view = {k: report[k] for k in ('root', 'revision', 'counts', 'missing', 'blocked', 'pending')}
    view['database'] = 'review.sqlite'
    view['checks'] = {key: {k: row[k] for k in ('title', 'status', 'note') if k in row}
                      for key, row in report['checks'].items()}
    payload = code(view)
    if not path.exists() or path.stat().st_size != len(payload) or path.read_bytes() != payload:
        write_json(path, view)
