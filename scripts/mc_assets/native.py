"""只读识别原始资产、资源文件和公开工具回执；不接管编辑器或执行项目代码。"""
from __future__ import annotations

import json
import math
import os
from pathlib import Path, PureWindowsPath
import re
import stat
import struct
import zlib

from .store import relative, require


_PRIVATE = {'.pixel-bench', '.guide', '.git'}
_SKIP = _PRIVATE | {'__pycache__', '.cache', '.gradle', '.idea', 'node_modules'}
_BUILD = {'build', 'target', 'out', 'run', 'runs'}
_PART = re.compile('[a-z0-9_.-]+')
_IMAGE = ('.png', '.png.mcmeta', '.jpg', '.jpeg', '.tga', '.webp', '.bmp', '.svg')
_PROJECT = ('.bbmodel', '.pixel.json', '.psd', '.psb', '.ase', '.aseprite', '.kra', '.xcf',
            '.blend', '.aep', '.aup', '.aup3', '.flp', '.als', '.rpp', '.logicx', '.prproj')
_PREVIEW = {'preview', 'previews', '预览'}
_EVIDENCE = {'evidence', '证据', '验收'}
_CATEGORIES = {
    'icons': 'icon', 'textures': 'texture', 'models': 'model', 'animations': 'animation',
    'gui': 'gui', 'ui': 'gui', 'sounds': 'sound', 'audio': 'sound', 'vfx': 'vfx',
    'references': 'reference', 'projects': 'project', 'shaders': 'shader',
    '图标': 'icon', '贴图': 'texture', '纹理': 'texture', '模型': 'model', '动画': 'animation',
    '界面': 'gui', '音效': 'sound', '特效': 'vfx', '参考': 'reference', '工程': 'project',
}


def _game_index(parts):
    if parts[0] == '@library':
        return None
    for i, part in enumerate(parts):
        if part.lower() in ('assets', 'data') and (not i or parts[i - 1].lower() in ('resources', 'generated')):
            return i
    return None


def _identifier(namespace, path):
    if all(_PART.fullmatch(p) and p not in ('.', '..') for p in [namespace, *path.split('/')]):
        return f'{namespace}:{path}'
    return ''


def game_image(logical):
    parts = relative(logical).split('/')
    i = _game_index(parts)
    return i is not None and parts[i] == 'assets' and logical.endswith(_IMAGE) and bool(resource_id(logical))


def resource_id(logical: str) -> str:
    """文件 ID 保留目录、扩展名和元数据后缀；不把同名注册项、客户端和服务端文件合并。"""
    try:
        parts = relative(logical).split('/')
    except ValueError:
        return ''
    i = _game_index(parts)
    if i is None or parts[i] not in ('assets', 'data') or len(parts) < i + 3:
        return ''
    return _identifier(parts[i + 1], '/'.join(parts[i + 2:]))


def _plain(info):
    return not (stat.S_ISLNK(info.st_mode) or getattr(info, 'st_file_attributes', 0) & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 0))


def _safe(path):
    # 逐层检查；resolve() 会先穿过被拒的联接点。硬链接也不作为可独立发布的文件。
    if '..' in path.parts or any(p.casefold() in _PRIVATE for p in path.parts):
        return False
    try:
        for parent in reversed(path.parents):
            if not _plain(parent.lstat()):
                return False
        info = path.lstat()
        return _plain(info) and (stat.S_ISDIR(info.st_mode) or (stat.S_ISREG(info.st_mode) and info.st_nlink == 1))
    except OSError:
        return False


def _files(base, *, exclude=None, project=False, managed=()):
    if not _safe(base) or not base.is_dir():
        return
    pending = [base]
    while pending:
        folder = pending.pop()
        with os.scandir(folder) as entries:
            for entry in sorted(entries, key=lambda e: e.name):
                path, name = Path(entry.path), entry.name.casefold()
                if name in _SKIP or path == exclude or (not project and folder == base and name == 'temp'):
                    continue
                if name.startswith('.') and not any(p.is_relative_to(path) for p in managed):
                    continue
                try:
                    info = entry.stat(follow_symlinks=False)
                except FileNotFoundError:
                    continue
                if not _plain(info):
                    continue
                if stat.S_ISDIR(info.st_mode):
                    if project and name in _BUILD and _game_index(path.relative_to(base).parts) is None:
                        continue
                    pending.append(path)
                # Windows 的 DirEntry.stat() 对普通文件也将 st_nlink 置零。
                elif stat.S_ISREG(info.st_mode) and (info.st_nlink or path.lstat().st_nlink) == 1:
                    yield path


