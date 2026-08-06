#!/usr/bin/env python3
"""Build a local Minecraft 1.21.1 Mojang-mapped knowledge base.

This script indexes the full NeoForm/Mojang-named Minecraft source archive that is
resolved by a local mod workspace. It stores symbol metadata and routing docs, but
it does not copy the full Minecraft source or official mapping files into the KB.
The query script reads the local source zip and mapping files on demand.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import os
import re
import sqlite3
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable

MC_VERSION = "1.21.1"
DEFAULT_PROJECT_ROOT = Path(r"D:\java\mods\CooParticlesAPI-MultiPlatform")
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
KB_DIR = SKILL_DIR / "references" / "minecraft-1.21.1"
DATA_DIR = KB_DIR / "data"

SOURCE_ZIP_GLOBS = [
    ".gradle-user-home/caches/neoformruntime/intermediate_results/patch_*_output.zip",
    ".gradle-user-home/caches/neoformruntime/intermediate_results/transformSources_*_output.zip",
]

MAPPING_CANDIDATES = {
    "loom_tiny": ".gradle-user-home/caches/fabric-loom/1.21.1/loom.mappings.1_21_1.layered+hash.2198-v2/mappings.tiny",
    "loom_base_tiny": ".gradle-user-home/caches/fabric-loom/1.21.1/loom.mappings.1_21_1.layered+hash.2198-v2/mappings-base.tiny",
    "mojang_client_txt": ".gradle-user-home/caches/fabric-loom/1.21.1/layered/working_dir/layered_hash_2198/mojang/client.txt",
    "mojang_server_txt": ".gradle-user-home/caches/fabric-loom/1.21.1/layered/working_dir/layered_hash_2198/mojang/server.txt",
    "neoform_tsrg": ".gradle-user-home/caches/neoformruntime/intermediate_results/mergeMappings_37703447528b13186a4fcd0b3da8be2a56f0121f_output.tsrg",
}

JAR_CANDIDATES = {
    "neoform_merge_with_sources_jar": ".gradle-user-home/caches/neoformruntime/intermediate_results/mergeWithSources_58c381a3affda47aaf539aa3855e96bd68d55959_output.jar",
    "loom_mojang_merged_jar": ".gradle-user-home/caches/fabric-loom/minecraftMaven/net/minecraft/minecraft-merged/1.21.1-loom.mappings.1_21_1.layered+hash.2198-v2/minecraft-merged-1.21.1-loom.mappings.1_21_1.layered+hash.2198-v2.jar",
    "loom_intermediary_merged_jar": ".gradle-user-home/caches/fabric-loom/minecraftMaven/net/minecraft/minecraft-merged-intermediary/1.21.1-loom.mappings.1_21_1.layered+hash.2198-v2/minecraft-merged-intermediary-1.21.1-loom.mappings.1_21_1.layered+hash.2198-v2.jar",
}

ARTIFACT_CANDIDATES = {
    "neoform_version_manifest": ".gradle-user-home/caches/neoformruntime/artifacts/minecraft_1.21.1_version_manifest.json",
}

TOPIC_ROUTES = {
    "entity": ["net.minecraft.world.entity", "net.minecraft.world.entity.ai", "net.minecraft.world.entity.player"],
    "mob_ai": ["net.minecraft.world.entity.ai", "net.minecraft.world.entity.ai.goal", "net.minecraft.world.entity.ai.behavior"],
    "rendering": ["net.minecraft.client.renderer", "com.mojang.blaze3d", "net.minecraft.client.model"],
    "particle": ["net.minecraft.core.particles", "net.minecraft.client.particle"],
    "level_world": ["net.minecraft.world.level", "net.minecraft.server.level"],
    "block": ["net.minecraft.world.level.block", "net.minecraft.world.item.context"],
    "item": ["net.minecraft.world.item", "net.minecraft.world.inventory"],
    "registry": ["net.minecraft.core.registries", "net.minecraft.core.Registry", "net.minecraft.resources"],
    "network": ["net.minecraft.network", "net.minecraft.server.network", "net.minecraft.client.multiplayer"],
    "command": ["net.minecraft.commands", "net.minecraft.server.commands"],
    "data_component": ["net.minecraft.core.component", "net.minecraft.world.item.component"],
    "codec": ["net.minecraft.util", "net.minecraft.resources", "net.minecraft.world.level.storage"],
    "sound": ["net.minecraft.sounds", "net.minecraft.client.sounds", "com.mojang.blaze3d.audio"],
    "gui": ["net.minecraft.client.gui", "net.minecraft.world.inventory"],
    "server": ["net.minecraft.server", "net.minecraft.server.level", "net.minecraft.server.players"],
    "client": ["net.minecraft.client", "com.mojang.blaze3d"],
    "resource_reload": ["net.minecraft.server.packs", "net.minecraft.client.resources", "net.minecraft.resources"],
}

MODIFIER_WORDS = {
    "public",
    "protected",
    "private",
    "static",
    "final",
    "abstract",
    "synchronized",
    "native",
    "strictfp",
    "default",
    "transient",
    "volatile",
    "sealed",
    "non-sealed",
}

CONTROL_WORDS = {
    "if",
    "for",
    "while",
    "switch",
    "catch",
    "return",
    "throw",
    "new",
    "else",
    "do",
    "try",
    "case",
}

TYPE_RE = re.compile(
    r"(?m)^\s*(?P<annotations>(?:@[^\n]+\n\s*)*)"
    r"(?P<mods>(?:(?:public|protected|private|abstract|final|static|sealed|non-sealed|strictfp)\s+)*)"
    r"(?P<kind>@interface|class|interface|enum|record)\s+"
    r"(?P<name>[A-Za-z_$][\w$]*)"
    r"(?P<tail>[^\{;]*)[\{;]"
)
PACKAGE_RE = re.compile(r"(?m)^\s*package\s+([\w.]+)\s*;")
IMPORT_RE = re.compile(r"(?m)^\s*import\s+(?:static\s+)?([\w.*]+)\s*;")
EXTENDS_RE = re.compile(r"\bextends\s+([^\{]+?)(?=\bimplements\b|\bpermits\b|$)")
IMPLEMENTS_RE = re.compile(r"\bimplements\s+([^\{]+?)(?=\bpermits\b|$)")
METHOD_RE = re.compile(
    r"(?m)^\s*(?P<mods>(?:(?:public|protected|private|static|final|abstract|synchronized|native|strictfp|default)\s+)*)"
    r"(?P<typeparams><[^;{}()]+>\s+)?"
    r"(?P<ret>[A-Za-z_$][\w$<>\[\].?,\s&]*?)\s+"
    r"(?P<name>[A-Za-z_$][\w$]*)\s*\((?P<params>[^\n;{}()]*)\)"
    r"\s*(?:throws\s+[^\n{;]+)?\s*(?:\{|;)"
)
CTOR_RE_TEMPLATE = (
    r"(?m)^\s*(?P<mods>(?:(?:public|protected|private)\s+)*)"
    r"(?P<name>{name})\s*\((?P<params>[^\n;{{}}()]*)\)"
    r"\s*(?:throws\s+[^\n{{;]+)?\s*\{{"
)
FIELD_RE = re.compile(
    r"(?m)^\s*(?P<mods>(?:(?:public|protected|private|static|final|transient|volatile)\s+)*)"
    r"(?P<type>[A-Za-z_$][\w$<>\[\].?,\s&]*?)\s+"
    r"(?P<names>[A-Za-z_$][\w$]*(?:\s*=\s*[^;]+)?(?:\s*,\s*[A-Za-z_$][\w$]*(?:\s*=\s*[^;]+)?)*);"
)
COMMENT_BLOCK_RE = re.compile(r"/\*.*?\*/", re.S)
COMMENT_LINE_RE = re.compile(r"//.*")
STRING_RE = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'')


def rel(path: Path) -> str:
    return str(path).replace("\\", "/")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def pick_source_zip(project_root: Path, explicit: str | None) -> Path:
    if explicit:
        path = Path(explicit).expanduser().resolve()
        if not path.exists():
            raise FileNotFoundError(path)
        return path

    candidates: list[Path] = []
    for pattern in SOURCE_ZIP_GLOBS:
        candidates.extend(project_root.glob(pattern))
    candidates = [p for p in candidates if p.exists() and p.stat().st_size > 1_000_000]
    if not candidates:
        raise FileNotFoundError(
            "Could not find NeoForm Minecraft source zip. Pass --source-zip or run a Gradle task that resolves NeoForm sources."
        )

    def rank(path: Path) -> tuple[int, float]:
        name = path.name
        priority = 0 if name.startswith("patch_") else 1
        return (priority, -path.stat().st_mtime)

    return sorted(candidates, key=rank)[0]


def find_optional(project_root: Path, relative_path: str) -> str | None:
    path = project_root / relative_path
    return str(path) if path.exists() else None


def strip_noise_for_regex(source: str) -> str:
    source = COMMENT_BLOCK_RE.sub(lambda m: "\n" * m.group(0).count("\n"), source)
    source = COMMENT_LINE_RE.sub("", source)
    source = STRING_RE.sub('""', source)
    return source


def split_csv_types(raw: str | None) -> list[str]:
    if not raw:
        return []
    raw = raw.strip()
    if not raw:
        return []
    parts: list[str] = []
    buf: list[str] = []
    depth = 0
    for ch in raw:
        if ch == "<":
            depth += 1
        elif ch == ">" and depth:
            depth -= 1
        if ch == "," and depth == 0:
            part = "".join(buf).strip()
            if part:
                parts.append(part)
            buf = []
        else:
            buf.append(ch)
    part = "".join(buf).strip()
    if part:
        parts.append(part)
    return parts


def source_side(package: str, path: str) -> str:
    if package.startswith("net.minecraft.client") or package.startswith("com.mojang.blaze3d") or package.startswith("com.mojang.realmsclient"):
        return "client"
    if package.startswith("net.minecraft.server") or "/server/" in path:
        return "server"
    return "shared"


def system_for_package(package: str) -> str:
    checks = [
        ("rendering", ["net.minecraft.client.renderer", "com.mojang.blaze3d", "net.minecraft.client.model"]),
        ("client", ["net.minecraft.client", "com.mojang.realmsclient"]),
        ("server", ["net.minecraft.server"]),
        ("entity", ["net.minecraft.world.entity"]),
        ("level_world", ["net.minecraft.world.level", "net.minecraft.server.level"]),
        ("block", ["net.minecraft.world.level.block"]),
        ("item", ["net.minecraft.world.item"]),
        ("network", ["net.minecraft.network"]),
        ("registry", ["net.minecraft.core.registries", "net.minecraft.core", "net.minecraft.resources"]),
        ("command", ["net.minecraft.commands"]),
        ("data", ["net.minecraft.data"]),
        ("nbt_codec", ["net.minecraft.nbt", "com.mojang.serialization"]),
        ("util", ["net.minecraft.util", "com.mojang.math"]),
    ]
    for system, prefixes in checks:
        if any(package.startswith(prefix) for prefix in prefixes):
            return system
    return "misc"


def line_number(source: str, offset: int) -> int:
    return source.count("\n", 0, offset) + 1


def top_level_declarations(clean: str, body_start: int) -> list[tuple[int, str, str]]:
    declarations: list[tuple[int, str, str]] = []
    if body_start < 0:
        return declarations
    depth = 1
    segment_start = body_start + 1
    i = body_start + 1
    while i < len(clean):
        ch = clean[i]
        if ch == "{":
            if depth == 1:
                segment = clean[segment_start : i + 1]
                if segment.strip():
                    declarations.append((segment_start, segment, "{"))
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                break
            if depth == 1:
                segment_start = i + 1
        elif ch == ";" and depth == 1:
            segment = clean[segment_start : i + 1]
            if segment.strip():
                declarations.append((segment_start, segment, ";"))
            segment_start = i + 1
        i += 1
    return declarations


def clean_declaration_segment(segment: str) -> str:
    lines = []
    for line in segment.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("@"):
            continue
        lines.append(stripped)
    return " ".join(lines).strip()


def parse_members(clean: str, class_name: str, body_start: int) -> tuple[list[dict], list[dict]]:
    methods: list[dict] = []
    seen_methods: set[tuple[str, int]] = set()
    declarations = top_level_declarations(clean, body_start)
    for segment_start, segment, _terminator in declarations:
        declaration = clean_declaration_segment(segment)
        if not declaration or declaration.startswith(("static {", "{")):
            continue
        match = METHOD_RE.match(declaration)
        if not match:
            continue
        name = match.group("name")
        if name in CONTROL_WORDS:
            continue
        ret = " ".join(match.group("ret").split())
        if not ret or ret.split()[0] in CONTROL_WORDS:
            continue
        signature = f"{ret} {name}({match.group('params').strip()})"
        key = (name, segment_start)
        if key in seen_methods:
            continue
        seen_methods.add(key)
        methods.append(
            {
                "kind": "method",
                "name": name,
                "return_type": ret,
                "parameters": match.group("params").strip(),
                "modifiers": match.group("mods").strip().split(),
                "signature": signature,
                "line": line_number(clean, segment_start),
            }
        )

    ctor_re = re.compile(CTOR_RE_TEMPLATE.format(name=re.escape(class_name)))
    for segment_start, segment, _terminator in declarations:
        declaration = clean_declaration_segment(segment)
        match = ctor_re.match(declaration)
        if not match:
            continue
        methods.append(
            {
                "kind": "constructor",
                "name": class_name,
                "return_type": "",
                "parameters": match.group("params").strip(),
                "modifiers": match.group("mods").strip().split(),
                "signature": f"{class_name}({match.group('params').strip()})",
                "line": line_number(clean, segment_start),
            }
        )

    fields: list[dict] = []
    for segment_start, segment, terminator in declarations:
        if terminator != ";":
            continue
        declaration = clean_declaration_segment(segment)
        stripped = declaration.strip()
        if stripped.startswith(("return ", "throw ", "import ", "package ")):
            continue
        match = FIELD_RE.match(declaration)
        if not match:
            continue
        field_type = " ".join(match.group("type").split())
        if not field_type or "(" in field_type or field_type.split()[0] in CONTROL_WORDS:
            continue
        names = []
        for raw_name in split_csv_types(match.group("names")):
            name = raw_name.split("=", 1)[0].strip()
            if name and re.match(r"^[A-Za-z_$][\w$]*$", name):
                names.append(name)
        for name in names:
            fields.append(
                {
                    "kind": "field",
                    "name": name,
                    "type": field_type,
                    "modifiers": match.group("mods").strip().split(),
                    "signature": f"{field_type} {name}",
                    "line": line_number(clean, segment_start),
                }
            )

    return methods, fields


def parse_class(source_path: str, source: str) -> dict:
    package_match = PACKAGE_RE.search(source)
    package = package_match.group(1) if package_match else ""
    simple_from_path = Path(source_path).stem
    fqn = f"{package}.{simple_from_path}" if package else simple_from_path
    clean = strip_noise_for_regex(source)
    imports = IMPORT_RE.findall(source)

    type_matches = list(TYPE_RE.finditer(clean))
    primary = None
    for match in type_matches:
        if match.group("name") == simple_from_path:
            primary = match
            break
    if primary is None and type_matches:
        primary = type_matches[0]

    kind = "unknown"
    declaration_line = 1
    extends: list[str] = []
    implements: list[str] = []
    annotations: list[str] = []
    modifiers: list[str] = []
    if primary:
        kind = primary.group("kind")
        declaration_line = line_number(clean, primary.start())
        tail = primary.group("tail") or ""
        extends_match = EXTENDS_RE.search(tail)
        implements_match = IMPLEMENTS_RE.search(tail)
        extends = split_csv_types(extends_match.group(1)) if extends_match else []
        implements = split_csv_types(implements_match.group(1)) if implements_match else []
        annotations = [line.strip() for line in (primary.group("annotations") or "").splitlines() if line.strip().startswith("@")]
        modifiers = primary.group("mods").strip().split()

    body_start = clean.find("{", primary.end() - 1) if primary else -1
    methods, fields = parse_members(clean, simple_from_path, body_start)
    side = source_side(package, source_path)
    system = system_for_package(package)
    summary = f"{kind} {fqn}; side={side}; system={system}; methods={len(methods)}; fields={len(fields)}"

    return {
        "fqn": fqn,
        "simple_name": simple_from_path,
        "package": package,
        "source_path": source_path,
        "kind": kind,
        "side": side,
        "system": system,
        "declaration_line": declaration_line,
        "line_count": source.count("\n") + 1,
        "byte_size": len(source.encode("utf-8", errors="replace")),
        "imports": imports,
        "extends": extends,
        "implements": implements,
        "annotations": annotations,
        "modifiers": modifiers,
        "methods": methods,
        "fields": fields,
        "summary": summary,
    }


def ensure_sqlite_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        DROP TABLE IF EXISTS classes;
        DROP TABLE IF EXISTS members;
        DROP TABLE IF EXISTS packages;
        DROP TABLE IF EXISTS routes;
        DROP TABLE IF EXISTS class_search;
        DROP TABLE IF EXISTS member_search;

        CREATE TABLE classes (
            fqn TEXT PRIMARY KEY,
            simple_name TEXT NOT NULL,
            package TEXT NOT NULL,
            source_path TEXT NOT NULL,
            kind TEXT NOT NULL,
            side TEXT NOT NULL,
            system TEXT NOT NULL,
            declaration_line INTEGER NOT NULL,
            line_count INTEGER NOT NULL,
            byte_size INTEGER NOT NULL,
            extends_json TEXT NOT NULL,
            implements_json TEXT NOT NULL,
            imports_json TEXT NOT NULL,
            annotations_json TEXT NOT NULL,
            modifiers_json TEXT NOT NULL,
            method_count INTEGER NOT NULL,
            field_count INTEGER NOT NULL,
            summary TEXT NOT NULL
        );

        CREATE TABLE members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner TEXT NOT NULL,
            kind TEXT NOT NULL,
            name TEXT NOT NULL,
            type TEXT,
            return_type TEXT,
            parameters TEXT,
            modifiers_json TEXT NOT NULL,
            signature TEXT NOT NULL,
            line INTEGER NOT NULL,
            side TEXT NOT NULL,
            system TEXT NOT NULL
        );

        CREATE TABLE packages (
            name TEXT PRIMARY KEY,
            class_count INTEGER NOT NULL,
            method_count INTEGER NOT NULL,
            field_count INTEGER NOT NULL,
            side_counts_json TEXT NOT NULL,
            system TEXT NOT NULL,
            sample_classes_json TEXT NOT NULL
        );

        CREATE TABLE routes (
            topic TEXT PRIMARY KEY,
            packages_json TEXT NOT NULL,
            notes TEXT NOT NULL
        );

        CREATE VIRTUAL TABLE class_search USING fts5(fqn, simple_name, package, system, summary, imports);
        CREATE VIRTUAL TABLE member_search USING fts5(owner, name, kind, signature, system);
        """
    )


