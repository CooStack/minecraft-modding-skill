"""同一视觉委托内按对象和省略主语合并描述。"""
import re

from .terms import FLAT_ART, LOCAL_EDIT


def asset_parts(text):
    """同一题材的无主语续句连读；新对象、独立委托和句末断开。"""
    finish = r'(?:只|仅)(?:改|换|调整|修改|替换|重绘)(?:颜色|配色|色|贴图|纹理|木纹|材质|的)+'
    for sentence in re.split(r'[。；;!?！？\n]', text):
        group = ''
        for raw in re.split(r'[，,]', sentence):
            part = raw.strip()
            if not part:
                continue
            if group and not (re.match(r'太|过于|不够|只剩|显得|看[着来]|看起来|像是|看不[清见]', part)
                              or (FLAT_ART.search(group) and re.fullmatch(r'.{1,8}(?:不变|不动|保持原样)', part))
                              or re.fullmatch(finish, part)
                              or re.fullmatch(r'(?:(?:minecraft|mc|我的世界)\s*)?' + finish, group, re.I)):
                yield group
                group = ''
            group = group + '，' + part if group else part
        if group:
            yield group
            yield '。'


def surface_edit(part):
    """识别局部改色或更换纹理的分句。"""
    return ((LOCAL_EDIT.search(part) or re.search(r'替换|重绘|更换|重画', part)) and
            re.search(r'颜色|配色|改色|换色|重着色|贴图|纹理|木纹|recolou?r|textures?', part, re.I))