def _config(path):
    try:
        if _safe(path) and path.is_file():
            value = json.loads(path.read_text(encoding='utf-8-sig'))
            if isinstance(value, dict):
                return value
    except (OSError, ValueError, RecursionError):
        pass
    return {}


def _kind(name, folders, category=None):
    if category:
        return category
    if name.endswith(('.animation.json', '.animations.json', '.animation.json5')) or 'animations' in folders:
        return 'animation'
    if name.endswith(('.bbmodel', '.geo.json', '.glb', '.gltf', '.obj', '.fbx')) or folders & {'geo', 'models', 'blockstates', 'items'}:
        return 'model'
    if name == 'sounds.json' or name.endswith(('.ogg', '.wav', '.flac', '.mp3', '.m4a', '.opus', '.aiff')) or 'sounds' in folders:
        return 'sound'
    if folders & {'shaders', 'post_effect'} or name.endswith(('.glsl', '.vsh', '.fsh', '.frag', '.vert', '.gsh', '.csh', '.comp')):
        return 'shader'
    if folders & {'gui', 'ui', 'hud'}:
        return 'gui'
    if folders & {'particle', 'particles', 'vfx'}:
        return 'vfx'
    if folders & {'icon', 'icons'} or ('textures' in folders and 'item' in folders):
        return 'icon'
    if name.endswith(_PROJECT):
        return 'project'
    if name.endswith(_IMAGE) or 'textures' in folders:
        return 'texture'
    if name.endswith(('.mp4', '.webm', '.mov', '.gif', '.mkv')):
        return 'video'
    return 'data' if name.endswith(('.json', '.mcmeta', '.mcfunction', '.nbt')) else 'file'


def _managed_file(path, name, base):
    # assetRoot 可与整个资产库重叠。仅按托管目录结构辨认，不把其他图标、预览或同名导出认作原稿。
    parts = path.relative_to(base).parts
    if name.endswith('.bbmodel'):
        return True
    if len(parts) == 3 and parts[1].casefold() == 'textures' and name.endswith('.png'):
        return True
    return len(parts) == 2 and name == parts[0].casefold() + '.animation.json'


def discover(root: Path, library: Path):
    """只报告候选；按路径分别保留同名文件、不同源集、旧贴图和另存副本。"""
    root = root.absolute()
    library = (root / library).absolute()
    if not _safe(root):
        return
    managed = {root / 'blockbench-assets'}
    config = root / 'blockbench.config.json'
    if _safe(config) and config.stat().st_size <= 16384:
        try:
            folder = relative(_config(config).get('assetRoot'))
            if not _SKIP.intersection(folder.casefold().split('/')):
                managed.add(root / folder)
        except ValueError:
            pass
    categories = _config(root / '.mod-assets.json').get('categories')
    mapping = {}
    if isinstance(categories, dict):
        for kind, folder in categories.items():
            try:
                if re.fullmatch('[a-z][a-z0-9_.-]*', kind):
                    mapping[library / relative(folder)] = kind
            except ValueError:
                continue

    def row(path, role, kind, rid=''):
        return dict(path=str(path), role=role, type=kind, resourceId=rid)

    for base in (root, library):
        is_project = base == root
        for path in _files(base, exclude=library if is_project else None, project=is_project, managed=managed):
            rel = path.relative_to(base)
            name = path.name.casefold()
            folders = set(p.casefold() for p in rel.parts[:-1])
            i = _game_index(rel.parts) if is_project else None
            if i is not None:
                dirs = {p.casefold() for p in rel.parts[i + 2:-1]}
                kind = 'data' if rel.parts[i].lower() == 'data' else _kind(name, dirs)
                yield row(path, 'export', kind, resource_id(rel.as_posix()))
            elif any(path.is_relative_to(folder) and _managed_file(path, name, folder) for folder in managed):
                yield row(path, 'native', _kind(name, set()))
            elif not is_project or (any(path.is_relative_to(folder) for folder in managed) and
                                    name.endswith(_IMAGE + ('.gif', '.animation.json'))):
                category = next((mapping[p] for p in path.parents if p in mapping), None)
                if not category and len(rel.parts) > 1:
                    category = _CATEGORIES.get(rel.parts[0].casefold())
                if folders & _EVIDENCE:
                    role = 'evidence'
                elif folders & _PREVIEW or re.search(r'(?:^|[._-])preview(?:\.|$)', name):
                    role = 'preview'
                elif folders & {'deliveries', 'exports', '交付', '导出'}:
                    role = 'export'
                else:
                    role = 'source'
                yield row(path, role, _kind(name, folders, category))


