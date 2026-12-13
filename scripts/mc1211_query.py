#!/usr/bin/env python3
"""Query the local Minecraft 1.21.1 Mojang-mapped knowledge base."""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
import zipfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
KB_DIR = SKILL_DIR / "references" / "minecraft-1.21.1"
DATA_DIR = KB_DIR / "data"
DEFAULT_DB = DATA_DIR / "minecraft-1.21.1.sqlite"
DEFAULT_MANIFEST = DATA_DIR / "manifest.json"


def load_manifest(path: Path = DEFAULT_MANIFEST) -> dict:
    if not path.exists():
        raise SystemExit(f"manifest not found: {path}. Run mc1211_build_kb.py first.")
    return json.loads(path.read_text(encoding="utf-8"))


def connect(db: Path = DEFAULT_DB) -> sqlite3.Connection:
    if not db.exists():
        raise SystemExit(f"database not found: {db}. Run mc1211_build_kb.py first.")
    conn = sqlite3.connect(db)
    conn.row_factory = sqlite3.Row
    return conn


def print_json(payload) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2))


def class_lookup(conn: sqlite3.Connection, query: str) -> sqlite3.Row | None:
    direct = conn.execute("SELECT * FROM classes WHERE fqn=?", (query,)).fetchone()
    if direct:
        return direct
    dotted = query.replace("/", ".")
    direct = conn.execute("SELECT * FROM classes WHERE fqn=?", (dotted,)).fetchone()
    if direct:
        return direct
    simple = dotted.rsplit(".", 1)[-1]
    rows = conn.execute(
        "SELECT * FROM classes WHERE simple_name=? ORDER BY CASE WHEN package LIKE 'net.minecraft%' THEN 0 ELSE 1 END, fqn LIMIT 20",
        (simple,),
    ).fetchall()
    if len(rows) == 1:
        return rows[0]
    if rows:
        print("ambiguous class name; use FQN:", file=sys.stderr)
        for row in rows:
            print(f"  {row['fqn']}", file=sys.stderr)
    return None


def command_stats(args: argparse.Namespace) -> None:
    manifest = load_manifest()
    payload = {
        "minecraft_version": manifest["minecraft_version"],
        "mapping_primary_namespace": manifest["mapping_primary_namespace"],
        "counts": manifest["counts"],
        "source_zip": manifest["source"]["zip_path"],
        "mappings": manifest["mappings"],
        "jars": manifest.get("jars", {}),
    }
    print_json(payload)


def command_search(args: argparse.Namespace) -> None:
    conn = connect()
    try:
        term = args.term.replace("'", " ")
        sql = (
            "SELECT c.* FROM class_search s JOIN classes c ON c.rowid=s.rowid "
            "WHERE class_search MATCH ?"
        )
        params: list[object] = [term]
        filters = []
        if args.side:
            filters.append("c.side=?")
            params.append(args.side)
        if args.system:
            filters.append("c.system=?")
            params.append(args.system)
        if args.kind:
            filters.append("c.kind=?")
            params.append(args.kind)
        if filters:
            sql += " AND " + " AND ".join(filters)
        sql += " ORDER BY rank LIMIT ?"
        params.append(args.limit)
        rows = conn.execute(sql, params).fetchall()
        for row in rows:
            print(f"{row['fqn']}  kind={row['kind']} side={row['side']} system={row['system']} path={row['source_path']}")
    finally:
        conn.close()


def command_member(args: argparse.Namespace) -> None:
    conn = connect()
    try:
        term = args.term.replace("'", " ")
        sql = (
            "SELECT m.* FROM member_search s JOIN members m ON m.rowid=s.rowid "
            "WHERE member_search MATCH ?"
        )
        params: list[object] = [term]
        filters = []
        if args.owner:
            filters.append("m.owner LIKE ?")
            params.append(args.owner if "%" in args.owner else f"%{args.owner}%")
        if args.kind:
            filters.append("m.kind=?")
            params.append(args.kind)
        if filters:
            sql += " AND " + " AND ".join(filters)
        sql += " ORDER BY rank LIMIT ?"
        params.append(args.limit)
        rows = conn.execute(sql, params).fetchall()
        for row in rows:
            print(f"{row['owner']}:{row['line']} {row['kind']} {row['signature']} side={row['side']} system={row['system']}")
    finally:
        conn.close()