def write_sqlite(db_path: Path, classes: list[dict], packages: list[dict]) -> None:
    if db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    try:
        ensure_sqlite_schema(conn)
        for cls in classes:
            conn.execute(
                """
                INSERT INTO classes VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    cls["fqn"],
                    cls["simple_name"],
                    cls["package"],
                    cls["source_path"],
                    cls["kind"],
                    cls["side"],
                    cls["system"],
                    cls["declaration_line"],
                    cls["line_count"],
                    cls["byte_size"],
                    json.dumps(cls["extends"], ensure_ascii=False),
                    json.dumps(cls["implements"], ensure_ascii=False),
                    json.dumps(cls["imports"], ensure_ascii=False),
                    json.dumps(cls["annotations"], ensure_ascii=False),
                    json.dumps(cls["modifiers"], ensure_ascii=False),
                    len(cls["methods"]),
                    len(cls["fields"]),
                    cls["summary"],
                ),
            )
            conn.execute(
                "INSERT INTO class_search(rowid, fqn, simple_name, package, system, summary, imports) VALUES ((SELECT rowid FROM classes WHERE fqn=?), ?, ?, ?, ?, ?, ?)",
                (
                    cls["fqn"],
                    cls["fqn"],
                    cls["simple_name"],
                    cls["package"],
                    cls["system"],
                    cls["summary"],
                    " ".join(cls["imports"]),
                ),
            )
            for member in cls["methods"] + cls["fields"]:
                conn.execute(
                    """
                    INSERT INTO members(owner, kind, name, type, return_type, parameters, modifiers_json, signature, line, side, system)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        cls["fqn"],
                        member["kind"],
                        member["name"],
                        member.get("type"),
                        member.get("return_type"),
                        member.get("parameters"),
                        json.dumps(member.get("modifiers", []), ensure_ascii=False),
                        member["signature"],
                        member["line"],
                        cls["side"],
                        cls["system"],
                    ),
                )
                rowid = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
                conn.execute(
                    "INSERT INTO member_search(rowid, owner, name, kind, signature, system) VALUES (?, ?, ?, ?, ?, ?)",
                    (rowid, cls["fqn"], member["name"], member["kind"], member["signature"], cls["system"]),
                )
        for pkg in packages:
            conn.execute(
                "INSERT INTO packages VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    pkg["name"],
                    pkg["class_count"],
                    pkg["method_count"],
                    pkg["field_count"],
                    json.dumps(pkg["side_counts"], ensure_ascii=False),
                    pkg["system"],
                    json.dumps(pkg["sample_classes"], ensure_ascii=False),
                ),
            )
        for topic, packages_for_topic in TOPIC_ROUTES.items():
            conn.execute(
                "INSERT INTO routes VALUES (?, ?, ?)",
                (topic, json.dumps(packages_for_topic, ensure_ascii=False), "Use these package prefixes as the first search route."),
            )
        conn.commit()
    finally:
        conn.close()


