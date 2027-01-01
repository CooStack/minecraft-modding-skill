"""区分听感、创作、听评和程序接入。"""
import re

# 排除“合成感应器”等实际合成动作，保留同句的其他配方线索。
SYNTHETIC_TONE = re.compile(r'合成感(?!应|知)')
SOUND_SYNTHESIS = re.compile(r'合成(?=(?:的)?(?:音效|音频|声音|提示音|声效))|(?<=音效)合成|(?<=音频)合成|(?<=声音)合成')
RUBBER_TWANG = r'弹橡皮筋|橡皮筋(?:弹(?!力|性)响?|味|音效|声)'
SOUND_SEARCH = re.compile(r'(?:上网|网上|联网)(?:搜(?:索)?|找|查找)|(?:搜(?:索)?|找)(?!不到).{0,18}(?:素材|录音|采样)')
SOUND_REPLACE = re.compile(r'补(?:个|一|上|齐|充)|替换|换掉|换个|重做')
SOUND_LISTEN = re.compile(r'听一下|听听|验收|审查|审核|审听|测听|试听|听评|盲听|\breview\b')
SOUND_IMPRESSION = re.compile(rf'{RUBBER_TWANG}|电子音|像发动机|弹拨感|拨弦感')
SOUND_LOOKUP = re.compile(rf'(?:(?:minecraft|mc|我的世界|音效|声音|音色|听感|误听|共用声源|旁通|{SOUND_IMPRESSION.pattern})[\s、，,]*)+', re.I)
SOUND_REVIEW = (
    rf'听一下|听听|{RUBBER_TWANG}|'
    r'(?:怎么|又|还|总是|老是|全|都)+(?:听着|听起来)?(?:变成|成了|像(?!素)|是(?=.{0,8}(?:音|声|弹拨|拨弦|橡皮筋|发动机)))|弹拨感|拨弦感|'
    r'试听|听评|盲听|听感|爆音|削波|刺耳|糊成|听不清|盖住|遮蔽|接缝|相消|破音|音画不同步|单薄|太薄|塑料感|听起来|'
    r'听不(?:太)?出|误听|(?:没(?:有)?|缺(?:少|乏)?)(?:力度|重量感?|低音|低频|材质感|距离感|空间感)|'
    rf'{SYNTHETIC_TONE.pattern}|(?:回声|混响)太(?:大|重|强|长)|(?:和|跟|与)画面不(?:符|搭|合|匹配|协调)|'
    r'同质化|听着像|听上去|不好听|听着不对|太闷|太尖|(?:声|声音|音效|音色|音频|声效|提示音)的?像素感太强|'
    r'(?:尾音|结尾|收尾)(?:怎么|太|直接|突然|就)*(?:生硬|没声|断掉|消失)')
SOUND_SIMILARITY = r'(?:全都?|都)?(?:像(?=[^素\s，。；！？])|太像|一样|一模一样|分不清|太怪)'
SOUND_EDIT = re.compile(r'调(?!用)|修改?|改|优化|缩短|延长|增强|减弱|重做')
SOUND_DESCRIPTION = rf'(?:但是?|可是|不过)?(?:有点?|很)?(?:{SOUND_REVIEW}|听着|结尾|收尾|尾音|像(?!素))'
SOUND_SOURCE = r'[一-鿿]?(?![无静噪的])[一-鿿]声|[一-鿿]响(?<!影响)'


def sound_parts(text):
    """保留紧跟声源的省略主语听感；遇到新对象、接入动作或句号即分开。"""
    text = re.sub(r'[，,]\s*', lambda m: ' ' if re.compile(SOUND_DESCRIPTION).match(text, m.end()) else m[0], text)
    return re.split(r'[，。；,;!！?？\n]|并且?(?=在|接入|注册|播放|调用|触发|添加|实现|设置)', text)


def lexical_text(text):
    """音频合成和配方合成是不同动作。"""
    return SOUND_SYNTHESIS.sub(' ', SYNTHETIC_TONE.sub(' ', text))


