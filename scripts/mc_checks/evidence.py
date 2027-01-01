"""领取本次证据并核实独立性；物理工作稿只以逻辑路径记账。"""
from dataclasses import dataclass
from functools import cached_property
import json
from pathlib import Path
import re

from . import digest, file_path, proof_key, require
from .rules import recorded_binding

if '.' in __package__:
    from ..mc_assets import ledger
else:
    from mc_assets import ledger


@dataclass(frozen=True)
class Check:
    """一次核销中的一行。领域只返回要留存的字段，不能自行签发状态或写历史。"""
    state: dict
    row: dict
    folder: Path
    proof: dict[str, str]

    @cached_property
    def paths(self):
        """仅在要求独立依据时核实；缺证的失败或受阻记录照常保留。"""
        return independent(self.state, self.proof)

    @cached_property
    def previous(self):
        return next((r for r in reversed(self.state['history']) if r['id'] == self.row['id']), None)

    @cached_property
    def needs_retest(self):
        prior = self.previous
        return bool(prior and (prior['status'] != 'PASS' or prior.get('binding') != recorded_binding(self.state, prior)))

    def attachment(self, key, message):
        name = self.row.get(key)
        path = (self.folder / name).resolve() if isinstance(name, str) else None
        require(path in self.paths, message)
        return path


def intact(proof, hashes, state):
    for path, expected in proof.items():
        if path not in hashes:
            source = file_path(state, path)
            hashes[path] = digest(source) if source.is_file() else None
        if hashes[path] != expected:
            return False
    return True


def evidence_path(name, folder, state):
    path = (folder / name).resolve()
    root = Path(state['root'])
    key = path.relative_to(root).as_posix() if root in path.parents else name
    return file_path(state, key) if key in state['physical'] or key in state['owned'] and not path.exists() else path


def evidence(paths, folder, state):
    require(isinstance(paths, list), 'evidence 必须是文件路径列表')
    result = {}
    for name in paths:
        path = evidence_path(name, folder, state)
        require(path.is_file() and path.stat().st_size > 0, '证据缺失或为空：' + str(path))
        require(path not in (folder / 'review.sqlite', folder / 'review.json') and not ledger.is_record(path),
                '审查台账不能自证')
        result[str(path)] = digest(path)
    return result


def usable_artifact(path, *, entry=False, report=False):
    # 只排除明显空壳和说明文档；不假设测试框架、语言、目录或回执格式。
    if not report and path.suffix.lower() in {'.md', '.markdown', '.rst'}:
        return False
    with path.open('rb') as f:
        sample = f.read(65536).removeprefix(b'\xef\xbb\xbf').strip()
    if sample in {b'', b'{}', b'[]', b'null'} or report and sample.lower() in {
            b'pass', b'passed', b'ok', b'true', b'success', '通过'.encode()}:
        return False
    if path.suffix.lower() == '.json' and path.stat().st_size <= 65536:
        try:
            payload = json.loads(sample)
        except (ValueError, UnicodeError, RecursionError):
            return False
        if entry and isinstance(payload, dict) and 'steps' in payload:
            return bool(payload['steps'])
        return bool(payload)
    return True


def independent(state, proof):
    """A source file, the ledger, or a copy of either is not a test result."""
    # Reports may be produced inside the project. Exclude implementation files
    # and known deliveries, not an entire filesystem location.
    inputs = set(state['tracked']) | {name for paths in state['risks'].values() for name in paths}
    excluded = {state[group].get(k) for group in ('files', 'baseline') for k in inputs}
    paths = []
    for p, h in proof.items():
        path = Path(p)
        if h in excluded or path.suffix.lower() in {'.java', '.kt', '.kts', '.js', '.ts', '.py', '.scala', '.groovy'}:
            continue
        if not usable_artifact(path, report=True):
            continue
        with path.open('rb') as stream:
            sample = stream.read(65536).strip()
        if sample.startswith(b'{'):
            try:
                data = json.loads(sample)
            except ValueError:
                pass  # a partial read or stream, not necessarily one JSON document
            else:
                if isinstance(data, dict) and (data.keys() <= {'status', 'success', 'ok', 'passed'} or
                                               data.keys() == {'revision', 'results'} or {'checksum', 'history'} <= data.keys()):
                    continue
        paths.append(path)
    require(paths, '需独立结果或范围证据，不可仅附改动本身、台账、空文件或说明')
    return paths