def command_class(args: argparse.Namespace) -> None:
    conn = connect()
    try:
        row = class_lookup(conn, args.name)
        if not row:
            raise SystemExit(f"class not found: {args.name}")
        payload = dict(row)
        for key in ["extends_json", "implements_json", "imports_json", "annotations_json", "modifiers_json"]:
            payload[key[:-5]] = json.loads(payload.pop(key))
        print_json(payload)
        if args.members:
            members = conn.execute(
                "SELECT kind, name, signature, line, modifiers_json FROM members WHERE owner=? ORDER BY line, kind LIMIT ?",
                (row["fqn"], args.members),
            ).fetchall()
            print("\nMembers:")
            for member in members:
                mods = " ".join(json.loads(member["modifiers_json"]))
                prefix = f"{mods} " if mods else ""
                print(f"  {member['line']:>5} {member['kind']:<11} {prefix}{member['signature']}")
    finally:
        conn.close()


def command_package(args: argparse.Namespace) -> None:
    conn = connect()
    try:
        pattern = args.name if args.name.endswith("%") else args.name + "%"
        rows = conn.execute(
            "SELECT * FROM packages WHERE name LIKE ? ORDER BY class_count DESC, name LIMIT ?",
            (pattern, args.limit),
        ).fetchall()
        for row in rows:
            side_counts = json.loads(row["side_counts_json"])
            samples = json.loads(row["sample_classes_json"])
            print(f"{row['name']} classes={row['class_count']} methods={row['method_count']} fields={row['field_count']} system={row['system']} sides={side_counts}")
            if args.samples:
                for sample in samples[: args.samples]:
                    print(f"  {sample}")
    finally:
        conn.close()


def command_route(args: argparse.Namespace) -> None:
    conn = connect()
    try:
        if args.topic:
            row = conn.execute("SELECT * FROM routes WHERE topic=?", (args.topic,)).fetchone()
            if not row:
                topics = [r[0] for r in conn.execute("SELECT topic FROM routes ORDER BY topic")]
                raise SystemExit(f"unknown topic: {args.topic}; known: {', '.join(topics)}")
            print_json({"topic": row["topic"], "packages": json.loads(row["packages_json"]), "notes": row["notes"]})
        else:
            rows = conn.execute("SELECT topic, packages_json FROM routes ORDER BY topic").fetchall()
            for row in rows:
                print(f"{row['topic']}: {', '.join(json.loads(row['packages_json']))}")
    finally:
        conn.close()


def project_file(args: argparse.Namespace, relative: str) -> Path:
    path = args.project_root.expanduser() / Path(relative).expanduser()
    if not path.is_file():
        raise SystemExit(f"Missing {relative}. Check --project-root and the local cache.")
    return path


def source_archive(args: argparse.Namespace) -> Path:
    archive = args.source_zip or load_manifest()["source"]["zip_path"]
    if not archive:
        raise SystemExit("Supply --source-zip for external sources.")
    return project_file(args, archive)


def source_text_for_class(conn: sqlite3.Connection, source_zip: Path, name: str) -> tuple[sqlite3.Row, str]:
    row = class_lookup(conn, name)
    if not row:
        raise SystemExit(f"class not found: {name}")
    with zipfile.ZipFile(source_zip) as zf:
        with zf.open(row["source_path"]) as handle:
            source = handle.read().decode("utf-8", errors="replace")
    return row, source


def print_lines(source: str, start: int, end: int) -> None:
    lines = source.splitlines()
    start = max(1, start)
    end = min(len(lines), end)
    width = len(str(end))
    for number in range(start, end + 1):
        print(f"{number:>{width}}: {lines[number - 1]}")


def command_source(args: argparse.Namespace) -> None:
    source_zip = source_archive(args)
    conn = connect()
    try:
        row, source = source_text_for_class(conn, source_zip, args.name)
        print(f"// {row['fqn']}  path={row['source_path']} side={row['side']} system={row['system']}")
        if args.grep:
            flags = 0 if args.case_sensitive else re.IGNORECASE
            pattern = re.compile(args.grep, flags)
            lines = source.splitlines()
            hits = [i + 1 for i, line in enumerate(lines) if pattern.search(line)]
            for hit in hits[: args.limit]:
                start = max(1, hit - args.context)
                end = min(len(lines), hit + args.context)
                print(f"\n// match at line {hit}")
                print_lines(source, start, end)
            if not hits:
                print("// no matches")
            return
        start = args.start or int(row["declaration_line"])
        end = args.end or min(source.count("\n") + 1, start + args.lines - 1)
        print_lines(source, start, end)
    finally:
        conn.close()


