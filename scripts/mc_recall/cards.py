"""卡片的稳定身份与来源。构建索引不需要加载召回规则或宿主适配。"""
from hashlib import sha256


# 普通正文只作核对依据，检索从摘要、标题或手写线索起算。旧索引仍需在读取时按相同下限裁剪。
MIN_WEIGHT = 4


def card_id(owner, title, ordinal=1):
    return sha256(f'{owner}\0{title}\0{ordinal}'.encode()).hexdigest()[:12]


def system_cards(root):
    books = {}
    for path in sorted((root/'handbook').glob('*.md')):
        if path.stem!='index':
            books[path.stem] = {i:s[3:].strip() for i,s in enumerate(path.read_text(encoding='utf8').splitlines(),1)
                                if s.startswith('## ')}
    cards = {}
    for file in sorted((root.parent/'experience/systems').glob('*.tsv')):
        for pos,row in enumerate(file.read_text(encoding='utf8').splitlines(),1):
            parts = row.split('\t')
            if len(parts)!=6 or not all(s.strip() for s in parts) or not parts[1].isdecimal():
                raise ValueError(f'{file.name}:{pos} 经验字段错误：用制表符分隔 6 个非空字段（模组 ID、标题行号、线索、判断、边界、验证），行号用十进制数字')
            mod,num,terms,decision,boundary,check = parts
            key = mod,int(num)
            if key[1] not in books.get(mod,{}):
                raise ValueError(f'{file.name}:{pos} 第二列应指向 handbook/{mod}.md 的二级标题行（从 1 计），当前为 {num}')
            cards.setdefault(key,[]).append((terms.casefold().split(),decision,boundary,check))
    if not cards:
        raise ValueError('references/experience/systems/*.tsv 中未读到经验记录')
    return books,cards