def _json(path):
    def invalid(value):
        raise ValueError('JSON 含非法数字：' + value)

    def number(text):
        value = float(text)
        return value if math.isfinite(value) else invalid(text)

    return json.loads(path.read_text(encoding='utf-8-sig'), parse_constant=invalid, parse_float=number)


def _texture(value):
    if not isinstance(value, str):
        return ''
    ns, sep, path = value.partition(':')
    if not sep:
        ns, path = 'minecraft', ns
    return _identifier(ns, 'textures/' + path + '.png')


def provides(candidate, logical):
    """Atlas outputs are sprite references, not necessarily standalone files."""
    rid = resource_id(logical).partition(':')[2]
    if not rid.startswith('atlases/') or not rid.endswith('.json'):
        return []
    try:
        data = _json(candidate)
    except (OSError, ValueError, RecursionError):
        return []
    result = set()
    sources = data.get('sources') if isinstance(data, dict) else None
    for source in sources if isinstance(sources, list) else ():
        if not isinstance(source, dict):
            continue
        kind = str(source.get('type', '')).removeprefix('minecraft:')
        if kind == 'paletted_permutations' and _texture(source.get('palette_key')):
            textures, palette = source.get('textures'), source.get('permutations')
            if isinstance(textures, list) and isinstance(palette, dict):
                for base in textures:
                    for suffix, target in palette.items():
                        if _texture(base) and _texture(target):
                            result.add(_texture(f"{base}{source.get('separator', '_')}{suffix}"))
        elif kind == 'single' and _texture(source.get('resource')):
            result.add(_texture(source.get('sprite')))
        elif kind == 'unstitch' and _texture(source.get('resource')) and isinstance(source.get('regions'), list):
            result.update(_texture(r.get('sprite')) for r in source['regions'] if isinstance(r, dict))
    return sorted(result - {''})


def references(candidate: Path, logical: str) -> list[str]:
    """只按已知文件字段解析；不猜注册表 ID、资源覆盖顺序和未知加载器的路径。"""
    rid = resource_id(logical)
    if not rid:
        return []
    if rid.endswith('.mcmeta'):
        return [rid.removesuffix('.mcmeta')]
    path = rid.split(':', 1)[1]
    if not path.endswith('.json') or not (path == 'sounds.json' or path.startswith(
            ('models/', 'blockstates/', 'items/', 'particles/', 'font/', 'atlases/'))):
        return []
    parts = relative(logical).split('/')
    if parts[_game_index(parts)] != 'assets' or not _safe(candidate.absolute()):
        return []
    try:
        obj = _json(candidate)
    except (ValueError, OSError, RecursionError):
        return []
    if not isinstance(obj, dict):
        return []
    found = set()

    def add(value, folder, suffix):
        if not isinstance(value, str) or value.startswith('#'):
            return
        namespace, sep, value = value.partition(':')
        if not sep:
            namespace, value = 'minecraft', namespace
        if not _identifier(namespace, value):
            return
        if not value.startswith(folder + '/') or not value.endswith(suffix):
            value = f'{folder}/{value}{suffix}'
        found.add(f'{namespace}:{value}')

    def values(key):
        seq = obj.get(key)
        return seq if isinstance(seq, list) else []

    if path == 'sounds.json':
        for event in obj.values():
            if isinstance(event, dict) and isinstance(event.get('sounds'), list):
                for item in event['sounds']:
                    if isinstance(item, dict):
                        item = item.get('name') if item.get('type', 'file') == 'file' else None
                    add(item, 'sounds', '.ogg')
    elif path.startswith(('models/', 'blockstates/', 'items/')):
        if path.startswith('models/'):
            add(obj.get('parent'), 'models', '.json')
            if isinstance(obj.get('textures'), dict):
                for texture in obj['textures'].values():
                    add(texture, 'textures', '.png')
        # 只沿模型选择分支下钻，避免把描述、谓词或扩展元数据中同名的 model 当作资源。
        if path.startswith('models/'):
            stack = values('overrides')[:]
        elif path.startswith('blockstates/'):
            stack = list(obj['variants'].values()) if isinstance(obj.get('variants'), dict) else []
            stack.extend(v.get('apply') for v in values('multipart') if isinstance(v, dict))
        else:
            stack = [obj]
        while stack:
            node = stack.pop()
            if isinstance(node, list):
                stack.extend(node)
            elif isinstance(node, dict):
                add(node.get('model'), 'models', '.json')
                if node.get('type') in ('minecraft:special', 'special'):
                    add(node.get('base'), 'models', '.json')
                if path.startswith('items/'):
                    stack.extend(node.get(k) for k in ('model', 'models', 'cases', 'entries', 'fallback', 'on_true', 'on_false'))
    elif path.startswith('particles/'):
        for item in values('textures'):
            add(item, 'textures/particle', '.png')
    elif path.startswith('font/'):
        for provider in values('providers'):
            if isinstance(provider, dict) and provider.get('type') in ('bitmap', 'minecraft:bitmap'):
                add(provider.get('file'), 'textures', '')
    elif path.startswith('atlases/'):
        for source in values('sources'):
            if isinstance(source, dict) and source.get('type') in ('single', 'minecraft:single', 'unstitch', 'minecraft:unstitch'):
                add(source.get('resource'), 'textures', '.png')
            if isinstance(source, dict) and source.get('type') in ('paletted_permutations', 'minecraft:paletted_permutations'):
                add(source.get('palette_key'), 'textures', '.png')
                if isinstance(source.get('textures'), list):
                    for name in source['textures']:
                        add(name, 'textures', '.png')
                if isinstance(source.get('permutations'), dict):
                    for palette in source['permutations'].values():
                        add(palette, 'textures', '.png')
    return sorted(found)