def build_package_index(classes: list[dict]) -> list[dict]:
    by_pkg: dict[str, list[dict]] = defaultdict(list)
    for cls in classes:
        by_pkg[cls["package"]].append(cls)
    packages: list[dict] = []
    for package, items in sorted(by_pkg.items()):
        side_counts = Counter(item["side"] for item in items)
        method_count = sum(len(item["methods"]) for item in items)
        field_count = sum(len(item["fields"]) for item in items)
        sample_classes = [item["fqn"] for item in sorted(items, key=lambda c: c["simple_name"])[:12]]
        packages.append(
            {
                "name": package,
                "class_count": len(items),
                "method_count": method_count,
                "field_count": field_count,
                "side_counts": dict(side_counts),
                "system": system_for_package(package),
                "sample_classes": sample_classes,
            }
        )
    return packages


def write_json(path: Path, payload) -> None:
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def write_jsonl(path: Path, rows: Iterable[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")))
            handle.write("\n")


def write_docs(out_dir: Path, manifest: dict, package_index: list[dict]) -> None:
    top_packages = sorted(package_index, key=lambda p: p["class_count"], reverse=True)[:30]
    systems = Counter(pkg["system"] for pkg in package_index)
    side_counts = manifest["counts"]["sides"]
    routes_lines = []
    for topic, packages in TOPIC_ROUTES.items():
        routes_lines.append(f"- `{topic}`: " + ", ".join(f"`{pkg}`" for pkg in packages))

    index = f"""# Minecraft {MC_VERSION} Mojang Source Knowledge Base

Generated: `{manifest['generated_at']}`

This module indexes the full local Minecraft {MC_VERSION} Java source archive resolved by the CooParticlesAPI workspace. The primary namespace is Mojang/named. Yarn names are not the source of truth for this KB; the Loom `intermediary` namespace is available through the local `mappings.tiny` path when a bridge is needed.

## Coverage

- Java source files: `{manifest['counts']['java_files']}`
- Indexed classes/files: `{manifest['counts']['classes']}`
- Indexed methods/constructors: `{manifest['counts']['methods']}`
- Indexed fields: `{manifest['counts']['fields']}`
- Packages: `{manifest['counts']['packages']}`
- Sides: `{json.dumps(side_counts, ensure_ascii=False)}`

## Provenance

- Source zip: `{manifest['source']['zip_path']}`
- Source zip SHA-256: `{manifest['source']['sha256']}`
- Mappings:
"""
    for name, value in manifest["mappings"].items():
        index += f"  - `{name}`: `{value}`\n"
    index += f"""
## Query Chain

Use `scripts/mc1211_query.py` from this skill directory:

```powershell
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py stats
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py search RenderType
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py class net.minecraft.world.entity.Entity --members 40
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py source net.minecraft.client.renderer.LevelRenderer --grep renderLevel
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py text "SynchedEntityData"
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py route rendering
python C:/Users/Administrator/.agents/skills/minecraft-modding-skill/scripts/mc1211_query.py map net.minecraft.world.entity.Entity
```

## Use Rules For Agents

1. Confirm the target project uses Minecraft `1.21.1` and Mojang/named mappings before trusting this KB.
2. Start with `stats`, `route`, `search`, or `package`; then inspect the exact class with `class` or `source`.
3. Use `source --grep` or `text` before changing behavior; do not guess vanilla signatures from memory.
4. Treat client packages (`net.minecraft.client`, `com.mojang.blaze3d`) as client-only unless the local project already isolates them behind a client source set or loader hook.
5. For Fabric/NeoForge mixed projects, prefer Mojang names from this KB and then verify loader-specific hooks in the target workspace.
6. Do not copy large chunks of Minecraft source into answers or project docs; use the local query chain to inspect it.

## Topic Routes

"""
    index += "\n".join(routes_lines)
    index += "\n"
    (out_dir / "INDEX.md").write_text(index, encoding="utf-8")

    systems_doc = "# Minecraft 1.21.1 Package Systems\n\n"
    systems_doc += "## System Counts\n\n"
    for system, count in sorted(systems.items()):
        systems_doc += f"- `{system}`: `{count}` packages\n"
    systems_doc += "\n## Largest Packages\n\n"
    for pkg in top_packages:
        systems_doc += (
            f"- `{pkg['name']}`: {pkg['class_count']} classes, "
            f"{pkg['method_count']} methods/ctors, {pkg['field_count']} fields, side={pkg['side_counts']}\n"
        )
    (out_dir / "systems.md").write_text(systems_doc, encoding="utf-8")


def validate_source_zip(source_zip: Path) -> list[str]:
    with zipfile.ZipFile(source_zip) as zf:
        java_names = [name for name in zf.namelist() if name.endswith(".java")]
    required = {
        "net/minecraft/world/entity/Entity.java",
        "net/minecraft/server/MinecraftServer.java",
        "net/minecraft/client/Minecraft.java",
        "com/mojang/blaze3d/Blaze3D.java",
    }
    missing = sorted(required - set(java_names))
    if missing:
        raise RuntimeError(f"Source zip is not a complete Minecraft 1.21.1 source archive; missing: {missing}")
    if len(java_names) < 5000:
        raise RuntimeError(f"Expected full Minecraft source, got only {len(java_names)} Java files")
    return sorted(java_names)


def build(args: argparse.Namespace) -> dict:
    project_root = Path(args.project_root).resolve()
    out_dir = Path(args.out).resolve() if args.out else KB_DIR
    data_dir = out_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    source_zip = pick_source_zip(project_root, args.source_zip)
    java_names = validate_source_zip(source_zip)

    mappings = {name: find_optional(project_root, rel_path) for name, rel_path in MAPPING_CANDIDATES.items()}
    jars = {name: find_optional(project_root, rel_path) for name, rel_path in JAR_CANDIDATES.items()}
    artifacts = {name: find_optional(project_root, rel_path) for name, rel_path in ARTIFACT_CANDIDATES.items()}

    classes: list[dict] = []
    with zipfile.ZipFile(source_zip) as zf:
        for index, name in enumerate(java_names, 1):
            with zf.open(name) as handle:
                raw = handle.read()
            try:
                source = raw.decode("utf-8")
            except UnicodeDecodeError:
                source = raw.decode("utf-8", errors="replace")
            classes.append(parse_class(name, source))
            if args.verbose and index % 500 == 0:
                print(f"indexed {index}/{len(java_names)} java files", file=sys.stderr)

    package_index = build_package_index(classes)
    class_rows = []
    for cls in classes:
        class_rows.append(
            {
                key: value
                for key, value in cls.items()
                if key not in {"methods", "fields"}
            }
            | {"method_count": len(cls["methods"]), "field_count": len(cls["fields"])}
        )

    member_rows = []
    for cls in classes:
        for member in cls["methods"] + cls["fields"]:
            member_rows.append(
                {
                    "owner": cls["fqn"],
                    "side": cls["side"],
                    "system": cls["system"],
                    **member,
                }
            )

    counts = {
        "java_files": len(java_names),
        "classes": len(classes),
        "methods": sum(len(cls["methods"]) for cls in classes),
        "fields": sum(len(cls["fields"]) for cls in classes),
        "packages": len(package_index),
        "sides": dict(Counter(cls["side"] for cls in classes)),
        "systems": dict(Counter(cls["system"] for cls in classes)),
    }

    manifest = {
        "schema_version": 1,
        "minecraft_version": MC_VERSION,
        "mapping_primary_namespace": "mojang_named",
        "generated_at": _dt.datetime.now(_dt.timezone.utc).isoformat(),
        "project_root": str(project_root),
        "source": {
            "zip_path": str(source_zip),
            "entry_count": len(java_names),
            "sha256": sha256(source_zip),
        },
        "mappings": mappings,
        "jars": jars,
        "artifacts": artifacts,
        "counts": counts,
        "notes": [
            "The KB indexes every Java source entry in the local NeoForm patched source zip.",
            "The full source text is not copied into the skill data; query scripts read the local source zip on demand.",
            "Mojang/named mappings are the primary namespace. Yarn names are not used as authoritative names for this project.",
        ],
    }

    write_json(data_dir / "manifest.json", manifest)
    write_json(data_dir / "class-index.json", class_rows)
    write_json(data_dir / "package-index.json", package_index)
    write_json(data_dir / "topic-routes.json", TOPIC_ROUTES)
    write_jsonl(data_dir / "members.jsonl", member_rows)
    write_sqlite(data_dir / "minecraft-1.21.1.sqlite", classes, package_index)
    write_docs(out_dir, manifest, package_index)

    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", default=str(DEFAULT_PROJECT_ROOT), help="Workspace that resolved Minecraft 1.21.1 dependencies")
    parser.add_argument("--source-zip", help="Explicit NeoForm patched source zip")
    parser.add_argument("--out", help="Output KB directory; defaults to references/minecraft-1.21.1")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args(argv)
    manifest = build(args)
    print(json.dumps({"ok": True, "counts": manifest["counts"], "source_zip": manifest["source"]["zip_path"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
