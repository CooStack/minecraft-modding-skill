#!/usr/bin/env python3
"""查询本地 Minecraft 1.21.1 Mojang 映射知识库。"""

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
        raise SystemExit(f"找不到清单 {path}；先运行 mc1211_build_kb.py 构建知识库")
    return json.loads(path.read_text(encoding="utf-8"))


def connect(db: Path = DEFAULT_DB) -> sqlite3.Connection:
    if not db.exists():
        raise SystemExit(f"找不到数据库 {db}；先运行 mc1211_build_kb.py 构建知识库")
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
        if simple != dotted:
            print(f"未命中完整类名 {query}，按简单类名 {simple} 返回候选 {rows[0]['fqn']}；请核对包名", file=sys.stderr)
        return rows[0]
    if rows:
        print("类名匹配多项，请指定全限定类名：", file=sys.stderr)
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
            raise SystemExit(f"未定位到唯一的类 {args.name}；用 search 加简单类名查候选，再用 class 加完整包名和类名定位")
        payload = dict(row)
        for key in ["extends_json", "implements_json", "imports_json", "annotations_json", "modifiers_json"]:
            payload[key[:-5]] = json.loads(payload.pop(key))
        print_json(payload)
        if args.members:
            members = conn.execute(
                "SELECT kind, name, signature, line, modifiers_json FROM members WHERE owner=? ORDER BY line, kind LIMIT ?",
                (row["fqn"], args.members),
            ).fetchall()
            print("\n成员：")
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
                raise SystemExit(f"未知主题 {args.topic}；可选主题：{', '.join(topics)}")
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
        raise SystemExit(f"找不到文件 {path}；检查 --project-root 指向的项目及本地缓存")
    return path


def source_archive(args: argparse.Namespace) -> Path:
    archive = args.source_zip or load_manifest()["source"]["zip_path"]
    if not archive:
        raise SystemExit("清单未记录外部源码路径；在子命令前用 --source-zip 指定 1.21.1 源码 ZIP")
    return project_file(args, archive)


def source_text_for_class(conn: sqlite3.Connection, source_zip: Path, name: str) -> tuple[sqlite3.Row, str]:
    row = class_lookup(conn, name)
    if not row:
        raise SystemExit(f"未定位到唯一的类 {name}；用 search 加简单类名查候选，再用 source 加完整包名和类名定位")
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
                print(f"\n// 匹配行：{hit}")
                print_lines(source, start, end)
            if not hits:
                print("// 当前类中没有匹配 --grep 的行")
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
        raise SystemExit("清单缺少 mappings.loom_tiny 路径；确认项目已有 Loom 映射缓存后重建知识库")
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
        raise SystemExit(f"Loom 映射未命中 {args.name}；核对 official 名称或含包名的 intermediary、named 类名")
    print(header)
    limit = args.members if args.members else 1
    for line in current[: max(1, limit + 1)]:
        print(line)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path.cwd(), help="解析本地缓存路径的项目根目录，默认当前目录")
    parser.add_argument("--source-zip", help="为 source 和 text 指定源码 ZIP，使用绝对路径或相对 --project-root 的路径；请先核对清单中的 source.sha256")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("stats", help="显示索引覆盖范围和来源").set_defaults(func=command_stats)

    p = sub.add_parser("search", help="用 SQLite 全文索引检索类")
    p.add_argument("term", help="FTS5 检索词，如 RenderType；查完整类名用 class net.minecraft.world.item.ItemStack")
    p.add_argument("--limit", type=int, default=30, help="最多返回的记录数，默认 30")
    p.add_argument("--side", choices=["client", "server", "shared"], help="按索引中的侧别筛选")
    p.add_argument("--system", help="子系统名，可从 stats 的 counts.systems 查看")
    p.add_argument("--kind", help="类型声明种类，如 class、interface 或 enum")
    p.set_defaults(func=command_search)

    p = sub.add_parser("member", help="检索方法、构造器和字段")
    p.add_argument("term", help="成员检索词，如 split")
    p.add_argument("--limit", type=int, default=40, help="最多返回的记录数，默认 40")
    p.add_argument("--owner", help="声明类名称片段或 SQL LIKE 模式")
    p.add_argument("--kind", choices=["method", "constructor", "field"], help="按成员种类筛选")
    p.set_defaults(func=command_member)

    p = sub.add_parser("class", help="查看类元数据和成员")
    p.add_argument("name", help="Mojang 类名，重名时用全限定类名")
    p.add_argument("--members", type=int, default=0, help="按行号列出前 N 个成员，默认 0")
    p.set_defaults(func=command_class)

    p = sub.add_parser("package", help="按包名前缀列出包")
    p.add_argument("name", help="包名前缀，如 net.minecraft.world")
    p.add_argument("--limit", type=int, default=30, help="最多返回的包数，默认 30")
    p.add_argument("--samples", type=int, default=0, help="每个包最多列出的示例类数，默认 0")
    p.set_defaults(func=command_package)

    p = sub.add_parser("route", help="查询主题对应的包")
    p.add_argument("topic", nargs="?", help="主题 ID，如 mob_ai；省略时列出全部主题")
    p.set_defaults(func=command_route)

    p = sub.add_parser("source", help="从本地源码 ZIP 读取指定类的片段")
    p.add_argument("name", help="Mojang 类名，重名时用全限定类名")
    p.add_argument("--start", type=int, help="起始行号（从 1 开始），默认类声明行")
    p.add_argument("--end", type=int, help="结束行号（含），优先于 --lines")
    p.add_argument("--lines", type=int, default=160, help="从起始行读取的行数，默认 160")
    p.add_argument("--grep", help="改为按正则表达式逐行搜索整个文件")
    p.add_argument("--context", type=int, default=3, help="每处 --grep 匹配前后各显示的行数，默认 3")
    p.add_argument("--limit", type=int, default=20, help="最多显示的 --grep 匹配数，默认 20")
    p.add_argument("--case-sensitive", action="store_true", help="--grep 区分大小写")
    p.set_defaults(func=command_source)

    p = sub.add_parser("text", help="在本地源码 ZIP 的 Java 文件中搜索")
    p.add_argument("pattern", help="逐行匹配的正则表达式")
    p.add_argument("--package", help="按包名前缀筛选，如 net.minecraft.client.renderer")
    p.add_argument("--limit", type=int, default=80, help="最多返回的匹配行数，默认 80")
    p.add_argument("--case-sensitive", action="store_true", help="区分大小写")
    p.set_defaults(func=command_text)

    p = sub.add_parser("map", help="从 Loom Tiny 查询 official、intermediary 和 named 映射")
    p.add_argument("name", help="完整类名，包名可用点或斜杠分隔")
    p.add_argument("--members", type=int, default=0, help="同时列出前 N 条成员映射，默认 0")
    p.set_defaults(func=command_map)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        args.func(args)
    except sqlite3.OperationalError as exc:
        if args.command not in ('search', 'member') or not str(exc).startswith(('fts5:', 'unterminated string')):
            raise
        example = ('类名示例：search ItemStack 或 class net.minecraft.world.item.ItemStack'
                   if args.command == 'search' else '成员示例：member split --owner ItemStack')
        raise SystemExit(f'{args.command} 全文检索表达式 {args.term!r} 无效（{exc}）。{example}') from None
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
