"""根据实拍来源、计划和观测分别核销动作力度与流畅性。"""
import json
import re

from . import digest, require
from .evidence import Check

if '.' in __package__:
    from ..visual_evidence import check_review
else:
    from visual_evidence import check_review


def capture_receipts(value):
    if isinstance(value, dict):
        if 'mediaId' in value:
            yield value
        for child in value.values():
            yield from capture_receipts(child)
    elif isinstance(value, list):
        for child in value:
            yield from capture_receipts(child)


def motion_source(media, paths, *, require_complete=True):
    # 本地原片按内容识别；归档回执按完整标识匹配，clip1 不能命中 clip10。
    marker = re.compile(rb'(?<![\w.-])' + re.escape(media.encode()) + rb'(?![\w.-])')
    found = None
    for path in paths:
        with path.open('rb') as stream:
            header = stream.read(32)
            if (header[4:8] == b'ftyp' or header.startswith((b'\x1aE\xdf\xa3', b'GIF8')) or
                    header[:4] == b'RIFF' and header[8:12] == b'AVI '):
                if media in (str(path), path.name):
                    found = digest(path)
            elif b'\0' not in header:
                if path.suffix.lower() == '.json':
                    stream.seek(0)
                    receipts = list(capture_receipts(json.load(stream)))
                    if receipts:
                        for receipt in receipts:
                            if receipt['mediaId'] == media:
                                if require_complete:
                                    require(receipt.get('coverage') != 'incomplete', '流畅性未验证，原片采集回执覆盖不完整：' + media)
                                found = found or media
                        continue
                stream.seek(0)
                for line in stream:
                    if marker.search(line) and line.strip() != media.encode():
                        # 单路原始回执的明确缺口不能被观测表中的 complete 覆盖。
                        if require_complete and line.count(b'mediaId') == 1:
                            require(not re.search(rb'\bcoverage"?\s*[:=]\s*"?incomplete\b', line, re.I),
                                    '原片采集回执覆盖不完整：' + media)
                        found = found or media
    require(found, '缺原片或包含该 media 标识的独立采集回执：' + media)
    return found


def validate(check: Check):
    row = check.row
    if row['status'] != 'PASS':
        return {}
    message = '游戏内动作须在 evidence 中附 motionPlan 和 motionRecords 指向的原帧计划与观测'
    plan = check.attachment('motionPlan', message)
    records = check.attachment('motionRecords', message)
    review = check_review(plan, records)
    # 已达标的旧 smooth 计划可复用；独立力度行不受其他流畅性行缺证影响。
    force = row['id'] == 'risk.force'
    ids = (review['force_ids'] if force else []) or review['motion_ids']
    require(ids and review['source'] == 'client', '力度须有实机 motion 原帧，流畅性须有 smooth 全段及关键段')
    blocked = [r for r in review['results'] if r['id'] in ids and r['id'] in review['blocking_ids']]
    require(not blocked, '动作原帧未通过：' + '；'.join(
        f"{r['id']} {r['status']} {'，'.join(r['gaps'])}" for r in blocked[:5]))
    # 媒体不能由手填的计划或观测自证。允许本地原片或可定位的采集回执。
    sources = [p for p in check.paths if p not in (plan, records)]
    media = {r['media'] for r in review['results'] if r['id'] in ids}
    clips = {motion_source(ref, sources, require_complete=not force) for ref in media}
    if check.needs_retest:
        used = {clip for r in check.state['history'] if r['id'] == row['id'] for clip in r.get('motionSources', [])}
        require(clips - used, '返修需新原片或新采集标识，不可复用旧记录')
    return dict(motionPlan=str(plan), motionRecords=str(records), motionSources=sorted(clips), motionIds=ids)