def media(path, audio=False):
    with path.open('rb') as stream:
        header = stream.read(32)
    if header[4:8] == b'ftyp' or header.startswith(b'\x1aE\xdf\xa3'):
        return True
    if audio:
        return header.startswith((b'OggS', b'fLaC', b'ID3', b'\xff\xfb')) or header[8:12] == b'WAVE'
    return header.startswith((b'\x89PNG\r\n\x1a\n', b'GIF8', b'\xff\xd8\xff', b'BM')) or header[8:12] == b'WEBP'


def validate_media(check: Check):
    if check.row['status'] == 'PASS':
        ref = check.row.get('mediaId')
        audio = check.row['id'] == 'risk.audio'
        require(any(media(Path(p), audio=audio) for p in check.proof) or isinstance(ref, str) and ref.strip() and
                any(ref.encode() in (raw := p.read_bytes()) and raw.strip() != ref.encode() for p in check.paths),
                '须提供实际媒体或含可追溯 mediaId 的采集回执')
    return {}


def permission_block(check: Check):
    """An optional, evidence-bound stop reason; never discharges a check."""
    state, row, proof, folder = check.state, check.row, check.proof, check.folder
    block = row['permissionBlock']
    require(row['status'] in ('BLOCKED', 'FAIL') and isinstance(block, dict) and
            all(isinstance(block.get(k), str) and block[k].strip()
                for k in ('permission', 'noAlternative', 'evidence')),
            '仅确认缺权且无其他路径的受阻或失败项可填 permissionBlock：permission、noAlternative、evidence')
    permission = block['permission'].strip()
    require(len(permission) <= 48 and not re.search(r'[\r\n`]|[\\/]|\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-', permission),
            'permission 只写简短权限名称，不含路径、编号或日志')
    path = (folder / block['evidence']).resolve()
    require(str(path) in proof, '缺权依据须同时列入本项 evidence')
    independent(state, {str(path): proof[str(path)]})
    # Require affirmative evidence, rather than inferring denial from a failed
    # launch or from a missing boolean in an incomplete preflight response.
    require(path.stat().st_size <= 4 * 1024 * 1024, '请单独摘录相关授权字段及来源')
    try:
        data = json.loads(path.read_bytes())
    except (ValueError, RecursionError):
        data = None
    require(isinstance(data, dict), '请附授权回执或含来源的授权范围摘录（JSON）')
    receipt = data.get('receipt', data)
    if isinstance(receipt, dict):
        receipt = receipt.get('state_after', receipt)
    require(isinstance(receipt, dict) and receipt.get('phase') != 'discover'
            and receipt.get('nextAction') != 'request_mod' and receipt.get('readyToRun') is not True,
            '请核实操作授权，单独提供授权依据')
    grant = receipt.get('permissions')
    denied = (receipt.get('status') == 'server_denied' and isinstance(grant, dict)
              and grant.get('serverAuthorized') is False and grant.get('status') == 'denied')
    scoped = (receipt.get('permission') == permission and receipt.get('granted') is False
              and 'status' not in receipt and all(isinstance(receipt.get(k), str) and receipt[k].strip()
                                                  for k in ('source', 'scope')))
    require(denied or scoped, '需服务端拒绝回执或对应权限的来源、实际授权范围和未授权结论')
    return dict(permission=permission, noAlternative=block['noAlternative'].strip(), evidence=proof_key(state, str(path)))