def _take(stream, size):
    data = stream.read(size)
    require(len(data) == size, '文件被截断')
    return data


def _rows(header):
    # 每条扫描线占 1 个滤波字节和向上取整的像素位。隔行 PNG 按 Adam7 各遍分别计算。
    width, height, depth, mode, compression, filtering, interlace = struct.unpack('>IIBBBBB', header)
    depths = {0: (1, 2, 4, 8, 16), 2: (8, 16), 3: (1, 2, 4, 8), 4: (8, 16), 6: (8, 16)}
    require(0 < width < 2**31 and 0 < height < 2**31 and depth in depths.get(mode, ()) and
            not compression and not filtering and interlace in (0, 1), 'PNG 头字段无效')
    bits = depth * {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[mode]
    passes = ((0, 0, 8, 8), (4, 0, 8, 8), (0, 4, 4, 8), (2, 0, 4, 4),
              (0, 2, 2, 4), (1, 0, 2, 2), (0, 1, 1, 2)) if interlace else ((0, 0, 1, 1),)
    for x, y, dx, dy in passes:
        if x < width:
            size = ((width - x + dx - 1) // dx * bits + 7) // 8
            for _ in range(y, height, dy):
                yield size


def _png(stream):
    require(_take(stream, 8) == b'\x89PNG\r\n\x1a\n', 'PNG 签名无效')
    decoder = zlib.decompressobj()
    rows = None
    remaining = 0
    indexed = palette = started = finished = False
    while True:
        length, tag = struct.unpack('>I4s', _take(stream, 8))
        require(length < 2**31 and re.fullmatch(b'[A-Za-z]{4}', tag), 'PNG 块无效')
        if rows is None:
            require(tag == b'IHDR' and length == 13, 'PNG 缺失 IHDR')
        else:
            require(tag != b'IHDR', 'PNG 重复 IHDR')
        if tag == b'PLTE':
            require(not started and not palette and 0 < length <= 768 and not length % 3, 'PNG 调色板无效')
            palette = True
        if tag == b'IDAT':
            require(not finished and (not indexed or palette), 'PNG 数据块次序无效')
            started = True
        elif started:
            finished = True
        checksum = zlib.crc32(tag)
        left = length
        while left:
            block = _take(stream, min(left, 65536))
            left -= len(block)
            checksum = zlib.crc32(block, checksum)
            if tag == b'IHDR':
                rows = _rows(block)
                indexed = block[9] == 3
            if tag != b'IDAT':
                continue
            while block:
                raw = decoder.decompress(block, 65536)
                require(not decoder.unused_data, 'PNG 含多余压缩流')
                block = decoder.unconsumed_tail
                i = 0
                while i < len(raw):
                    if not remaining:
                        remaining = next(rows, None)
                        require(remaining is not None and raw[i] <= 4, 'PNG 扫描线无效')
                        i += 1
                    used = min(len(raw) - i, remaining)
                    remaining -= used
                    i += used
        require(checksum == int.from_bytes(_take(stream, 4), 'big'), 'PNG 块校验失败')
        if tag == b'IEND':
            require(not length and decoder.eof and not remaining and next(rows, None) is None and not stream.read(1),
                    'PNG 图像不完整或末尾有多余数据')
            return


# Ogg 的 CRC 使用高位优先、零初值，不是 PNG 的直接 CRC 值。
_REVERSE = bytes(int(f'{i:08b}'[::-1], 2) for i in range(256))


def _ogg(stream, vorbis):
    streams = {}
    while header := stream.read(27):
        require(len(header) == 27 and header[:5] == b'OggS\0' and header[5] <= 7, 'Ogg 页头无效')
        flag, serial, seq = header[5], header[14:18], int.from_bytes(header[18:22], 'little')
        lacing = _take(stream, header[26])
        payload = _take(stream, sum(lacing))
        page = header[:22] + bytes(4) + header[26:] + lacing + payload
        crc = zlib.crc32(page.translate(_REVERSE), 0xffffffff) ^ 0xffffffff
        require(crc.to_bytes(4, 'big').translate(_REVERSE) == header[22:26], 'Ogg 页校验失败')
        expected, packets, partial, ended = streams.get(serial, (0, 0, b'', False))
        require(not ended and seq == expected and bool(flag & 2) == (serial not in streams) and
                bool(flag & 1) == bool(partial), 'Ogg 流的起点、页序或续包标志错误')
        pos = 0
        for size in lacing:
            partial = (partial + payload[pos:pos + size])[:30]
            pos += size
            if size == 255:
                continue
            if vorbis and packets < 3:
                require(partial.startswith(bytes([1 + 2 * packets]) + b'vorbis'), '游戏声音须使用 Ogg Vorbis')
                if not packets:
                    require(len(partial) == 30 and partial[7:11] == bytes(4) and partial[11] and
                            int.from_bytes(partial[12:16], 'little') and partial[29] & 1, 'Vorbis 标识包无效')
            packets += 1
            partial = b''
        streams[serial] = (seq + 1, packets, partial, bool(flag & 4))
    require(streams and all(end and not part and count >= (4 if vorbis else 1)
                            for _, count, part, end in streams.values()), 'Ogg 未完整结束或缺少音频数据')


def _riff(stream, size, wave):
    magic, length, kind = struct.unpack('<4sI4s', _take(stream, 12))
    require(magic == b'RIFF' and kind == (b'WAVE' if wave else b'WEBP') and length + 8 == size, 'RIFF 类型或长度无效')
    align = frames = 0
    while stream.tell() < size:
        tag, length = struct.unpack('<4sI', _take(stream, 8))
        end = stream.tell() + length + length % 2
        require(end <= size, 'RIFF 数据块被截断')
        if wave and tag == b'fmt ':
            require(length >= 16, 'WAV 缺格式字段')
            codec, channels, rate, _, align, bits = struct.unpack('<HHIIHH', _take(stream, 16))
            require(channels and rate and align and (codec not in (1, 3) or (bits and align == channels * ((bits + 7) // 8))),
                    'WAV 采样参数无效')
        if tag in ((b'data',) if wave else (b'VP8 ', b'VP8L', b'ANMF')):
            frames += length
        stream.seek(end)
    require(frames and (not wave or (align and not frames % align)), '缺少完整 WAV 采样或 WebP 图像数据')


def _gif(stream):
    def table(flags):
        if flags & 128:
            _take(stream, 6 << (flags & 7))

    magic, w, h, flags = struct.unpack('<6sHHB2x', _take(stream, 13))
    require(magic in (b'GIF87a', b'GIF89a') and w and h, 'GIF 文件头无效')
    table(flags)
    images = 0
    while (tag := _take(stream, 1)) != b';':
        if tag == b',':
            width, height, flags = struct.unpack('<4xHHB', _take(stream, 9))
            require(width and height, 'GIF 帧为空')
            table(flags)
            require(2 <= _take(stream, 1)[0] <= 8, 'GIF 编码位数无效')
            images += 1
        else:
            require(tag == b'!', 'GIF 块无效')
            _take(stream, 1)
        length = _take(stream, 1)[0]
        require(tag != b',' or length, 'GIF 帧缺少数据')
        while length:
            _take(stream, length)
            length = _take(stream, 1)[0]
    require(images and not stream.read(1), 'GIF 无画面或含尾随数据')


def _integer(value, minimum=0):
    return type(value) is int and minimum <= value <= 2**53 - 1


def _json_format(obj, name, game, sound_table):
    if name.endswith('.bbmodel'):
        meta = obj.get('meta') if isinstance(obj, dict) else None
        require(isinstance(meta, dict) and meta.get('format_version') and meta.get('model_format') and
                isinstance(obj.get('elements'), list), 'Blockbench 工程缺格式字段或元素数组')
    elif name.endswith('.pixel.json'):
        doc = obj.get('document') if isinstance(obj, dict) else None
        require(isinstance(doc, dict) and obj.get('type') == 'ai-pixel-bench' and obj.get('version') == 1 and
                doc.get('format') == 1 and _integer(doc.get('width'), 1) and _integer(doc.get('height'), 1) and
                isinstance(doc.get('layers'), list) and doc['layers'] and isinstance(doc.get('frames'), list) and
                isinstance(doc.get('frameOrder'), list) and len(doc['frameOrder']) == len(doc['frames']) + 1 and
                doc.get('frame') in doc['frameOrder'], '分层画稿缺工程、图层或帧信息')
    elif sound_table:
        require(isinstance(obj, dict) and all(isinstance(event, dict) and isinstance(event.get('sounds'), list)
                                             for event in obj.values()), 'sounds.json 需要事件到声音列表的映射')
    elif name.endswith('.mcmeta'):
        require(isinstance(obj, dict), '资源元数据须为 JSON 对象')
        if name.endswith('.png.mcmeta') and 'animation' in obj:
            anim = obj['animation']
            require(isinstance(anim, dict) and all(_integer(anim.get(k, 1), 1) for k in ('width', 'height', 'frametime'))
                    and isinstance(anim.get('interpolate', False), bool) and isinstance(anim.get('frames', []), list),
                    '纹理动画尺寸、帧时长或帧列表无效')
            for frame in anim.get('frames', []):
                require(_integer(frame) or (isinstance(frame, dict) and _integer(frame.get('index')) and
                        _integer(frame.get('time', 1), 1)), '纹理动画帧索引或时长无效')
    elif game and isinstance(obj, dict):
        meta = obj.get('meta')
        require(not (obj.get('type') == 'ai-pixel-bench' and 'document' in obj) and
                not (isinstance(meta, dict) and 'model_format' in meta and 'elements' in obj),
                '不能将原生工程改名后发布到游戏资源')


def validate_file(candidate: Path, logical: str, role: str) -> None:
    """按发布目标而非临时副本名检查；未知格式保留原字节，加载器语义另验。"""
    require(role in ('source', 'native', 'export', 'preview', 'evidence'), '文件职责无效')
    parts = relative(logical).split('/')
    lower = [p.casefold() for p in parts]
    name = lower[-1]
    require(not _PRIVATE.intersection(lower), '不能登记私有工作目录')
    i = _game_index(parts)
    game = i is not None or (parts[0] != '@library' and 'resources' in lower[:-1])
    if i is not None:
        require(resource_id(logical), f'游戏文件应使用小写命名空间和有效资源路径：{logical}')
    if game:
        require(role == 'export', '游戏资源目录只允许正式导出')
        start = i + 2 if i is not None else lower.index('resources') + 1
        # Legitimate GUI assets can be named preview or cache. Use the registered role and actual format.
        require(not (_SKIP - {'temp'}).intersection(lower[start:-1]) and
                not name.endswith(_PROJECT + ('.bak', '.tmp', '.temp', '.swp', '.part', '.cache', '.lock', '~')),
                '不能把工程、临时文件、预览或缓存发布到游戏资源')
    try:
        require(_safe(candidate.absolute()) and candidate.is_file(), '需要独立普通文件，不能经过链接或工具私有目录')
        size = candidate.stat().st_size
        require(size, '文件为空')
        if name.endswith(('.json', '.mcmeta', '.bbmodel', '.gltf')):
            sound_table = i is not None and parts[i] == 'assets' and parts[i + 2:] == ['sounds.json']
            _json_format(_json(candidate), name, game, sound_table)
        elif name.endswith(('.png', '.ogg', '.wav', '.webp', '.gif', '.jpg', '.jpeg', '.glb')):
            with candidate.open('rb') as stream:
                if name.endswith('.png'):
                    _png(stream)
                elif name.endswith('.ogg'):
                    _ogg(stream, i is not None and parts[i + 2] == 'sounds')
                elif name.endswith('.gif'):
                    _gif(stream)
                elif name.endswith(('.jpg', '.jpeg')):
                    require(_take(stream, 3) == b'\xff\xd8\xff' and size > 16, 'JPEG 文件头无效')
                    stream.seek(-2, os.SEEK_END)
                    require(stream.read() == b'\xff\xd9', 'JPEG 缺结束标记')
                elif name.endswith('.glb'):
                    magic, version, total = struct.unpack('<4sII', _take(stream, 12))
                    require(magic == b'glTF' and version in (1, 2) and total == size and total > 20, 'GLB 头或长度无效')
                else:
                    _riff(stream, size, name.endswith('.wav'))
    except (OSError, RecursionError, zlib.error, struct.error, ValueError) as exc:
        raise ValueError(f'{logical}：{exc}') from exc


def _text(value):
    require(isinstance(value, str) and value.strip() == value and value and value.isprintable() and
            not re.search(r'(?i)\b(?:bearer\s+|sk-[\w-]{16,}|gh[pousr]_|github_pat_|[\w-]*(?:token|secret|key|password)=)|://', value),
            '原生记录需要非空标识，不可携带授权信息或 URL')
    return value


def _check_record(data):
    pending, seen = [data], set()
    while pending:
        child = pending.pop()
        if not isinstance(child, (dict, list)) or id(child) in seen:
            continue
        seen.add(id(child))
        if isinstance(child, dict):
            for name in child:
                require(isinstance(name, str) and not re.search(
                    r'(?:token|secret|pass(?:word|wd)|authorization|cookie|credentials?|apikey|privatekey|accesskey|resumekey|writekey|^key|^auth)$',
                    re.sub('[^a-z]', '', name.casefold())), '原生记录禁止保存密钥或令牌，只提取公开字段')
            pending.extend(child.values())
        else:
            pending.extend(child)


def _confirmed(packet):
    require(isinstance(packet, dict) and all(packet.get(k, True) is True for k in ('ok', 'success')) and
            not any(packet.get(k) for k in ('error', 'isError', 'partial', 'queued', 'fragment', 'candidateId', 'candidate', 'dryRun', 'plan'))
            and packet.get('outcome', 'CONFIRMED') == 'CONFIRMED', '请使用正式成功回执，预演、候选或未完成操作不可代替')


def _sha(value):
    require(isinstance(value, str) and re.fullmatch('[a-fA-F0-9]{64}', value), '回执 SHA-256 无效')
    return value.lower()


def _path(value, *, absolute=False):
    value = _text(value).replace('\\', '/')
    prefix = PureWindowsPath(value).anchor.replace('\\', '/') if absolute else ''
    rest = relative(value[len(prefix):])
    require('.pixel-bench' not in rest.casefold().split('/'), '画板原稿须按公开工程 ID 关联')
    return prefix + rest


def _saved(files):
    require(isinstance(files, list) and files, '回执缺少文件清单')
    result = []
    for f in files:
        require(isinstance(f, dict), '文件回执须含 path、sha256')
        entry = dict(path=_path(f.get('path'), absolute=True), sha256=_sha(f.get('sha256')))
        if 'bytes' in f:
            require(_integer(f['bytes'], 1), '导出字节数无效')
            entry['bytes'] = f['bytes']
        if 'codec' in f:
            entry['codec'] = _text(f['codec'])
        result.append(entry)
    require(len({f['path'] for f in result}) == len(result), '回执存在重复文件')
    return result


def _media(packet, project, revision):
    state = packet.get('state_after', packet)
    _confirmed(state)
    rows = [state, *(state[k] for k in ('record', 'timeline', 'attachment') if isinstance(state.get(k), dict))]
    result = {}
    for row in rows:
        for name, legacy in (('mediaId', 'media_id'), ('originalMediaId', 'original_media_id'), ('recordId', 'record_id')):
            for key in (name, legacy):
                if row.get(key) is not None:
                    value = _text(row[key])
                    require(result.setdefault(name, value) == value, '媒体归档标识冲突')
        for key in ('frames', 'droppedIntervals', 'gameTick', 'frameCount'):
            if key in row and not (key == 'frames' and isinstance(row[key], list)):
                require(_integer(row[key]), '媒体回执的帧数或时标无效')
                result[key] = row[key]
        for key in ('actualFPS', 'durationMs'):
            value = row.get(key)
            if value is not None:
                require((_integer(value) or (type(value) is float and math.isfinite(value) and value >= 0)), '媒体时长或帧率无效')
                result[key] = value
        coverage = row.get('coverage')
        if isinstance(coverage, dict):
            coverage = coverage.get('status')
        if coverage is not None:
            require(result.setdefault('coverage', _text(coverage)) == coverage, '媒体覆盖状态冲突')
    if 'sha256' in state:
        result['sha256'] = _sha(state['sha256'])
    if 'targetRevision' in state:
        result['targetRevision'] = _text(state['targetRevision'])
    require(project in (result.get('mediaId'), result.get('originalMediaId')), '媒体归档与登记的项目不一致')
    require(revision in (project, result.get('recordId'), result.get('sha256'), state.get('targetRevision')),
            '版本须来自该媒体的实际归档标识、录制标识、目标版本或文件摘要')
    return result


def normalize_native(data: dict) -> dict:
    """只存可重查的原生标识、版本和少量公开回执字段；不以转述回执代替工具验收。"""
    require(isinstance(data, dict), 'native 应为对象')
    _check_record(data)
    _confirmed(data)
    tool, project, revision = _text(data.get('tool')), _text(data.get('project')), data.get('revision')
    if tool == 'pixel_bench':
        require(re.fullmatch(r'[a-zA-Z0-9_-]{1,64}', project) and not re.fullmatch(
            r'(?i:con|prn|aux|nul|com\d|lpt\d|__proto__|constructor|prototype)', project) and _integer(revision),
            '画板请用工程短 ID 和当前非负整数 revision')
    elif tool == 'blockbench':
        require(re.fullmatch(r'[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}', project) and
                isinstance(revision, str) and re.fullmatch('[1-9][0-9]*', revision),
                'Blockbench 请用工程 UUID 和 bb_inspect 的 revision 字符串')
    elif not _integer(revision):
        _text(revision)
    result = dict(tool=tool, project=project, revision=revision)
    if 'source' in data:
        result['source'] = _path(data['source'])
    if 'outputs' in data:
        require(isinstance(data['outputs'], list), 'outputs 请列出相对路径')
        result['outputs'] = [_path(p) for p in data['outputs']]
    if 'files' in data and data['files'] != []:
        result['files'] = _saved(data['files'])
    if 'receipt' not in data:
        return result
    receipt = data['receipt']
    _confirmed(receipt)
    raw = receipt.get('structuredContent', receipt)
    _confirmed(raw)
    for row in (receipt, raw):
        for key in ('tool', 'project', 'revision'):
            if key in row:
                require(type(row[key]) is type(result[key]) and row[key] == result[key], '原生回执工具、项目或版本不符')
    if tool == 'minecraft_mcp':
        result['receipt'] = _media(raw, project, revision)
        return result
    require('project' in raw and 'revision' in raw, '原生回执缺少项目或版本')
    clean = dict(project=project, revision=revision)
    if 'ok' in raw:
        clean['ok'] = True
    if 'files' in raw and raw['files'] != []:
        if tool == 'pixel_bench':
            require(raw.get('plan') is False, '请提供 plan:false 的画板正式导出回执')
            clean['plan'] = False
        clean['files'] = _saved(raw['files'])
    if tool == 'blockbench':
        details = raw.get('data', raw)
        require(isinstance(details, dict), 'Blockbench 回执 data 应为对象')
        if 'assets' in raw:
            require(isinstance(raw['assets'], list), '托管资产须为路径数组')
            clean['assets'] = [_path(p, absolute=True) for p in raw['assets']]
        if 'savePath' in details:
            clean['savePath'] = _path(details['savePath'], absolute=True)
            require(not clean.get('assets') or clean['savePath'] in clean['assets'], '工程保存位置与托管清单不符')
        if 'saved' in details:
            if isinstance(details['saved'], bool):
                clean['saved'] = details['saved']
            else:
                files = _saved(details['saved'])
                require(clean.setdefault('files', files) == files, 'Blockbench 导出回执冲突')
    if 'files' in clean and 'files' in result:
        require(result['files'] == clean['files'], '文件摘要或路径与回执不符')
    result['receipt'] = clean
    return result
