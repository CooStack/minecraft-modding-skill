"""手查和自动召回共用的证据强度、媒体适用性和反馈权重。"""
import json
import os

from .sound import sound_cues
from .terms import ASSET_MECHANISMS, GENERAL_CUES, MECHANISM_TAGS, MEDIA_DOMAINS, MEDIUM, TECHNICAL


def preferences():
    """仅使用主动提供的 [有用次数, 无用次数]。无反馈中立，小样本向 0 收缩。"""
    raw = os.getenv('MC_HOOK_FEEDBACK', '')
    if not raw or len(raw) > 16384:
        return {}
    try:
        pairs = json.loads(raw)
    except (ValueError, RecursionError):
        return {}
    bias = {}
    if isinstance(pairs, dict):
        for key, pair in pairs.items():
            if (isinstance(pair, list) and len(pair) == 2 and
                    all(type(n) is int and 0 <= n <= 10**9 for n in pair)):
                up, down = pair
                bias[key] = round((up - down) / (up + down + 2), 4)
    return bias


def recommendation(key, relevance, bias):
    # 反馈只在通过范围、版本和证据门槛后排序，不用展示次数代替喜好。
    preference = bias.get(key, 0)
    return dict(id=key, relevance=round(relevance, 2), bias=preference,
                score=round(relevance + 2 * preference, 2))


def independent_terms(terms):
    """「爆炸特效」和它包含的「特效」只计一次。"""
    ordered = sorted(set(terms), key=lambda t: (-len(t), t))
    return [t for i, t in enumerate(ordered) if not any(t in longer for longer in ordered[:i])]


def system_evidence(terms):
    cues = independent_terms(terms)
    return len(cues) >= 2 and bool(set(cues) - GENERAL_CUES)


def cue_score(terms):
    # 有界计分，避免扩写同义词或堆砌领域词挤掉其他委托。
    return sum(sorted((3 if t in MEDIUM else 4 + min(6, len(t)) for t in independent_terms(terms)), reverse=True)[:3])


def media_match(hints, text, words, direct):
    """手动和自动检索使用同一适用条件；匹配项只报告题面中的证据。"""
    if hints[0] in ('音效创作', '音效验收'):
        matched = sound_cues(text, direct.get('sound', ()), hints[0] == '音效验收')
        return ('sound', matched, cue_score(matched) + 7) if matched else None
    route = next((MECHANISM_TAGS[t] for t in hints if t in MECHANISM_TAGS), None)
    if route and route not in direct:
        return None
    actual = [t for t in hints if (t in words if t.isascii() else t in text)]
    if route:
        cues = direct[route]
        # 专项委托可以由关系识别（如“盾面出现涟漪”），但不能倒灌同卡上的其他宽泛词。
        matched = list(dict.fromkeys(cues))
        # 关系推断弱于直接命中；仅由媒介触发的补充检查排在通则之后。
        if not set(actual) & set(cues) and not set(cues) - MEDIUM:
            return route, matched, cue_score(matched)
        return route, matched, cue_score(matched) + (7 if set(actual) & set(cues) else 5)
    if not actual:
        return None
    if set(actual) <= {'旋转', '曲线', '回程', '停止', '重载', '多实例', '时长', '机器人', '木偶', '剪影', 'attack', 'loop', 'hold', 'instance', 'reload'}:
        return None
    # 短语还可能用于程序接入、翻译和数值规则。不能靠「悬停」「机器」之类的子串转到美术。
    if TECHNICAL.search(text) and not direct.keys() & ASSET_MECHANISMS and not set(actual) - MEDIUM:
        return None
    if 'sound' in direct and not direct.keys() & (MEDIA_DOMAINS - {'sound'}) and not set(actual) & set(direct['sound']):
        return None
    domain = next((d for d in direct if d in MEDIA_DOMAINS and set(direct[d]).intersection(actual)), None)
    if not domain:
        if not set(actual) - MEDIUM:
            return None
        # 精确的专业词可单独手查，但没有领域证据时不自动跨到另一类委托。
        domain = 'media'
    return domain, actual, cue_score(actual) + 3