def sources(positive, terms):
    hits = list(terms)
    if SOUND_LOOKUP.fullmatch(positive.strip()):
        hits.extend(SOUND_IMPRESSION.findall(positive))
    # 专业词由词典提供；只有拟声名词的末字出现时才需按听感补充声源。
    if '声' not in positive and '响' not in positive:
        return hits
    for part in sound_parts(positive):
        if not (any(cue.search(part) for cue in (SOUND_LISTEN, SOUND_EDIT, SOUND_SEARCH, SOUND_REPLACE)) or re.search(SOUND_REVIEW, part)
                or re.search(r'设计|制作|做|创作|合成|配(?!置|方|色)|声\s*' + SOUND_SIMILARITY, part)):
            continue
        for match in re.finditer(SOUND_SOURCE, part):
            tail = part[match.end():]
            if tail and not (re.match(r'完全|变体|素材|里有|中有|怎么样|是否|[的和与、并太听没缺都像\s]', tail) or re.match(SOUND_DESCRIPTION, tail)):
                continue
            if match[0].endswith('声') and re.match(r'像(?:和|与|宽度|位置|偏|居中|调|设|$)', tail):
                continue
            hits.append(match[0])
    return list(dict.fromkeys(hits))


def sound_cues(text, terms, review):
    """区分制作、听评与程序接入。用同一任务里的声音对象和动作共同判断。"""
    if not terms:
        return []
    if review and any(SOUND_IMPRESSION.fullmatch(t) for t in terms):
        return terms
    for clause in sound_parts(text):
        part = re.sub(rf'(?:声音|音效|音频|提示音|声效|{SOUND_SOURCE})的?(?:图标|贴图|字幕|翻译|文件名|注册名)', '', clause)
        subject = next((t for t in terms if (re.search(rf'(?<![a-z0-9_]){re.escape(t)}(?![a-z0-9_])', part)
                                            if t.isascii() else t in part)), None)
        if not subject:
            continue
        if re.search(r'(?:只|仅)(?:修改?|调整|修复|更新)?[^，。；,;\n]*?(?:配置文件|文件路径|注册(?:路径|名|标识)|事件映射|字幕|翻译|图标|贴图)', part):
            continue
        if re.search(r'(?:只|仅)(?:调|改|设置|修改|调整).*(?:播放距离|衰减距离|播放音量|播放次数)', part):
            continue
        listening = SOUND_LISTEN.search(part)
        if not review and listening and re.search(r'(?:只|仅)做.{0,10}(?:试听|盲听|听评)|(?:听听|听一下|试听|盲听|听评).{0,8}做的', part):
            continue
        # “希望像”给出的是目标；“又像”才表示已有版本的误读。
        desired = re.search(rf'(?:希望|想要|设计|做出|做成|制作|保留|有意).{{0,18}}(?:像(?!素)|弹拨感|拨弦感)|'
                            rf'(?:做|配|需要|想要|保留|模仿|模拟|设计|创作).{{0,16}}(?:{RUBBER_TWANG})', part)
        if desired and not listening and not re.search(r'误听|又像|不像|太像|不希望|不想要|不需要|别有|去掉|消除|避免|重做', part):
            if review:
                continue
            return list(dict.fromkeys([subject, desired[0]]))
        if review:
            action = re.search(SOUND_REVIEW, part) or next((m for t in terms if (m := re.search(re.escape(t)+r'\s*'+SOUND_SIMILARITY, part))), None)
        else:
            part = SYNTHETIC_TONE.sub(' ', part)
            action = re.search(r'拟音|混音|音效库|音响设计|(?:音效|声音|音频)(?:设计|创作|制作|合成|分层|素材)|\bfoley\b', part)
            if not action and not re.search(r'注册|路径|接入|接口|代码|事件|报错|故障', part):
                action = SOUND_SEARCH.search(part) or SOUND_REPLACE.search(part)
            if not action and SOUND_EDIT.search(part):
                action = re.search(r'起音|尾音|余响|音色|质感|节奏|音高|包络|层次|混响|瞬态|低频|高频|主重音|材质|声像(?!素)|立体声宽度', part)
            if not action:
                action = re.search(r'(?:制作|设计|创作|合成|做)(?![^，。；]*?(?:注册|代码|接口|配置|路径|事件))[^，。；]*?(?:触发|播放)(?:时)?的(?:[一二两三四五六七八九十几多\d]+[段套组个种])?(?:音效|声音|提示音|声效)$', part.strip())
        # 排除已有声音事件的注册、播放和字幕维护。
        if not action and not re.search(r'注册|接入|引用|播放|广播|字幕|翻译|路径|接口|调用|代码|事件|触发|\b(?:register|play)\b', part):
            action = listening if review else re.search(r'设计|制作|创作|做(?!验收|审查|审核|听评|检查|测试)|合成|重制|(?<!匹)配(?!置|方|色|比|套|表|额)|\b(?:design|create|make)\b', part)
        if action:
            return list(dict.fromkeys([subject, action[0]]))
    return []
