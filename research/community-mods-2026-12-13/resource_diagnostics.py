"""只读检查资源图谱中的解码例外。需要 json5 与 Pillow。"""
from collections import Counter
import hashlib
import io
import json
import struct
from urllib.parse import quote
import zipfile
import zlib

import json5
from PIL import Image

from gecko_usage import verified_archive
from resource_links import snapshots, shard, readonly, cache, docs


def png(raw):
    if not raw.startswith(b'\x89PNG\r\n\x1a\n'):
        return '文件头异常', '缺少 PNG 签名'
    pos = 8
    chunks = [raw[:8]]
    errors = []
    while pos < len(raw):
        if len(raw) - pos < 12:
            return '块截断', f'偏移 {pos} 不足一个块'
        size, kind = struct.unpack_from('>I4s', raw, pos)
        end = pos + size + 12
        if end > len(raw):
            return '块截断', f'偏移 {pos} 的块声明长度超出文件'
        if zlib.crc32(raw[pos+4:end-4]) != int.from_bytes(raw[end-4:end], 'big'):
            errors.append(kind.decode('ascii', 'replace'))
        if kind != b'iCCP' or kind.decode('ascii') not in errors:
            chunks.append(raw[pos:end])
        pos = end
        if kind == b'IEND':
            break
    crc = '、'.join(errors) or '未发现'
    try:
        with Image.open(io.BytesIO(b''.join(chunks))) as im:
            im.load()
            size = f'{im.width} × {im.height}'
    except (ValueError, OSError, SyntaxError) as exc:
        return '像素读取仍失败', f'CRC 异常块 {crc}，{type(exc).__name__}'
    return '跳过损坏的颜色配置后可读', f'{size}，CRC 异常块 {crc}'


def inspect(path, raw):
    if not raw:
        return '空文件', '0 字节'
    if path.endswith('.png'):
        return png(raw)
    text = raw.decode('utf-8-sig')
    try:
        data = json5.loads(text)
        return 'JSON5 可读', f'顶层条目 {len(data)}'
    except ValueError:
        if '${' in text:
            return '含模板变量', '构建替换前的原件'
    try:
        _, offset = json.JSONDecoder().raw_decode(text.lstrip())
        return '根值后有额外内容', f'尾部 `{text.lstrip()[offset:].strip()[:16]}`'
    except json.JSONDecodeError as exc:
        return '仍需查原文', f'严格解析在 {exc.lineno} 行 {exc.colno} 列停止'


def main():
    results, counts, hashes = [], Counter(), set()
    for row in snapshots(False):
        with readonly(shard(row)) as db:
            paths = db.execute("select path from resource where issue like 'JSONDecodeError:%' or issue like 'OSError:%' or issue like 'UnidentifiedImageError:%' order by path").fetchall()
        if not paths:
            continue
        repo = row['repo'] + ('/-' if 'gitlab.com/' in row['repo'] else '')
        with zipfile.ZipFile(verified_archive(cache, row)) as archive:
            names = {p.partition('/')[2]: p for p in archive.namelist()}
            for path, in paths:
                raw = archive.read(names[path])
                hashes.add(hashlib.sha256(raw).digest())
                status, detail = inspect(path, raw)
                counts[status] += 1
                link = f"{repo}/blob/{row['sha']}/{quote(path)}"
                results.append(f"|{row['id']} · `{row['sha'][:10]}`|[{path}]({link})|{status}|{detail}|")
    text = ['# 资源原件为什么打不开', '',
            f'从[资源图谱](../resource-map.md)逐项复查 {len(results)} 条解码异常，按原件 SHA-256 去重后有 {len(hashes)} 种内容。相同的空文件也只计一种。以下按提交和路径分别列出，未改动原件或原索引。', '',
            '## 怎样判断还能读取哪些信息', '',
            'JSON5 允许注释和尾逗号。宽松解析能读出字段时，仍需核对目标加载器的语法要求。带构建变量的元数据应回到打包环节核实。根值后多出的字符原样记录，再查上游解析器如何处理尾随内容。', '',
            'PNG 先检查分块边界和 CRC，再在内存副本中跳过校验失败的 iCCP 颜色配置块，由 Pillow 重新解码。成功后可恢复像素和尺寸，缺失的颜色配置可能影响显示色彩。IDAT 保存压缩的图像数据，校验失败时保留原始错误。实际加载和色彩表现需在目标游戏中核对。', '',
            *[f'- {key} · {n} 条' for key, n in counts.most_common()], '',
            '## 按上游路径查询', '', '|项目与提交|原件|诊断|复查结果|', '|---|---|---|---|', *sorted(results)]
    (docs / 'mainline/resource-diagnostics.md').write_text('\n'.join(text) + '\n', encoding='utf8')
    print(counts, len(results), len(hashes))


if __name__ == '__main__':
    main()
