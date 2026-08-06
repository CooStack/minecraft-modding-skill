#!/usr/bin/env python3
"""Find Java and Kotlin call sites for a function or method name."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Iterator


SOURCE_LANGUAGES = {
    ".java": "java",
    ".kt": "kotlin",
    ".kts": "kotlin",
}
SKIPPED_DIRECTORY_NAMES = {
    ".git",
    ".gradle",
    ".idea",
    ".worktrees",
    "build",
    "out",
}
JAVA_EXPRESSION_PREFIX_WORDS = {
    "assert",
    "case",
    "do",
    "else",
    "new",
    "return",
    "throw",
    "yield",
}
JAVA_DECLARATION_FOLLOW_WORDS = {"default", "throws"}
KOTLIN_DECLARATION_RE = re.compile(r"\bfun\b")
PACKAGE_RE = re.compile(
    r"(?:^|(?<=;))\s*package\s+"
    r"([A-Za-z_$][\w$]*(?:\.[A-Za-z_$][\w$]*)*)\s*;?",
    re.MULTILINE,
)
IMPORT_RE = re.compile(
    r"(?:^|(?<=;))\s*import\s+(static\s+)?"
    r"([A-Za-z_$][\w$]*(?:\.[A-Za-z_$][\w$]*)*(?:\.\*)?)"
    r"(?:\s+as\s+([A-Za-z_$][\w$]*))?\s*;?",
    re.MULTILINE,
)
TYPE_DECLARATION_RE = re.compile(
    r"\b(enum\s+class|annotation\s+class|fun\s+interface|class|interface|record|enum|object)"
    r"\s+(`[^`\n]+`|[A-Za-z_$][\w$]*)"
)
IDENTIFIER_TOKEN_RE = re.compile(r"`[^`\n]+`|[A-Za-z_$][\w$]*")


@dataclass(frozen=True)
class CallMatch:
    path: str
    line: int
    column: int
    language: str
    kind: str
    qualified: bool
    caller_owner: str | None
    caller_method: str | None
    receiver_type: str | None
    text: str


@dataclass(frozen=True)
class DefinitionMatch:
    owner: str
    path: str
    line: int
    language: str
    owner_kind: str


@dataclass(frozen=True)
class ImplementationMatch:
    owner: str
    path: str
    type_line: int
    method_line: int | None


@dataclass(frozen=True)
class UnresolvedMatch:
    path: str
    line: int
    column: int
    language: str
    reason: str
    text: str


@dataclass(frozen=True)
class ScanResult:
    target: str
    target_owner: str
    count: int
    matches: list[CallMatch]
    definitions: list[DefinitionMatch]
    implementations: list[ImplementationMatch]
    unresolved_candidates: list[UnresolvedMatch]
    errors: list[str]


@dataclass
class MethodDeclaration:
    owner: str
    name: str
    path: Path
    language: str
    line: int
    start: int
    parameters_start: int
    parameters_end: int
    body_start: int
    body_end: int
    is_static: bool = False
    parameter_types: tuple[str, ...] = ()
    is_vararg: bool = False


@dataclass
class TypeDeclaration:
    name: str
    fqn: str
    package: str
    path: Path
    language: str
    kind: str
    line: int
    start: int
    body_start: int
    body_end: int
    raw_supertypes: list[str]
    supertypes: list[str] = field(default_factory=list)


@dataclass
class SourceUnit:
    path: Path
    language: str
    source: str
    masked: str
    package: str
    imports: dict[str, str]
    wildcard_imports: list[str]
    static_method_imports: dict[str, list[str]]
    types: list[TypeDeclaration] = field(default_factory=list)
    methods: list[MethodDeclaration] = field(default_factory=list)


@dataclass
class ProjectIndex:
    units: list[SourceUnit]
    types: dict[str, TypeDeclaration]
    methods: list[MethodDeclaration]
    errors: list[str]


class TargetResolutionError(ValueError):
    def __init__(self, message: str, candidates: list[str] | None = None) -> None:
        super().__init__(message)
        self.candidates = candidates or []


def mask_comments_and_literals(source: str, language: str) -> str:
    """Mask comments and literals while preserving source offsets and newlines."""
    result = list(source)
    stack: list[dict[str, object]] = [
        {"kind": "code", "interpolation": False, "brace_depth": 0}
    ]
    index = 0

    def mask(position: int) -> None:
        if result[position] not in "\r\n":
            result[position] = " "

    def mask_range(start: int, length: int) -> None:
        for position in range(start, min(start + length, len(source))):
            mask(position)

    while index < len(source):
        frame = stack[-1]
        kind = frame["kind"]

        if kind == "code":
            if frame["interpolation"]:
                if source[index] == "{":
                    frame["brace_depth"] = int(frame["brace_depth"]) + 1
                    index += 1
                    continue
                if source[index] == "}":
                    frame["brace_depth"] = int(frame["brace_depth"]) - 1
                    if frame["brace_depth"] == 0:
                        mask(index)
                        stack.pop()
                    index += 1
                    continue
            if source.startswith("//", index):
                mask_range(index, 2)
                stack.append({"kind": "line_comment"})
                index += 2
            elif source.startswith("/*", index):
                mask_range(index, 2)
                stack.append({"kind": "block_comment", "depth": 1})
                index += 2
            elif source.startswith('\"\"\"', index):
                mask_range(index, 3)
                stack.append({"kind": "triple_string"})
                index += 3
            elif source[index] == '"':
                mask(index)
                stack.append({"kind": "string"})
                index += 1
            elif source[index] == "'":
                mask(index)
                stack.append({"kind": "char"})
                index += 1
            else:
                index += 1
            continue

        if kind == "line_comment":
            if source[index] in "\r\n":
                stack.pop()
            else:
                mask(index)
            index += 1
            continue

        if kind == "block_comment":
            if source.startswith("/*", index):
                mask_range(index, 2)
                frame["depth"] = int(frame["depth"]) + 1
                index += 2
            elif source.startswith("*/", index):
                mask_range(index, 2)
                frame["depth"] = int(frame["depth"]) - 1
                index += 2
                if frame["depth"] == 0:
                    stack.pop()
            else:
                mask(index)
                index += 1
            continue

        if kind in {"string", "triple_string"}:
            if language == "kotlin" and source.startswith("${", index):
                mask_range(index, 2)
                stack.append(
                    {"kind": "code", "interpolation": True, "brace_depth": 1}
                )
                index += 2
                continue
            if kind == "triple_string" and source.startswith('\"\"\"', index):
                mask_range(index, 3)
                stack.pop()
                index += 3
                continue
            if kind == "string" and source[index] == '"':
                mask(index)
                stack.pop()
                index += 1
                continue
            if kind == "string" and source[index] == "\\" and index + 1 < len(source):
                mask_range(index, 2)
                index += 2
                continue
            mask(index)
            index += 1
            continue

        if source[index] == "\\" and index + 1 < len(source):
            mask_range(index, 2)
            index += 2
        elif source[index] == "'":
            mask(index)
            stack.pop()
            index += 1
        else:
            mask(index)
            index += 1

    return "".join(result)


def matching_delimiter(
    source: str,
    start: int,
    opening: str,
    closing: str,
) -> int | None:
    depth = 0
    for index in range(start, len(source)):
        character = source[index]
        if character == opening:
            depth += 1
        elif character == closing and not (
            opening == "<" and index > start and source[index - 1] == "-"
        ):
            depth -= 1
            if depth == 0:
                return index
    return None


def matching_opening_delimiter(
    source: str,
    end: int,
    opening: str,
    closing: str,
) -> int | None:
    depth = 0
    for index in range(end, -1, -1):
        character = source[index]
        if character == closing:
            depth += 1
        elif character == opening:
            depth -= 1
            if depth == 0:
                return index
    return None


def skip_whitespace(source: str, start: int) -> int:
    index = start
    while index < len(source) and source[index].isspace():
        index += 1
    return index


def skip_whitespace_backward(source: str, end: int) -> int:
    index = end
    while index > 0 and source[index - 1].isspace():
        index -= 1
    return index


def previous_token(source: str, end: int) -> str:
    cursor = skip_whitespace_backward(source, end)
    if cursor == 0:
        return ""
    if source[cursor - 1].isalnum() or source[cursor - 1] in "_$":
        start = cursor - 1
        while start > 0 and (
            source[start - 1].isalnum() or source[start - 1] in "_$"
        ):
            start -= 1
        return source[start:cursor]
    if cursor >= 2 and source[cursor - 2 : cursor] in {"::", "->", "?."}:
        return source[cursor - 2 : cursor]
    return source[cursor - 1]


def next_word(source: str, start: int) -> str:
    cursor = skip_whitespace(source, start)
    if cursor >= len(source) or not (
        source[cursor].isalpha() or source[cursor] in "_$"
    ):
        return ""
    end = cursor + 1
    while end < len(source) and (
        source[end].isalnum() or source[end] in "_$"
    ):
        end += 1
    return source[cursor:end]


def has_double_colon_before(source: str, start: int) -> bool:
    cursor = skip_whitespace_backward(source, start)
    if cursor == 0 or source[cursor - 1] != ":":
        return False
    cursor = skip_whitespace_backward(source, cursor - 1)
    return cursor > 0 and source[cursor - 1] == ":"


def is_qualified_call(source: str, start: int) -> bool:
    cursor = skip_whitespace_backward(source, start)
    if cursor > 0 and source[cursor - 1] == ".":
        return True
    if cursor > 0 and source[cursor - 1] == ">":
        generic_start = matching_opening_delimiter(source, cursor - 1, "<", ">")
        if generic_start is not None:
            return previous_token(source, generic_start) == "."
    return False


def is_annotation_use(source: str, start: int) -> bool:
    cursor = skip_whitespace_backward(source, start)
    while cursor > 0 and source[cursor - 1] == ".":
        cursor = skip_whitespace_backward(source, cursor - 1)
        while cursor > 0 and (
            source[cursor - 1].isalnum() or source[cursor - 1] in "_$`"
        ):
            cursor -= 1
        cursor = skip_whitespace_backward(source, cursor)
    return cursor > 0 and source[cursor - 1] == "@"


def strip_backtick_identifiers(source: str) -> str:
    result = list(source)
    index = 0
    while index < len(source):
        if source[index] != "`":
            index += 1
            continue
        closing = source.find("`", index + 1)
        if closing < 0:
            closing = len(source) - 1
        for position in range(index, closing + 1):
            if result[position] not in "\r\n":
                result[position] = " "
        index = closing + 1
    return "".join(result)


def is_kotlin_declaration(source: str, name_start: int) -> bool:
    boundary = max(
        source.rfind("{", 0, name_start),
        source.rfind("}", 0, name_start),
        source.rfind(";", 0, name_start),
        source.rfind("=", 0, name_start),
    )
    header = strip_backtick_identifiers(source[boundary + 1 : name_start])
    if KOTLIN_DECLARATION_RE.search(header):
        return True
    return previous_token(source, name_start) in {
        "class",
        "interface",
        "object",
        "typealias",
    }


def is_java_declaration(source: str, name_start: int, open_paren: int) -> bool:
    close_paren = matching_delimiter(source, open_paren, "(", ")")
    if close_paren is None:
        return False
    prefix = previous_token(source, name_start)
    if not prefix or prefix in JAVA_EXPRESSION_PREFIX_WORDS:
        return False
    if prefix in {".", "?.", "::", "->", "=", "(", "[", ",", ":", "?", "!"}:
        return False
    if prefix == ">":
        generic_start = matching_opening_delimiter(
            source,
            skip_whitespace_backward(source, name_start) - 1,
            "<",
            ">",
        )
        if generic_start is not None and previous_token(source, generic_start) in {
            ".",
            "{",
            "}",
            ";",
            "=",
            "(",
            ",",
            ":",
            "return",
        }:
            return False
    prefix_looks_like_type = (
        prefix[-1:].isalnum()
        or prefix[-1:] in {"_", "$", ">", "]"}
    )
    if not prefix_looks_like_type:
        return False
    after = skip_whitespace(source, close_paren + 1)
    if next_word(source, after) in JAVA_DECLARATION_FOLLOW_WORDS:
        return True
    return after < len(source) and source[after] in "{;["


def call_start_after_name(
    source: str,
    name_end: int,
    language: str,
) -> tuple[int, str] | None:
    cursor = skip_whitespace(source, name_end)
    if cursor < len(source) and source[cursor] == "<":
        generic_end = matching_delimiter(source, cursor, "<", ">")
        if generic_end is None:
            return None
        cursor = skip_whitespace(source, generic_end + 1)
    if cursor < len(source) and source[cursor] == "(":
        return cursor, "parenthesized"
    if language == "kotlin" and cursor < len(source) and source[cursor] == "{":
        return cursor, "trailing-lambda"
    return None


def symbol_pattern(symbol: str) -> re.Pattern[str]:
    if (
        not symbol
        or "\n" in symbol
        or "\r" in symbol
        or (symbol.startswith("`") != symbol.endswith("`"))
        or "`" in symbol.strip("`")
    ):
        raise ValueError("symbol must be one function or method name")
    if symbol.startswith("`") and symbol.endswith("`"):
        variants = [re.escape(symbol)]
    elif re.fullmatch(r"[A-Za-z_$][A-Za-z0-9_$]*", symbol) or symbol.isidentifier():
        variants = [re.escape(symbol), re.escape(f"`{symbol}`")]
    else:
        variants = [re.escape(f"`{symbol}`")]
    return re.compile(rf"(?<![\w$`])(?:{'|'.join(variants)})(?![\w$`])")


def unquote_identifier(value: str) -> str:
    return value[1:-1] if value.startswith("`") and value.endswith("`") else value


def inside_backticks(source: str, position: int) -> bool:
    opening = source.rfind("`", 0, position)
    if opening < 0:
        return False
    closing = source.find("`", opening + 1)
    return closing >= position


def split_top_level(value: str, delimiter: str = ",") -> list[str]:
    parts: list[str] = []
    start = 0
    depths = {"<": 0, "(": 0, "[": 0, "{": 0}
    pairs = {">": "<", ")": "(", "]": "[", "}": "{"}
    for index, character in enumerate(value):
        if character in depths:
            depths[character] += 1
        elif character in pairs and not (
            character == ">" and index > 0 and value[index - 1] == "-"
        ):
            depths[pairs[character]] = max(0, depths[pairs[character]] - 1)
        elif character == delimiter and not any(depths.values()):
            parts.append(value[start:index].strip())
            start = index + 1
    parts.append(value[start:].strip())
    return [part for part in parts if part]


def find_header_open_brace(source: str, start: int) -> int | None:
    depths = {"<": 0, "(": 0, "[": 0}
    pairs = {">": "<", ")": "(", "]": "["}
    for index in range(start, len(source)):
        character = source[index]
        if character in depths:
            depths[character] += 1
        elif character in pairs and not (
            character == ">" and index > start and source[index - 1] == "-"
        ):
            depths[pairs[character]] = max(0, depths[pairs[character]] - 1)
        elif character == "{" and not any(depths.values()):
            return index
        elif character in ";=" and not any(depths.values()):
            return None
    return None


def find_top_level_colon(value: str) -> int | None:
    angle_depth = paren_depth = bracket_depth = 0
    for index, character in enumerate(value):
        if character == "<":
            angle_depth += 1
        elif character == ">" and not (index > 0 and value[index - 1] == "-"):
            angle_depth = max(0, angle_depth - 1)
        elif character == "(":
            paren_depth += 1
        elif character == ")":
            paren_depth = max(0, paren_depth - 1)
        elif character == "[":
            bracket_depth += 1
        elif character == "]":
            bracket_depth = max(0, bracket_depth - 1)
        elif character == ":" and not any((angle_depth, paren_depth, bracket_depth)):
            return index
    return None


def strip_annotations(value: str) -> str:
    result = list(value)
    index = 0
    while index < len(value):
        if value[index] != "@":
            index += 1
            continue
        start = index
        index += 1
        while index < len(value) and value[index].isspace():
            index += 1
        first = re.match(r"[A-Za-z_$][\w$]*", value[index:])
        if not first:
            continue
        index += first.end()
        cursor = skip_whitespace(value, index)
        if cursor < len(value) and value[cursor] == ":":
            index = skip_whitespace(value, cursor + 1)
            identifier = re.match(r"[A-Za-z_$][\w$]*", value[index:])
            if not identifier:
                continue
            index += identifier.end()
        while True:
            cursor = skip_whitespace(value, index)
            if cursor >= len(value) or value[cursor] != ".":
                index = cursor
                break
            cursor = skip_whitespace(value, cursor + 1)
            identifier = re.match(r"[A-Za-z_$][\w$]*", value[cursor:])
            if not identifier:
                break
            index = cursor + identifier.end()
        cursor = skip_whitespace(value, index)
        if cursor < len(value) and value[cursor] == "(":
            closing = matching_delimiter(value, cursor, "(", ")")
            index = len(value) if closing is None else closing + 1
        else:
            index = cursor
        for position in range(start, index):
            if result[position] not in "\r\n":
                result[position] = " "
    return "".join(result)


def normalize_type_reference(value: str) -> str:
    text = strip_annotations(value)
    text = re.split(r"\s+by\s+", text, maxsplit=1)[0]
    text = re.sub(
        r"\b(?:public|private|protected|internal|open|final|abstract|sealed|"
        r"data|value|inner|out|in|reified|crossinline|noinline|vararg)\b",
        " ",
        text,
    ).strip()
    match = re.search(
        r"(`[^`\n]+`|[A-Za-z_$][\w$]*)(?:\s*\.\s*"
        r"(`[^`\n]+`|[A-Za-z_$][\w$]*))*",
        text,
    )
    if not match:
        return ""
    raw = re.sub(r"\s*\.\s*", ".", match.group(0))
    return ".".join(unquote_identifier(part) for part in raw.split("."))


def parse_imports(masked: str) -> tuple[dict[str, str], list[str], dict[str, list[str]]]:
    imports: dict[str, str] = {}
    wildcards: list[str] = []
    static_methods: dict[str, list[str]] = {}
    for match in IMPORT_RE.finditer(masked):
        is_static, imported, alias = match.groups()
        if imported.endswith(".*"):
            base = imported[:-2]
            if is_static:
                static_methods.setdefault("*", []).append(base)
            else:
                wildcards.append(base)
            continue
        simple = alias or imported.rsplit(".", 1)[-1]
        if is_static:
            owner, method = imported.rsplit(".", 1)
            static_methods.setdefault(method, []).append(owner)
        else:
            imports[simple] = imported
    return imports, wildcards, static_methods


def parse_raw_supertypes(header: str, language: str) -> list[str]:
    values: list[str] = []
    if language == "java":
        extends = re.search(r"\bextends\b(.*?)(?=\bimplements\b|$)", header)
        implements = re.search(r"\bimplements\b(.*)$", header)
        if extends:
            values.extend(split_top_level(extends.group(1)))
        if implements:
            values.extend(split_top_level(implements.group(1)))
    else:
        colon = find_top_level_colon(header)
        if colon is not None:
            values.extend(split_top_level(header[colon + 1 :]))
    return [normalized for value in values if (normalized := normalize_type_reference(value))]


def parse_type_declarations(unit: SourceUnit) -> list[TypeDeclaration]:
    declarations: list[TypeDeclaration] = []
    for match in TYPE_DECLARATION_RE.finditer(unit.masked):
        if inside_backticks(unit.masked, match.start()):
            continue
        raw_kind, raw_name = match.groups()
        body_start = find_header_open_brace(unit.masked, match.end())
        if body_start is None:
            continue
        body_end = matching_delimiter(unit.masked, body_start, "{", "}")
        if body_end is None:
            body_end = len(unit.masked) - 1
        name = unquote_identifier(raw_name)
        kind = "interface" if "interface" in raw_kind else raw_kind.split()[0]
        header = unit.masked[match.start() : body_start]
        declarations.append(
            TypeDeclaration(
                name=name,
                fqn=f"{unit.package}.{name}" if unit.package else name,
                package=unit.package,
                path=unit.path,
                language=unit.language,
                kind=kind,
                line=unit.source.count("\n", 0, match.start()) + 1,
                start=match.start(),
                body_start=body_start,
                body_end=body_end,
                raw_supertypes=parse_raw_supertypes(header, unit.language),
            )
        )
    declarations.sort(key=lambda declaration: declaration.start)
    for declaration in declarations:
        containers = [
            candidate
            for candidate in declarations
            if candidate.start < declaration.start < candidate.body_end
        ]
        if containers:
            parent = min(containers, key=lambda candidate: candidate.body_end - candidate.body_start)
            declaration.fqn = f"{parent.fqn}.{declaration.name}"
    return declarations


def containing_type(unit: SourceUnit, position: int) -> TypeDeclaration | None:
    candidates = [
        declaration
        for declaration in unit.types
        if declaration.body_start < position < declaration.body_end
    ]
    return min(
        candidates,
        key=lambda declaration: declaration.body_end - declaration.body_start,
        default=None,
    )


def parameter_signature(
    source: str,
    parameters_start: int,
    parameters_end: int,
    language: str,
) -> tuple[tuple[str, ...], bool]:
    raw_parameters = source[parameters_start + 1 : parameters_end]
    parameters = split_top_level(raw_parameters)
    types: list[str] = []
    is_vararg = False
    for parameter in parameters:
        clean = strip_annotations(parameter)
        if language == "kotlin":
            is_vararg = is_vararg or bool(re.search(r"\bvararg\b", clean))
            colon = find_top_level_colon(clean)
            if colon is None:
                types.append("")
                continue
            type_text = clean[colon + 1 :]
            default = type_text.find("=")
            if default >= 0:
                type_text = type_text[:default]
        else:
            is_vararg = is_vararg or "..." in clean
            clean = re.sub(
                r"\b(?:final|volatile|transient)\b|\.\.\.",
                " ",
                clean,
            )
            identifiers = list(IDENTIFIER_TOKEN_RE.finditer(clean))
            if not identifiers:
                types.append("")
                continue
            type_text = clean[: identifiers[-1].start()]
        types.append(normalize_type_reference(type_text))
    return tuple(types), is_vararg


def find_kotlin_function_declarations(unit: SourceUnit) -> list[MethodDeclaration]:
    methods: list[MethodDeclaration] = []
    for candidate in IDENTIFIER_TOKEN_RE.finditer(unit.masked):
        name_start, name_end = candidate.span()
        call_start = call_start_after_name(unit.masked, name_end, "kotlin")
        if call_start is None or call_start[1] != "parenthesized":
            continue
        boundary = max(
            unit.masked.rfind("{", 0, name_start),
            unit.masked.rfind("}", 0, name_start),
            unit.masked.rfind(";", 0, name_start),
            unit.masked.rfind("=", 0, name_start),
        )
        header = strip_backtick_identifiers(unit.masked[boundary + 1 : name_start])
        if not KOTLIN_DECLARATION_RE.search(header):
            continue
        parameters_start = call_start[0]
        parameters_end = matching_delimiter(
            unit.masked, parameters_start, "(", ")"
        )
        if parameters_end is None:
            continue
        cursor = parameters_end + 1
        angle_depth = paren_depth = bracket_depth = 0
        body_start = parameters_end
        body_end = parameters_end
        while cursor < len(unit.masked):
            character = unit.masked[cursor]
            if character == "<":
                angle_depth += 1
            elif character == ">" and unit.masked[cursor - 1 : cursor] != "-":
                angle_depth = max(0, angle_depth - 1)
            elif character == "(":
                paren_depth += 1
            elif character == ")":
                paren_depth = max(0, paren_depth - 1)
            elif character == "[":
                bracket_depth += 1
            elif character == "]":
                bracket_depth = max(0, bracket_depth - 1)
            elif character == "{" and not any((angle_depth, paren_depth, bracket_depth)):
                body_start = cursor
                body_end = matching_delimiter(unit.masked, cursor, "{", "}") or cursor
                break
            elif character == "=" and not any((angle_depth, paren_depth, bracket_depth)):
                body_start = cursor
                newline = unit.masked.find("\n", cursor)
                body_end = len(unit.masked) if newline < 0 else newline
                break
            elif character == ";" and not any((angle_depth, paren_depth, bracket_depth)):
                break
            cursor += 1
        owner_type = containing_type(unit, name_start)
        owner = (
            owner_type.fqn
            if owner_type
            else f"{unit.package}.{unit.path.stem}Kt".strip(".")
        )
        parameter_types, is_vararg = parameter_signature(
            unit.masked,
            parameters_start,
            parameters_end,
            "kotlin",
        )
        methods.append(
            MethodDeclaration(
                owner=owner,
                name=unquote_identifier(candidate.group(0)),
                path=unit.path,
                language=unit.language,
                line=unit.source.count("\n", 0, name_start) + 1,
                start=name_start,
                parameters_start=parameters_start,
                parameters_end=parameters_end,
                body_start=body_start,
                body_end=body_end,
                parameter_types=parameter_types,
                is_vararg=is_vararg,
            )
        )
    return methods


def find_java_method_declarations(unit: SourceUnit) -> list[MethodDeclaration]:
    methods: list[MethodDeclaration] = []
    for candidate in IDENTIFIER_TOKEN_RE.finditer(unit.masked):
        name_start, name_end = candidate.span()
        call_start = call_start_after_name(unit.masked, name_end, "java")
        if call_start is None or call_start[1] != "parenthesized":
            continue
        parameters_start = call_start[0]
        if not is_java_declaration(unit.masked, name_start, parameters_start):
            continue
        owner_type = containing_type(unit, name_start)
        if owner_type is None:
            continue
        parameters_end = matching_delimiter(
            unit.masked, parameters_start, "(", ")"
        )
        if parameters_end is None:
            continue
        cursor = parameters_end + 1
        body_start = parameters_end
        body_end = parameters_end
        while cursor < len(unit.masked):
            character = unit.masked[cursor]
            if character == "{":
                body_start = cursor
                body_end = matching_delimiter(unit.masked, cursor, "{", "}") or cursor
                break
            if character == ";":
                break
            cursor += 1
        header_boundary = max(
            unit.masked.rfind("{", 0, name_start),
            unit.masked.rfind("}", 0, name_start),
            unit.masked.rfind(";", 0, name_start),
        )
        header = unit.masked[header_boundary + 1 : name_start]
        parameter_types, is_vararg = parameter_signature(
            unit.masked,
            parameters_start,
            parameters_end,
            "java",
        )
        methods.append(
            MethodDeclaration(
                owner=owner_type.fqn,
                name=candidate.group(0),
                path=unit.path,
                language=unit.language,
                line=unit.source.count("\n", 0, name_start) + 1,
                start=name_start,
                parameters_start=parameters_start,
                parameters_end=parameters_end,
                body_start=body_start,
                body_end=body_end,
                is_static=bool(re.search(r"\bstatic\b", header)),
                parameter_types=parameter_types,
                is_vararg=is_vararg,
            )
        )
    return methods


def resolve_type_name(
    raw_name: str,
    unit: SourceUnit,
    types: dict[str, TypeDeclaration],
) -> str | None:
    name = normalize_type_reference(raw_name)
    if not name:
        return None
    if name in types:
        return name
    if "." in name:
        first, remainder = name.split(".", 1)
        if first in unit.imports:
            imported = f"{unit.imports[first]}.{remainder}"
            if imported in types:
                return imported
        same_package = f"{unit.package}.{name}" if unit.package else name
        if same_package in types:
            return same_package
    simple = name.rsplit(".", 1)[-1]
    imported = unit.imports.get(simple)
    if imported in types:
        return imported
    same_package = f"{unit.package}.{simple}" if unit.package else simple
    if same_package in types:
        return same_package
    wildcard_matches = [
        f"{package}.{simple}"
        for package in unit.wildcard_imports
        if f"{package}.{simple}" in types
    ]
    if len(wildcard_matches) == 1:
        return wildcard_matches[0]
    global_matches = [fqn for fqn, declaration in types.items() if declaration.name == simple]
    return global_matches[0] if len(global_matches) == 1 else None


def build_project_index(
    roots: list[Path],
    language: str = "all",
) -> ProjectIndex:
    units: list[SourceUnit] = []
    errors: list[str] = []
    for path, source_language in iter_source_files(roots, language):
        try:
            source = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            errors.append(f"{path}: {error}")
            continue
        masked = mask_comments_and_literals(source, source_language)
        package_match = PACKAGE_RE.search(masked)
        package = package_match.group(1) if package_match else ""
        imports, wildcards, static_methods = parse_imports(masked)
        unit = SourceUnit(
            path=path,
            language=source_language,
            source=source,
            masked=masked,
            package=package,
            imports=imports,
            wildcard_imports=wildcards,
            static_method_imports=static_methods,
        )
        unit.types = parse_type_declarations(unit)
        units.append(unit)
    types = {
        declaration.fqn: declaration
        for unit in units
        for declaration in unit.types
    }
    for unit in units:
        for declaration in unit.types:
            declaration.supertypes = [
                resolved
                for raw in declaration.raw_supertypes
                if (resolved := resolve_type_name(raw, unit, types))
            ]
        unit.methods = (
            find_java_method_declarations(unit)
            if unit.language == "java"
            else find_kotlin_function_declarations(unit)
        )
        for method in unit.methods:
            method.parameter_types = tuple(
                resolve_type_name(parameter_type, unit, types) or parameter_type
                for parameter_type in method.parameter_types
            )
    methods = [method for unit in units for method in unit.methods]
    return ProjectIndex(units, types, methods, errors)


def iter_source_files(roots: list[Path], language: str) -> Iterator[tuple[Path, str]]:
    seen: set[Path] = set()
    for root in roots:
        resolved = root.resolve()
        if resolved.is_file():
            source_language = SOURCE_LANGUAGES.get(resolved.suffix.casefold())
            if (
                source_language
                and (language == "all" or source_language == language)
                and resolved not in seen
            ):
                seen.add(resolved)
                yield resolved, source_language
            continue
        for directory, directories, filenames in os.walk(resolved):
            directories[:] = [
                name
                for name in directories
                if name.casefold() not in SKIPPED_DIRECTORY_NAMES
            ]
            for filename in filenames:
                source_language = SOURCE_LANGUAGES.get(Path(filename).suffix.casefold())
                if not source_language or (
                    language != "all" and source_language != language
                ):
                    continue
                candidate = (Path(directory) / filename).resolve()
                if candidate not in seen:
                    seen.add(candidate)
                    yield candidate, source_language


def resolve_target(
    target: str,
    owner: str | None,
    index: ProjectIndex,
) -> tuple[str, str, list[MethodDeclaration]]:
    if "#" in target:
        embedded_owner, target = target.rsplit("#", 1)
        if owner and owner != embedded_owner:
            raise TargetResolutionError("--owner conflicts with the owner in target")
        owner = embedded_owner
    name = unquote_identifier(target)
    symbol_pattern(name)
    named_methods = [method for method in index.methods if method.name == name]
    if owner:
        owner_matches = {owner}
        if owner not in index.types and not any(
            method.owner == owner for method in index.methods
        ):
            simple_matches = {
                method.owner
                for method in named_methods
                if method.owner.rsplit(".", 1)[-1] == owner
            }
            simple_matches.update(
                fqn for fqn, declaration in index.types.items() if declaration.name == owner
            )
            if len(simple_matches) != 1:
                raise TargetResolutionError(
                    f"owner is not uniquely resolved: {owner}",
                    sorted(simple_matches),
                )
            owner_matches = simple_matches
        resolved_owner = next(iter(owner_matches))
        definitions = [
            method
            for method in named_methods
            if method.owner == resolved_owner
        ]
        if not definitions:
            raise TargetResolutionError(
                f"method is not declared on target owner: {resolved_owner}#{name}"
            )
        return resolved_owner, name, definitions
    owners = sorted({method.owner for method in named_methods})
    if not owners:
        raise TargetResolutionError(
            f"method definition not found: {name}; pass --owner when the declaration is outside scanned roots"
        )
    if len(owners) != 1:
        candidates = [
            f"{method.owner}#{name} ({method.path}:{method.line})"
            for method in named_methods
        ]
        raise TargetResolutionError(
            f"method name is ambiguous: {name}; pass --owner or use owner#method",
            candidates,
        )
    resolved_owner = owners[0]
    return resolved_owner, name, [
        method for method in named_methods if method.owner == resolved_owner
    ]


def type_ancestors(
    fqn: str,
    index: ProjectIndex,
    visiting: set[str] | None = None,
) -> set[str]:
    visiting = set() if visiting is None else visiting
    if fqn in visiting:
        return set()
    visiting.add(fqn)
    declaration = index.types.get(fqn)
    if declaration is None:
        return set()
    ancestors = set(declaration.supertypes)
    for supertype in declaration.supertypes:
        ancestors.update(type_ancestors(supertype, index, visiting))
    return ancestors


def method_accepts_arity(method: MethodDeclaration, arity: int | None) -> bool:
    if arity is None:
        return True
    if method.is_vararg:
        return arity >= max(0, len(method.parameter_types) - 1)
    return arity == len(method.parameter_types)


def method_signatures_compatible(
    candidate: MethodDeclaration,
    target: MethodDeclaration,
) -> bool:
    if len(candidate.parameter_types) != len(target.parameter_types):
        return False
    for candidate_type, target_type in zip(
        candidate.parameter_types, target.parameter_types
    ):
        if not candidate_type or not target_type:
            return False
        if candidate_type == target_type:
            continue
        if candidate_type.rsplit(".", 1)[-1] != target_type.rsplit(".", 1)[-1]:
            return False
    return True


def call_argument_count(
    masked: str,
    source: str,
    open_paren: int,
) -> int | None:
    close_paren = matching_delimiter(masked, open_paren, "(", ")")
    if close_paren is None:
        return None
    if not source[open_paren + 1 : close_paren].strip():
        return 0
    argument_text = masked[open_paren + 1 : close_paren]
    angle_depth = paren_depth = bracket_depth = brace_depth = 0
    commas = 0
    for index, character in enumerate(argument_text):
        if character == "<":
            angle_depth += 1
        elif character == ">" and not (
            index > 0 and argument_text[index - 1] == "-"
        ):
            angle_depth = max(0, angle_depth - 1)
        elif character == "(":
            paren_depth += 1
        elif character == ")":
            paren_depth = max(0, paren_depth - 1)
        elif character == "[":
            bracket_depth += 1
        elif character == "]":
            bracket_depth = max(0, bracket_depth - 1)
        elif character == "{":
            brace_depth += 1
        elif character == "}":
            brace_depth = max(0, brace_depth - 1)
        elif character == "," and not any(
            (angle_depth, paren_depth, bracket_depth, brace_depth)
        ):
            commas += 1
    return commas + 1


def dispatch_matches_target(
    receiver_type: str,
    target_owner: str,
    target_definitions: list[MethodDeclaration],
    method_name: str,
    arity: int | None,
    index: ProjectIndex,
) -> bool:
    applicable_targets = [
        method for method in target_definitions if method_accepts_arity(method, arity)
    ]
    if not applicable_targets:
        return False
    if receiver_type == target_owner:
        return True
    receiver_owners = {receiver_type, *type_ancestors(receiver_type, index)}
    dispatch_candidates = [
        method
        for method in index.methods
        if method.owner in receiver_owners
        and method.owner != target_owner
        and method.name == method_name
        and method_accepts_arity(method, arity)
    ]
    if not dispatch_candidates:
        return True
    return all(
        any(
            method_signatures_compatible(candidate, target)
            for target in applicable_targets
        )
        for candidate in dispatch_candidates
    )


def implementation_matches(
    target_owner: str,
    method_name: str,
    index: ProjectIndex,
) -> list[ImplementationMatch]:
    target_type = index.types.get(target_owner)
    if target_type is None or target_type.kind != "interface":
        return []
    implementations: list[ImplementationMatch] = []
    for declaration in index.types.values():
        if declaration.kind == "interface" or target_owner not in type_ancestors(
            declaration.fqn, index
        ):
            continue
        method = next(
            (
                candidate
                for candidate in index.methods
                if candidate.owner == declaration.fqn
                and candidate.name == method_name
                and any(
                    method_signatures_compatible(candidate, target)
                    for target in index.methods
                    if target.owner == target_owner and target.name == method_name
                )
            ),
            None,
        )
        implementations.append(
            ImplementationMatch(
                owner=declaration.fqn,
                path=str(declaration.path),
                type_line=declaration.line,
                method_line=method.line if method else None,
            )
        )
    implementations.sort(key=lambda match: (match.owner, match.path))
    return implementations


def containing_method(unit: SourceUnit, position: int) -> MethodDeclaration | None:
    candidates = [
        method
        for method in unit.methods
        if method.body_start <= position <= method.body_end
    ]
    return min(
        candidates,
        key=lambda method: method.body_end - method.body_start,
        default=None,
    )


def parse_identifier_backward(source: str, end: int) -> tuple[str, int] | None:
    cursor = skip_whitespace_backward(source, end)
    if cursor == 0:
        return None
    if source[cursor - 1] == "`":
        opening = source.rfind("`", 0, cursor - 1)
        if opening < 0:
            return None
        return source[opening:cursor], opening
    start = cursor
    while start > 0 and (
        source[start - 1].isalnum() or source[start - 1] in "_$"
    ):
        start -= 1
    if start == cursor:
        return None
    return source[start:cursor], start


def qualifier_before_call(source: str, name_start: int) -> str | None:
    cursor = skip_whitespace_backward(source, name_start)
    if cursor > 0 and source[cursor - 1] == ">":
        generic_start = matching_opening_delimiter(source, cursor - 1, "<", ">")
        if generic_start is None:
            return None
        cursor = skip_whitespace_backward(source, generic_start)
    if cursor == 0 or source[cursor - 1] != ".":
        return None
    cursor = skip_whitespace_backward(source, cursor - 1)
    while cursor > 0 and source[cursor - 1] in "?!":
        cursor = skip_whitespace_backward(source, cursor - 1)
    parts: list[str] = []
    while True:
        identifier = parse_identifier_backward(source, cursor)
        if identifier is None:
            break
        raw, start = identifier
        parts.append(unquote_identifier(raw))
        cursor = skip_whitespace_backward(source, start)
        if cursor == 0 or source[cursor - 1] != ".":
            break
        cursor = skip_whitespace_backward(source, cursor - 1)
    return ".".join(reversed(parts)) if parts else None


def declaration_segment_start(source: str, end: int) -> int:
    angle_depth = paren_depth = bracket_depth = 0
    index = end - 1
    while index >= 0:
        character = source[index]
        if character == ">":
            angle_depth += 1
        elif character == "<":
            angle_depth = max(0, angle_depth - 1)
        elif character == ")":
            paren_depth += 1
        elif character == "(":
            if paren_depth == 0 and not any((angle_depth, bracket_depth)):
                return index + 1
            paren_depth = max(0, paren_depth - 1)
        elif character == "]":
            bracket_depth += 1
        elif character == "[":
            bracket_depth = max(0, bracket_depth - 1)
        elif character in ";{},\n=" and not any(
            (angle_depth, paren_depth, bracket_depth)
        ):
            return index + 1
        index -= 1
    return 0


def inferred_initializer_type(source: str, start: int) -> str:
    cursor = skip_whitespace(source, start)
    if source.startswith("new", cursor) and (
        cursor + 3 == len(source) or not source[cursor + 3].isalnum()
    ):
        cursor = skip_whitespace(source, cursor + 3)
    match = re.match(
        r"(`[^`\n]+`|[A-Za-z_$][\w$]*)(?:\s*\.\s*"
        r"(`[^`\n]+`|[A-Za-z_$][\w$]*))*",
        source[cursor:],
    )
    if not match:
        return ""
    end = cursor + match.end()
    generic_cursor = skip_whitespace(source, end)
    if generic_cursor < len(source) and source[generic_cursor] == "<":
        generic_end = matching_delimiter(source, generic_cursor, "<", ">")
        if generic_end is not None:
            end = generic_end + 1
    call_cursor = skip_whitespace(source, end)
    if call_cursor >= len(source) or source[call_cursor] != "(":
        return ""
    return normalize_type_reference(source[cursor:end])


def resolve_type_parameter_bound(
    parameter_name: str,
    unit: SourceUnit,
    current_type: TypeDeclaration | None,
    current_method: MethodDeclaration | None,
    index: ProjectIndex,
) -> str | None:
    headers: list[str] = []
    if current_method:
        boundary = max(
            unit.masked.rfind("{", 0, current_method.start),
            unit.masked.rfind("}", 0, current_method.start),
            unit.masked.rfind(";", 0, current_method.start),
        )
        headers.append(unit.masked[boundary + 1 : current_method.body_start])
    if current_type:
        headers.append(unit.masked[current_type.start : current_type.body_start])
    escaped = re.escape(parameter_name)
    patterns = (
        re.compile(rf"(?:<|,)\s*{escaped}\s+extends\s+([^,&>]+)"),
        re.compile(rf"(?:<|,)\s*{escaped}\s*:\s*([^,&>]+)"),
        re.compile(rf"\bwhere\s+{escaped}\s*:\s*([^,&>]+)"),
    )
    for header in headers:
        for pattern in patterns:
            match = pattern.search(header)
            if not match:
                continue
            resolved = resolve_type_name(match.group(1), unit, index.types)
            if resolved:
                return resolved
    return None


def innermost_scope_end(source: str, position: int) -> int | None:
    stack: list[int] = []
    for index, character in enumerate(source[:position]):
        if character == "{":
            stack.append(index)
        elif character == "}" and stack:
            stack.pop()
    if not stack:
        return None
    return matching_delimiter(source, stack[-1], "{", "}")


def variable_type_before_call(
    unit: SourceUnit,
    variable_name: str,
    call_position: int,
    current_type: TypeDeclaration | None,
    current_method: MethodDeclaration | None,
    index: ProjectIndex,
) -> str | None:
    pattern = symbol_pattern(variable_name)
    candidates: list[tuple[int, str]] = []
    for match in pattern.finditer(unit.masked, 0, call_position):
        position = match.start()
        inside_current_method = bool(
            current_method
            and current_method.start <= position <= current_method.body_end
        )
        inside_current_type = bool(
            current_type
            and current_type.body_start <= position <= current_type.body_end
        )
        inside_other_method = any(
            method is not current_method
            and method.body_start <= position <= method.body_end
            for method in unit.methods
        )
        if not inside_current_method and (not inside_current_type or inside_other_method):
            continue
        after = skip_whitespace(unit.masked, match.end())
        before = previous_token(unit.masked, match.start())
        raw_type = ""
        if unit.language == "kotlin":
            if after < len(unit.masked) and unit.masked[after] == ":":
                type_start = skip_whitespace(unit.masked, after + 1)
                cursor = type_start
                depths = {"<": 0, "(": 0, "[": 0}
                pairs = {">": "<", ")": "(", "]": "["}
                while cursor < len(unit.masked):
                    character = unit.masked[cursor]
                    if character in depths:
                        depths[character] += 1
                    elif character in pairs:
                        if character == ")" and depths["("] == 0:
                            break
                        depths[pairs[character]] = max(
                            0, depths[pairs[character]] - 1
                        )
                    elif character in "=,{}\n" and not any(depths.values()):
                        break
                    cursor += 1
                raw_type = unit.masked[type_start:cursor]
            elif before in {"val", "var"} and after < len(unit.masked) and unit.masked[after] == "=":
                raw_type = inferred_initializer_type(unit.masked, after + 1)
        else:
            if after < len(unit.masked) and unit.masked[after] in "=;,)[]":
                segment_start = declaration_segment_start(unit.masked, match.start())
                raw_type = unit.masked[segment_start:match.start()]
                raw_type = re.sub(
                    r"\b(?:public|private|protected|static|final|volatile|transient)\b",
                    " ",
                    raw_type,
                )
                if normalize_type_reference(raw_type) == "var" and unit.masked[after] == "=":
                    raw_type = inferred_initializer_type(unit.masked, after + 1)
        normalized_type = normalize_type_reference(raw_type)
        resolved = resolve_type_name(raw_type, unit, index.types)
        if not resolved and normalized_type:
            resolved = resolve_type_parameter_bound(
                normalized_type,
                unit,
                current_type,
                current_method,
                index,
            )
        if resolved:
            if current_method and position <= current_method.parameters_end:
                scope_end = current_method.body_end
            elif inside_current_method:
                scope_end = innermost_scope_end(unit.masked, position)
            elif inside_current_type:
                scope_end = current_type.body_end if current_type else None
            else:
                scope_end = None
            if scope_end is not None and call_position <= scope_end:
                candidates.append((position, resolved))
    return max(candidates, default=(0, None), key=lambda item: item[0])[1]


def resolve_call_receiver(
    unit: SourceUnit,
    name_start: int,
    method_name: str,
    target_owner: str,
    target_definitions: list[MethodDeclaration],
    index: ProjectIndex,
) -> tuple[str | None, TypeDeclaration | None, MethodDeclaration | None]:
    current_type = containing_type(unit, name_start)
    current_method = containing_method(unit, name_start)
    target_packages = {
        next(
            (
                candidate.package
                for candidate in index.units
                if candidate.path == definition.path
            ),
            "",
        )
        for definition in target_definitions
    }
    qualifier = qualifier_before_call(unit.masked, name_start)
    if qualifier == "this":
        return current_type.fqn if current_type else None, current_type, current_method
    if qualifier == "super":
        return (
            current_type.supertypes[0]
            if current_type and current_type.supertypes
            else None
        ), current_type, current_method
    if qualifier:
        resolved_type = resolve_type_name(qualifier, unit, index.types)
        if resolved_type:
            return resolved_type, current_type, current_method
        if "." not in qualifier:
            variable_type = variable_type_before_call(
                unit,
                qualifier,
                name_start,
                current_type,
                current_method,
                index,
            )
            return variable_type, current_type, current_method
        return None, current_type, current_method
    imported_owners = unit.static_method_imports.get(method_name, [])
    imported_owners.extend(unit.static_method_imports.get("*", []))
    if target_owner in imported_owners:
        return target_owner, current_type, current_method
    kotlin_import = unit.imports.get(method_name)
    if kotlin_import:
        if kotlin_import == f"{next(iter(target_packages), '')}.{method_name}".strip("."):
            return target_owner, current_type, current_method
    if current_type:
        return current_type.fqn, current_type, current_method
    if any(definition.path == unit.path for definition in target_definitions):
        return target_owner, current_type, current_method
    if target_owner.endswith("Kt") and unit.package in target_packages:
        return target_owner, current_type, current_method
    return None, current_type, current_method


def receiver_matches_target(
    receiver_type: str | None,
    target_owner: str,
    index: ProjectIndex,
) -> bool:
    if receiver_type == target_owner:
        return True
    return bool(
        receiver_type
        and target_owner in type_ancestors(receiver_type, index)
    )


def find_callers(
    target: str,
    roots: list[Path],
    language: str = "all",
    include_callable_references: bool = False,
    owner: str | None = None,
) -> ScanResult:
    index = build_project_index(roots, language)
    target_owner, symbol, target_definitions = resolve_target(target, owner, index)
    pattern = symbol_pattern(symbol)
    matches: list[CallMatch] = []
    unresolved_candidates: list[UnresolvedMatch] = []
    for unit in index.units:
        for candidate in pattern.finditer(unit.masked):
            name_start, name_end = candidate.span()
            if is_annotation_use(unit.masked, name_start):
                continue
            if has_double_colon_before(unit.masked, name_start):
                if not include_callable_references:
                    continue
                kind = "callable-reference"
                call_arity = None
            else:
                call_start = call_start_after_name(
                    unit.masked, name_end, unit.language
                )
                if call_start is None:
                    continue
                open_index, call_form = call_start
                if unit.language == "kotlin" and is_kotlin_declaration(
                    unit.masked, name_start
                ):
                    continue
                if (
                    unit.language == "java"
                    and call_form == "parenthesized"
                    and is_java_declaration(unit.masked, name_start, open_index)
                ):
                    continue
                kind = "call"
                call_arity = (
                    call_argument_count(unit.masked, unit.source, open_index)
                    if call_form == "parenthesized"
                    else 1
                )
            receiver_type, current_type, current_method = resolve_call_receiver(
                unit,
                name_start,
                symbol,
                target_owner,
                target_definitions,
                index,
            )
            line = unit.source.count("\n", 0, name_start) + 1
            line_start = unit.source.rfind("\n", 0, name_start) + 1
            line_end = unit.source.find("\n", name_start)
            if line_end < 0:
                line_end = len(unit.source)
            if receiver_type is None:
                unresolved_candidates.append(
                    UnresolvedMatch(
                        path=str(unit.path),
                        line=line,
                        column=name_start - line_start + 1,
                        language=unit.language,
                        reason="receiver type could not be resolved",
                        text=unit.source[line_start:line_end].strip(),
                    )
                )
                continue
            if not receiver_matches_target(receiver_type, target_owner, index):
                continue
            if not dispatch_matches_target(
                receiver_type,
                target_owner,
                target_definitions,
                symbol,
                call_arity,
                index,
            ):
                unresolved_candidates.append(
                    UnresolvedMatch(
                        path=str(unit.path),
                        line=line,
                        column=name_start - line_start + 1,
                        language=unit.language,
                        reason="same-name overload could not be resolved to the target signature",
                        text=unit.source[line_start:line_end].strip(),
                    )
                )
                continue
            matches.append(
                CallMatch(
                    path=str(unit.path),
                    line=line,
                    column=name_start - line_start + 1,
                    language=unit.language,
                    kind=kind,
                    qualified=is_qualified_call(unit.masked, name_start),
                    caller_owner=current_type.fqn if current_type else None,
                    caller_method=current_method.name if current_method else None,
                    receiver_type=receiver_type,
                    text=unit.source[line_start:line_end].strip(),
                )
            )
    matches.sort(key=lambda match: (match.path.casefold(), match.line, match.column))
    unresolved_candidates.sort(
        key=lambda match: (match.path.casefold(), match.line, match.column)
    )
    definitions = [
        DefinitionMatch(
            owner=definition.owner,
            path=str(definition.path),
            line=definition.line,
            language=definition.language,
            owner_kind=index.types.get(definition.owner).kind
            if definition.owner in index.types
            else "top-level",
        )
        for definition in target_definitions
    ]
    return ScanResult(
        target=f"{target_owner}#{symbol}",
        target_owner=target_owner,
        count=len(matches),
        matches=matches,
        definitions=definitions,
        implementations=implementation_matches(target_owner, symbol, index),
        unresolved_candidates=unresolved_candidates,
        errors=index.errors,
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "symbol",
        help="Method name or fully qualified owner#method target",
    )
    parser.add_argument(
        "legacy_roots",
        nargs="*",
        type=Path,
        help="Optional positional search roots (use --root for clarity)",
    )
    parser.add_argument(
        "--root",
        dest="root_options",
        action="append",
        type=Path,
        help="File or directory to scan; may be repeated (default: current directory)",
    )
    parser.add_argument(
        "--language",
        choices=("all", "java", "kotlin"),
        default="all",
        help="Source language to scan (default: all)",
    )
    parser.add_argument(
        "--owner",
        help="Fully qualified declaring class/interface; required when the method name is ambiguous",
    )
    parser.add_argument(
        "--include-callable-references",
        action="store_true",
        help="Include Java/Kotlin ::method references in addition to direct calls",
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable output")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    roots = (args.root_options or []) + args.legacy_roots
    roots = roots or [Path.cwd()]
    missing_roots = [str(root) for root in roots if not root.exists()]
    if missing_roots:
        print(
            f"ERROR: search root does not exist: {', '.join(missing_roots)}",
            file=sys.stderr,
        )
        return 1
    try:
        result = find_callers(
            args.symbol,
            roots,
            args.language,
            args.include_callable_references,
            args.owner,
        )
    except TargetResolutionError as error:
        if args.json:
            print(
                json.dumps(
                    {
                        "error": str(error),
                        "candidates": error.candidates,
                    },
                    ensure_ascii=False,
                    indent=2,
                )
            )
        else:
            print(f"ERROR: {error}", file=sys.stderr)
            for candidate in error.candidates:
                print(f"  {candidate}", file=sys.stderr)
        return 3
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    if args.json:
        print(
            json.dumps(
                {
                    "target": result.target,
                    "target_owner": result.target_owner,
                    "count": result.count,
                    "definitions": [
                        asdict(definition) for definition in result.definitions
                    ],
                    "implementations": [
                        asdict(implementation)
                        for implementation in result.implementations
                    ],
                    "matches": [asdict(match) for match in result.matches],
                    "unresolved_candidates": [
                        asdict(match) for match in result.unresolved_candidates
                    ],
                    "errors": result.errors,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print(f"target    {result.target}")
        for implementation in result.implementations:
            method_line = (
                str(implementation.method_line)
                if implementation.method_line is not None
                else "inherited"
            )
            print(
                f"implements {implementation.owner}  {implementation.path}:"
                f"{implementation.type_line}  method={method_line}"
            )
        if not result.matches:
            print(f"0 call sites for {result.target}.")
        else:
            for match in result.matches:
                print(
                    f"{match.path}:{match.line}:{match.column}  "
                    f"[{match.language}/{match.kind}] receiver={match.receiver_type or '?'}  "
                    f"{match.text}"
                )
    if not args.json and result.unresolved_candidates:
        print(
            f"unresolved {len(result.unresolved_candidates)} same-name call candidates; "
            "inspect JSON output or use GitNexus/LSP"
        )
    for error in result.errors:
        print(f"WARNING: skipped {error}", file=sys.stderr)
    return 1 if result.errors else 0


if __name__ == "__main__":
    sys.exit(main())
