"""单次请求的只读倒排查询。只复用原始行；上下文、判据和分数不进入缓存。"""
import sqlite3
from time import perf_counter

from .cards import MIN_WEIGHT
from .terms import MEDIA


class Index:
    def __init__(self, db, deadline):
        self.db = db
        self.deadline = deadline
        self._postings = {}
        self._cards = {}
        self._media = None

    def check(self):
        if perf_counter() > self.deadline:
            raise TimeoutError

    def media(self):
        if self._media is None:
            self._media = tuple(self.db.execute('SELECT * FROM cards WHERE source=?', (MEDIA,)))
        return self._media

    def _batches(self, values, *, compound=False):
        # 按数据库能力拆分，不按领域顺序舍弃后面的委托。3.10 没有 getlimit，取保守默认值。
        if not values:
            return
        size = 500 if compound else 999
        if hasattr(self.db, 'getlimit'):
            size = min(size, self.db.getlimit(sqlite3.SQLITE_LIMIT_VARIABLE_NUMBER))
            if compound:
                size = min(size, self.db.getlimit(sqlite3.SQLITE_LIMIT_COMPOUND_SELECT))
        size = max(1, size)
        for offset in range(0, len(values), size):
            self.check()
            yield values[offset:offset + size]

    def _load(self, terms):
        # 每个词沿主键取自己的前 48 个候选，不能用全局 LIMIT 让高频词挤掉其他主题。
        missing = list(dict.fromkeys(term for term in terms if term not in self._postings))
        select = (f'SELECT * FROM (SELECT term,id,weight FROM terms WHERE term=? AND weight>={MIN_WEIGHT} '
                  'ORDER BY weight DESC, id LIMIT 48)')
        for batch in self._batches(missing, compound=True):
            self._postings.update((term, []) for term in batch)
            for term, key, weight in self.db.execute(' UNION ALL '.join([select] * len(batch)), batch):
                self._postings[term].append((key, weight))

    def candidates(self, queries):
        """候选按领域截断，实体按 ID 批读一次，顺序与条目在库中的物理位置无关。"""
        self._load(term for terms, _ in queries.values() for term in terms)
        selected = {}
        for domain, (terms, direct) in queries.items():
            scores = {}
            for term in terms:
                for key, weight in self._postings[term]:
                    scores.setdefault(key, {})[term] = weight
            keys = sorted(scores, key=lambda k: (-max(scores[k].values()), -len(direct.intersection(scores[k])), k))[:64]
            selected[domain] = {k: scores[k] for k in keys}
        missing = sorted({key for group in selected.values() for key in group if key not in self._cards})
        for batch in self._batches(missing):
            query = 'SELECT * FROM cards WHERE id IN (' + ','.join('?' * len(batch)) + ')'
            self._cards.update((row['id'], row) for row in self.db.execute(query, batch))
        for domain, group in selected.items():
            self.check()
            yield domain, ((self._cards[key], hits) for key, hits in group.items() if key in self._cards)