def command_text(args: argparse.Namespace) -> None:
    source_zip = source_archive(args)
    flags = 0 if args.case_sensitive else re.IGNORECASE
    pattern = re.compile(args.pattern, flags)
    hits = 0
    with zipfile.ZipFile(source_zip) as zf:
        names = [n for n in zf.namelist() if n.endswith(".java")]
        if args.package:
            package_path = args.package.replace(".", "/").rstrip("/") + "/"
            names = [n for n in names if n.startswith(package_path)]
        for name in names:
            text = zf.read(name).decode("utf-8", errors="replace")
            for line_no, line in enumerate(text.splitlines(), 1):
                if pattern.search(line):
                    print(f"{name}:{line_no}: {line.strip()}")
                    hits += 1
                    if hits >= args.limit:
                        return


def command_map(args: argparse.Namespace) -> None:
    manifest = load_manifest()
    tiny_path = manifest["mappings"].get("loom_tiny")
    if not tiny_path:
        raise SystemExit("loom_tiny mapping file is not available in manifest")
    target = args.name.replace(".", "/")
    if target.startswith("net/") or target.startswith("com/"):
        target_named = target
    else:
        target_named = None
    current: list[str] = []
    found = False
    with project_file(args, tiny_path).open("r", encoding="utf-8", errors="replace") as handle:
        header = handle.readline().rstrip("\n")
        for raw in handle:
            line = raw.rstrip("\n")
            if line.startswith("c\t"):
                if current and found:
                    break
                current = [line]
                parts = line.split("\t")
                found = target in parts or (target_named is not None and len(parts) >= 4 and parts[3] == target_named)
            elif found and (line.startswith("\tm\t") or line.startswith("\tf\t")):
                if args.members:
                    current.append(line)
    if not found:
        raise SystemExit(f"mapping not found: {args.name}")
    print(header)
    limit = args.members if args.members else 1
    for line in current[: max(1, limit + 1)]:
        print(line)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path.cwd(), help="Base directory for local cache paths")
    parser.add_argument("--source-zip", help="Override source archive for source and text, relative to --project-root or absolute")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("stats", help="Show KB coverage and provenance").set_defaults(func=command_stats)

    p = sub.add_parser("search", help="Search classes with SQLite FTS")
    p.add_argument("term")
    p.add_argument("--limit", type=int, default=30)
    p.add_argument("--side", choices=["client", "server", "shared"])
    p.add_argument("--system")
    p.add_argument("--kind")
    p.set_defaults(func=command_search)

    p = sub.add_parser("member", help="Search methods, constructors, and fields")
    p.add_argument("term")
    p.add_argument("--limit", type=int, default=40)
    p.add_argument("--owner")
    p.add_argument("--kind", choices=["method", "constructor", "field"])
    p.set_defaults(func=command_member)

    p = sub.add_parser("class", help="Show class metadata")
    p.add_argument("name")
    p.add_argument("--members", type=int, default=0, help="Print first N indexed members")
    p.set_defaults(func=command_class)

    p = sub.add_parser("package", help="List packages by prefix")
    p.add_argument("name")
    p.add_argument("--limit", type=int, default=30)
    p.add_argument("--samples", type=int, default=0)
    p.set_defaults(func=command_package)

    p = sub.add_parser("route", help="Show topic-to-package routing")
    p.add_argument("topic", nargs="?")
    p.set_defaults(func=command_route)

    p = sub.add_parser("source", help="Print source excerpt from the local source zip")
    p.add_argument("name")
    p.add_argument("--start", type=int)
    p.add_argument("--end", type=int)
    p.add_argument("--lines", type=int, default=160)
    p.add_argument("--grep")
    p.add_argument("--context", type=int, default=3)
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--case-sensitive", action="store_true")
    p.set_defaults(func=command_source)

    p = sub.add_parser("text", help="Regex/text search across the full local source zip")
    p.add_argument("pattern")
    p.add_argument("--package", help="Limit to package prefix, e.g. net.minecraft.client.renderer")
    p.add_argument("--limit", type=int, default=80)
    p.add_argument("--case-sensitive", action="store_true")
    p.set_defaults(func=command_text)

    p = sub.add_parser("map", help="Show official/intermediary/named mapping row from Loom tiny mappings")
    p.add_argument("name")
    p.add_argument("--members", type=int, default=0, help="Also print up to N mapped member rows")
    p.set_defaults(func=command_map)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
