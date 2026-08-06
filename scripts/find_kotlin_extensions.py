#!/usr/bin/env python3
"""Find Kotlin extension-function declarations for a receiver type."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterator


PREFERRED_PACKAGE_SEGMENTS = (
    "extends",
    "extend",
    "util",
    "helper",
    "utils",
    "helpers",
    "tools",
    "tool",
)
SKIPPED_DIRECTORY_NAMES = {".git", ".gradle", ".idea", ".worktrees", "build", "out"}
KOTLIN_JVM_DEFAULT_IMPORT_PACKAGES = {
    "java.lang",
    "kotlin",
    "kotlin.annotation",
    "kotlin.collections",
    "kotlin.comparisons",
    "kotlin.io",
    "kotlin.jvm",
    "kotlin.ranges",
    "kotlin.sequences",
    "kotlin.text",
}
IDENTIFIER = r"(?:`[^`\n]+`|[^\W\d]\w*)"
IDENTIFIER_RE = re.compile(IDENTIFIER)
FUN_RE = re.compile(r"\bfun\b")
PACKAGE_RE = re.compile(rf"^\s*package\s+({IDENTIFIER}(?:\.{IDENTIFIER})*)", re.MULTILINE)
IMPORT_RE = re.compile(
    rf"^\s*import\s+({IDENTIFIER}(?:\.{IDENTIFIER})*(?:\.\*)?)"
    rf"(?:\s+as\s+({IDENTIFIER}))?",
    re.MULTILINE,
)
VISIBILITY_RE = re.compile(r"\b(public|private|protected|internal)\b")
DECLARATION_MODIFIERS = {
    "abstract",
    "actual",
    "const",
    "crossinline",
    "data",
    "enum",
    "expect",
    "external",
    "final",
    "infix",
    "inline",
    "inner",
    "internal",
    "lateinit",
    "noinline",
    "open",
    "operator",
    "out",
    "override",
    "private",
    "protected",
    "public",
    "reified",
    "sealed",
    "suspend",
    "tailrec",
    "value",
    "vararg",
}
ANNOTATION_SUFFIX_RE = re.compile(
    rf"@(?:(?:file|get|set|field|property|receiver|param|setparam|delegate):)?"
    rf"{IDENTIFIER}(?:\.{IDENTIFIER})*\s*$"
)
TYPE_DECLARATION_RE = re.compile(
    r"\b(?:class|interface|object|enum\s+class|annotation\s+class)\b"
)
DECLARATION_START_RE = re.compile(
    r"(?m)^\s*(?:(?:public|private|protected|internal|abstract|final|open|override|"
    r"expect|actual|external|suspend|inline|operator|infix|tailrec|data|sealed|value)\s+)*"
    r"(?:fun|val|var|class|interface|object|typealias|constructor|init|companion)\b"
)


@dataclass(frozen=True)
class ReceiverSpec:
    raw: str
    normalized: str
    base: str
    simple: str
    nullable: bool
    has_type_arguments: bool


@dataclass(frozen=True)
class ExtensionMatch:
    path: str
    line: int
    package: str
    receiver: str
    function: str
    declaration: str
    scope: str
    visibility: str
    importable: bool
    preferred_package: bool
    priority_segment: str | None
    package_rank: int
    match_kind: str


@dataclass(frozen=True)
class ScanResult:
    receiver_query: str
    count: int
    matches: list[ExtensionMatch]
    errors: list[str]


@dataclass(frozen=True)
class SourceUnit:
    path: Path
    source: str
    masked: str
    package: str


def mask_comments_and_literals(source: str) -> str:
    """Mask comments and Kotlin literals while preserving offsets and newlines."""
    result = list(source)
    index = 0
    block_depth = 0
    state = "code"

    def mask(position: int) -> None:
        if result[position] not in "\r\n":
            result[position] = " "

    while index < len(source):
        if state == "code":
            if source.startswith("//", index):
                mask(index)
                mask(index + 1)
                index += 2
                state = "line_comment"
            elif source.startswith("/*", index):
                mask(index)
                mask(index + 1)
                index += 2
                block_depth = 1
                state = "block_comment"
            elif source.startswith('"""', index):
                for offset in range(3):
                    mask(index + offset)
                index += 3
                state = "triple_string"
            elif source[index] == '"':
                mask(index)
                index += 1
                state = "string"
            elif source[index] == "'":
                mask(index)
                index += 1
                state = "char"
            else:
                index += 1
            continue

        if state == "line_comment":
            if source[index] in "\r\n":
                state = "code"
            else:
                mask(index)
            index += 1
            continue

        if state == "block_comment":
            if source.startswith("/*", index):
                mask(index)
                mask(index + 1)
                index += 2
                block_depth += 1
            elif source.startswith("*/", index):
                mask(index)
                mask(index + 1)
                index += 2
                block_depth -= 1
                if block_depth == 0:
                    state = "code"
            else:
                mask(index)
                index += 1
            continue

        if state == "triple_string":
            if source.startswith('"""', index):
                for offset in range(3):
                    mask(index + offset)
                index += 3
                state = "code"
            else:
                mask(index)
                index += 1
            continue

        if source[index] == "\\" and index + 1 < len(source):
            mask(index)
            mask(index + 1)
            index += 2
        elif (state == "string" and source[index] == '"') or (
            state == "char" and source[index] == "'"
        ):
            mask(index)
            index += 1
            state = "code"
        else:
            mask(index)
            index += 1

    return "".join(result)


def matching_delimiter(source: str, start: int, opening: str, closing: str) -> int | None:
    depth = 0
    for index in range(start, len(source)):
        character = source[index]
        if character == opening:
            depth += 1
        elif character == closing and not (
            opening == "<" and closing == ">" and index > start and source[index - 1] == "-"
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


def split_top_level(value: str, delimiter: str = ",") -> list[str]:
    parts: list[str] = []
    start = 0
    depths = {"<": 0, "(": 0, "[": 0}
    pairs = {">": "<", ")": "(", "]": "["}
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


def strip_type_annotations(raw: str) -> str:
    masked = mask_comments_and_literals(raw)
    result = list(raw)
    index = 0
    while index < len(masked):
        if masked[index] != "@":
            index += 1
            continue
        end = skip_annotation(masked, index)
        if end is None:
            index += 1
            continue
        for position in range(index, end):
            if result[position] not in "\r\n":
                result[position] = " "
        index = end
    return "".join(result)


def parse_receiver(raw: str) -> ReceiverSpec:
    normalized = re.sub(r"\s+", "", strip_type_annotations(raw))
    normalized = normalized.replace("`", "")
    nullable = normalized.endswith("?")
    core = normalized[:-1] if nullable else normalized
    base_end = len(core)
    angle_depth = 0
    paren_depth = 0
    for index, character in enumerate(core):
        if character == "<":
            if angle_depth == 0 and paren_depth == 0:
                base_end = index
                break
            angle_depth += 1
        elif character == ">" and not (index > 0 and core[index - 1] == "-"):
            angle_depth = max(0, angle_depth - 1)
        elif character == "(":
            paren_depth += 1
        elif character == ")":
            paren_depth = max(0, paren_depth - 1)
    base = core[:base_end]
    simple = base.rsplit(".", 1)[-1]
    return ReceiverSpec(
        raw=raw.strip(),
        normalized=normalized,
        base=base,
        simple=simple,
        nullable=nullable,
        has_type_arguments=base_end < len(core),
    )


def receiver_type_arguments(receiver: ReceiverSpec) -> list[str]:
    core = receiver.normalized[:-1] if receiver.nullable else receiver.normalized
    if not receiver.has_type_arguments:
        return []
    start = len(receiver.base)
    if start >= len(core) or core[start] != "<":
        return []
    end = matching_delimiter(core, start, "<", ">")
    if end is None:
        return []
    return split_top_level(core[start + 1 : end])


def parse_type_parameter_names(raw: str | None) -> set[str]:
    if not raw:
        return set()
    names: set[str] = set()
    for parameter in split_top_level(raw[1:-1]):
        parameter = strip_type_annotations(parameter).strip()
        match = re.match(
            rf"(?:reified\s+)?(?:in\s+|out\s+)?({IDENTIFIER})",
            parameter.strip(),
        )
        if match:
            names.add(match.group(1).strip("`"))
    return names


def receiver_imports(masked: str) -> tuple[dict[str, str], set[str]]:
    explicit: dict[str, str] = {}
    wildcard_packages: set[str] = set()
    for match in IMPORT_RE.finditer(masked):
        imported = match.group(1).replace("`", "")
        alias = match.group(2)
        if imported.endswith(".*"):
            wildcard_packages.add(imported[:-2])
            continue
        explicit[(alias or imported.rsplit(".", 1)[-1]).strip("`")] = imported
    return explicit, wildcard_packages


def qualify_receiver(
    receiver: ReceiverSpec,
    package_name: str,
    explicit_imports: dict[str, str],
    wildcard_packages: set[str],
    query: ReceiverSpec,
    package_types: set[str],
    type_parameters: set[str] | None = None,
) -> ReceiverSpec:
    type_parameters = type_parameters or set()
    qualified_base = receiver.base
    receiver_parts = receiver.base.split(".")
    if receiver.base not in type_parameters:
        imported_prefix = explicit_imports.get(receiver_parts[0])
        if imported_prefix is not None:
            qualified_base = ".".join((imported_prefix, *receiver_parts[1:]))
        elif package_name and receiver_parts[0] in package_types:
            qualified_base = f"{package_name}.{receiver.base}"
        elif "." in query.base and package_name:
            same_package_base = f"{package_name}.{receiver.base}"
            if same_package_base == query.base:
                qualified_base = same_package_base
        if qualified_base == receiver.base and "." in query.base:
            for wildcard_package in wildcard_packages | KOTLIN_JVM_DEFAULT_IMPORT_PACKAGES:
                wildcard_base = f"{wildcard_package}.{receiver.base}"
                if wildcard_base == query.base:
                    qualified_base = wildcard_base
                    break

    receiver_arguments = receiver_type_arguments(receiver)
    query_arguments = receiver_type_arguments(query)
    if receiver_arguments and len(receiver_arguments) == len(query_arguments):
        qualified_arguments: list[str] = []
        for receiver_argument, query_argument in zip(receiver_arguments, query_arguments):
            if receiver_argument == "*":
                qualified_arguments.append(receiver_argument)
                continue
            qualified_argument = qualify_receiver(
                parse_receiver(receiver_argument),
                package_name,
                explicit_imports,
                wildcard_packages,
                parse_receiver(query_argument),
                package_types,
                type_parameters,
            )
            qualified_arguments.append(qualified_argument.normalized)
        qualified = f"{qualified_base}<{','.join(qualified_arguments)}>"
    else:
        qualified = qualified_base
        if receiver_arguments:
            qualified += f"<{','.join(receiver_arguments)}>"
    if receiver.nullable:
        qualified += "?"
    return parse_receiver(qualified)


def parse_type_parameter_bounds(raw: str | None) -> dict[str, list[ReceiverSpec]]:
    if not raw:
        return {}
    inner = raw[1:-1]
    bounds: dict[str, list[ReceiverSpec]] = {}
    for parameter in split_top_level(inner):
        parameter = strip_type_annotations(parameter).strip()
        match = re.match(
            rf"(?:reified\s+)?(?:in\s+|out\s+)?({IDENTIFIER})\s*:\s*(.+)$",
            parameter,
        )
        if not match:
            continue
        name, bound_text = match.groups()
        bounds.setdefault(name.strip("`"), []).extend(
            parse_receiver(bound) for bound in bound_text.split("&")
        )
    return bounds


def parse_where_bounds(raw: str | None) -> dict[str, list[ReceiverSpec]]:
    if not raw:
        return {}
    bounds: dict[str, list[ReceiverSpec]] = {}
    for parameter in split_top_level(raw):
        parameter = strip_type_annotations(parameter).strip()
        match = re.match(rf"({IDENTIFIER})\s*:\s*(.+)$", parameter)
        if not match:
            continue
        name, bound_text = match.groups()
        bounds.setdefault(name.strip("`"), []).extend(
            parse_receiver(bound) for bound in bound_text.split("&")
        )
    return bounds


def parse_identifier(source: str, start: int) -> tuple[str, int] | None:
    match = IDENTIFIER_RE.match(source, start)
    if not match:
        return None
    return match.group(0), match.end()


def iter_keyword_starts(
    source: str,
    pattern: re.Pattern[str],
    start: int = 0,
) -> Iterator[int]:
    index = start
    while index < len(source):
        if source[index] == "`":
            closing = source.find("`", index + 1)
            index = len(source) if closing < 0 else closing + 1
            continue
        match = pattern.match(source, index)
        if match:
            yield index
            index = match.end()
        else:
            index += 1


def iter_fun_starts(source: str, start: int = 0) -> Iterator[int]:
    yield from iter_keyword_starts(source, FUN_RE, start)


def iter_type_declaration_starts(source: str, start: int = 0) -> Iterator[int]:
    for position in iter_keyword_starts(source, TYPE_DECLARATION_RE, start):
        if position >= 2 and source[position - 2 : position] == "::":
            continue
        yield position


def skip_annotation(masked: str, start: int) -> int | None:
    if start >= len(masked) or masked[start] != "@":
        return None
    index = start + 1
    while index < len(masked) and masked[index].isspace():
        index += 1
    target = parse_identifier(masked, index)
    if target:
        _, target_end = target
        target_cursor = target_end
        while target_cursor < len(masked) and masked[target_cursor].isspace():
            target_cursor += 1
        if target_cursor < len(masked) and masked[target_cursor] == ":":
            index = target_cursor + 1
            while index < len(masked) and masked[index].isspace():
                index += 1
    if index < len(masked) and masked[index] == "[":
        end = matching_delimiter(masked, index, "[", "]")
        return None if end is None else end + 1
    annotation = parse_identifier(masked, index)
    if not annotation:
        return None
    index = annotation[1]
    while True:
        cursor = index
        while cursor < len(masked) and masked[cursor].isspace():
            cursor += 1
        if cursor >= len(masked) or masked[cursor] != ".":
            index = cursor
            break
        cursor += 1
        while cursor < len(masked) and masked[cursor].isspace():
            cursor += 1
        part = parse_identifier(masked, cursor)
        if not part:
            return None
        index = part[1]
    while index < len(masked) and masked[index].isspace():
        index += 1
    if index < len(masked) and masked[index] == "(":
        end = matching_delimiter(masked, index, "(", ")")
        return None if end is None else end + 1
    return index


def skip_receiver_annotations(masked: str, start: int) -> int:
    index = start
    while True:
        while index < len(masked) and masked[index].isspace():
            index += 1
        if index >= len(masked) or masked[index] != "@":
            return index
        next_index = skip_annotation(masked, index)
        if next_index is None:
            return index
        index = next_index


def parse_extension_declaration(
    masked: str,
    fun_start: int,
) -> tuple[str, str, str | None, int] | None:
    index = fun_start + 3
    while index < len(masked) and masked[index].isspace():
        index += 1
    type_parameters = None
    if index < len(masked) and masked[index] == "<":
        end = matching_delimiter(masked, index, "<", ">")
        if end is None:
            return None
        type_parameters = masked[index : end + 1]
        index = end + 1
        while index < len(masked) and masked[index].isspace():
            index += 1
    index = skip_receiver_annotations(masked, index)
    receiver_start = index
    angle_depth = paren_depth = bracket_depth = 0
    while index < len(masked):
        character = masked[index]
        if character == "<":
            angle_depth += 1
        elif character == ">" and not (index > 0 and masked[index - 1] == "-"):
            angle_depth = max(0, angle_depth - 1)
        elif character == "(":
            paren_depth += 1
        elif character == ")":
            paren_depth = max(0, paren_depth - 1)
        elif character == "[":
            bracket_depth += 1
        elif character == "]":
            bracket_depth = max(0, bracket_depth - 1)
        elif character == "." and not any((angle_depth, paren_depth, bracket_depth)):
            identifier_start = index + 1
            while identifier_start < len(masked) and masked[identifier_start].isspace():
                identifier_start += 1
            identifier = parse_identifier(masked, identifier_start)
            if identifier:
                function_name, after_name = identifier
                while after_name < len(masked) and masked[after_name].isspace():
                    after_name += 1
                if after_name < len(masked) and masked[after_name] == "(":
                    receiver = masked[receiver_start:index].strip()
                    if receiver:
                        parameters_end = matching_delimiter(masked, after_name, "(", ")")
                        if parameters_end is None:
                            return None
                        return receiver, function_name, type_parameters, parameters_end
        elif character in "={;}" and not any((angle_depth, paren_depth, bracket_depth)):
            return None
        index += 1
    return None


def parse_where_bounds_after(masked: str, parameters_end: int) -> dict[str, list[ReceiverSpec]]:
    start = parameters_end + 1
    next_function = next(iter_fun_starts(masked, start), None)
    end = next_function if next_function is not None else len(masked)
    depth = {"<": 0, "(": 0, "[": 0}
    pairs = {">": "<", ")": "(", "]": "["}
    for index in range(start, end):
        character = masked[index]
        if character in depth:
            depth[character] += 1
        elif character in pairs and not (
            character == ">" and index > 0 and masked[index - 1] == "-"
        ):
            depth[pairs[character]] = max(0, depth[pairs[character]] - 1)
        elif character in "={;}" and not any(depth.values()):
            end = index
            break
    header = masked[start:end]
    where = re.search(r"\bwhere\b", header)
    if not where:
        return {}
    constraints = header[where.end() :]
    declaration_start = DECLARATION_START_RE.search(constraints)
    if declaration_start:
        constraints = constraints[: declaration_start.start()]
    return parse_where_bounds(constraints)


def classify_open_brace(
    masked: str,
    index: int,
    paren_depth: int = 0,
    bracket_depth: int = 0,
    last_type_end: int | None = None,
    last_top_level_open: int = -1,
) -> str:
    if paren_depth > 0 or bracket_depth > 0:
        return "block"
    boundary = max(masked.rfind("{", 0, index), masked.rfind("}", 0, index), masked.rfind(";", 0, index))
    header = masked[boundary + 1 : index]
    if next(iter_fun_starts(header), None) is not None:
        return "function"
    if last_type_end is not None and last_top_level_open < last_type_end:
        return "type"
    if next(iter_type_declaration_starts(header), None) is not None:
        return "type"
    return "block"


def scope_snapshots(masked: str, positions: list[int]) -> dict[int, tuple[str, ...]]:
    snapshots: dict[int, tuple[str, ...]] = {}
    targets = iter(sorted(positions))
    target = next(targets, None)
    stack: list[str] = []
    paren_depth = 0
    bracket_depth = 0
    type_starts = list(iter_type_declaration_starts(masked))
    type_cursor = 0
    last_type_end: int | None = None
    last_top_level_open = -1
    for index, character in enumerate(masked):
        while type_cursor < len(type_starts) and type_starts[type_cursor] < index:
            type_match = TYPE_DECLARATION_RE.match(masked, type_starts[type_cursor])
            if type_match and paren_depth == 0 and bracket_depth == 0:
                last_type_end = type_match.end()
            type_cursor += 1
        while target is not None and target == index:
            snapshots[target] = tuple(stack)
            target = next(targets, None)
        if character == "{":
            stack.append(
                classify_open_brace(
                    masked,
                    index,
                    paren_depth,
                    bracket_depth,
                    last_type_end,
                    last_top_level_open,
                )
            )
            if paren_depth == 0 and bracket_depth == 0:
                last_top_level_open = index
        elif character == "}" and stack:
            stack.pop()
        elif character == "(":
            paren_depth += 1
        elif character == ")":
            paren_depth = max(0, paren_depth - 1)
        elif character == "[":
            bracket_depth += 1
        elif character == "]":
            bracket_depth = max(0, bracket_depth - 1)
    return snapshots


def top_level_type_names(masked: str) -> set[str]:
    starts = list(iter_type_declaration_starts(masked))
    snapshots = scope_snapshots(masked, starts)
    names: set[str] = set()
    for start in starts:
        if snapshots.get(start):
            continue
        declaration = TYPE_DECLARATION_RE.match(masked, start)
        if declaration is None:
            continue
        index = declaration.end()
        while index < len(masked) and masked[index].isspace():
            index += 1
        identifier = parse_identifier(masked, index)
        if identifier:
            names.add(identifier[0].strip("`"))
    return names


def declaration_scope(context: tuple[str, ...]) -> str:
    if not context:
        return "top-level"
    if "function" in context:
        return "local"
    last_type = max((index for index, scope in enumerate(context) if scope == "type"), default=-1)
    if last_type >= 0 and "block" not in context[last_type + 1 :]:
        return "member"
    return "local"


def declaration_visibility(masked: str, fun_start: int, scope: str) -> str:
    if scope == "local":
        return "local"
    cursor = fun_start
    while cursor > 0:
        while cursor > 0 and masked[cursor - 1].isspace():
            cursor -= 1

        annotation_end = cursor
        if annotation_end > 0 and masked[annotation_end - 1] == ")":
            annotation_start = matching_opening_delimiter(
                masked,
                annotation_end - 1,
                "(",
                ")",
            )
            if annotation_start is None:
                break
            annotation_end = annotation_start
        annotation = ANNOTATION_SUFFIX_RE.search(masked, 0, annotation_end)
        if annotation:
            cursor = annotation.start()
            continue

        identifier_end = cursor
        identifier_start = identifier_end
        while identifier_start > 0 and (
            masked[identifier_start - 1].isalnum() or masked[identifier_start - 1] == "_"
        ):
            identifier_start -= 1
        if identifier_start == identifier_end:
            break
        modifier = masked[identifier_start:identifier_end]
        if modifier not in DECLARATION_MODIFIERS:
            break
        if VISIBILITY_RE.fullmatch(modifier):
            return modifier
        cursor = identifier_start
    return "public"


def package_priority(package_name: str) -> tuple[int, str | None]:
    segments = [segment.casefold() for segment in package_name.split(".") if segment]
    for rank, preferred in enumerate(PREFERRED_PACKAGE_SEGMENTS):
        if preferred in segments:
            return rank, preferred
    return len(PREFERRED_PACKAGE_SEGMENTS), None


def receiver_matches(
    query: ReceiverSpec,
    declaration: ReceiverSpec,
    bounds: dict[str, list[ReceiverSpec]],
    type_parameters: set[str],
) -> str | None:
    substitutions: dict[str, str] = {}

    def without_variance(value: str) -> str:
        return re.sub(r"^(?:in|out)", "", value)

    def base_matches(query_type: ReceiverSpec, candidate_type: ReceiverSpec) -> bool:
        if "." in query_type.base:
            return query_type.base == candidate_type.base
        return query_type.simple == candidate_type.simple

    def type_matches(
        query_type: ReceiverSpec,
        candidate_type: ReceiverSpec,
        top_level: bool,
    ) -> bool:
        if candidate_type.base in type_parameters and not candidate_type.has_type_arguments:
            if top_level:
                if query_type.nullable and not candidate_type.nullable:
                    return False
            elif query_type.nullable != candidate_type.nullable:
                return False
            parameter_bounds = bounds.get(candidate_type.base, [])
            if parameter_bounds and not any(
                type_matches(query_type, bound, top_level) for bound in parameter_bounds
            ):
                return False
            normalized_query = query_type.normalized
            previous = substitutions.get(candidate_type.base)
            if previous is not None:
                return previous == normalized_query
            substitutions[candidate_type.base] = normalized_query
            return True

        if not base_matches(query_type, candidate_type):
            return False
        if top_level:
            if query_type.nullable and not candidate_type.nullable:
                return False
        elif query_type.nullable != candidate_type.nullable:
            return False

        query_arguments = receiver_type_arguments(query_type)
        candidate_arguments = receiver_type_arguments(candidate_type)
        if not query_arguments:
            return True
        if len(query_arguments) != len(candidate_arguments):
            return False
        for query_argument, candidate_argument in zip(query_arguments, candidate_arguments):
            candidate_argument = without_variance(candidate_argument)
            if candidate_argument == "*":
                continue
            query_argument = without_variance(query_argument)
            if not type_matches(
                parse_receiver(query_argument),
                parse_receiver(candidate_argument),
                False,
            ):
                return False
        return True

    if not type_matches(query, declaration, True):
        return None
    if declaration.base in type_parameters:
        return "type-bound" if bounds.get(declaration.base) else "type-parameter"
    if not query.nullable and declaration.nullable:
        return "nullable-receiver"
    if "." in query.base:
        return "exact"
    if declaration.has_type_arguments and not query.has_type_arguments:
        return "generic-receiver"
    return "exact-simple"


def iter_kotlin_files(roots: list[Path]) -> Iterator[Path]:
    seen: set[Path] = set()
    for root in roots:
        resolved = root.resolve()
        if resolved.is_file():
            if resolved.suffix.casefold() == ".kt" and resolved not in seen:
                seen.add(resolved)
                yield resolved
            continue
        for directory, directories, filenames in os.walk(resolved):
            directories[:] = [
                name for name in directories if name.casefold() not in SKIPPED_DIRECTORY_NAMES
            ]
            for filename in filenames:
                if not filename.casefold().endswith(".kt"):
                    continue
                candidate = (Path(directory) / filename).resolve()
                if candidate not in seen:
                    seen.add(candidate)
                    yield candidate


def find_extensions(
    receiver_name: str,
    roots: list[Path],
    function_pattern: re.Pattern[str] | None = None,
) -> ScanResult:
    query = parse_receiver(receiver_name)
    matches: list[ExtensionMatch] = []
    errors: list[str] = []
    units: list[SourceUnit] = []
    package_types: dict[str, set[str]] = {}
    for path in iter_kotlin_files(roots):
        try:
            source = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            errors.append(f"{path}: {error}")
            continue
        masked = mask_comments_and_literals(source)
        package_match = PACKAGE_RE.search(masked)
        package_name = package_match.group(1).replace("`", "") if package_match else ""
        units.append(SourceUnit(path, source, masked, package_name))
        package_types.setdefault(package_name, set()).update(top_level_type_names(masked))

    for unit in units:
        path = unit.path
        source = unit.source
        masked = unit.masked
        package_name = unit.package
        candidates: list[tuple[int, str, str, str | None, int]] = []
        for fun_start in iter_fun_starts(masked):
            parsed = parse_extension_declaration(masked, fun_start)
            if parsed:
                receiver, function, type_parameters, parameters_end = parsed
                candidates.append(
                    (fun_start, receiver, function, type_parameters, parameters_end)
                )
        snapshots = scope_snapshots(masked, [candidate[0] for candidate in candidates])
        explicit_imports, wildcard_packages = receiver_imports(masked)
        package_type_names = package_types.get(package_name, set())
        rank, priority_segment = package_priority(package_name)
        for fun_start, receiver_raw, function, type_parameters, parameters_end in candidates:
            declaration = parse_receiver(receiver_raw)
            if function_pattern and not function_pattern.search(function.strip("`")):
                continue
            bounds = parse_type_parameter_bounds(type_parameters)
            type_parameter_names = parse_type_parameter_names(type_parameters)
            for name, where_bounds in parse_where_bounds_after(masked, parameters_end).items():
                bounds.setdefault(name, []).extend(where_bounds)
                type_parameter_names.add(name)
            resolved_declaration = qualify_receiver(
                declaration,
                package_name,
                explicit_imports,
                wildcard_packages,
                query,
                package_type_names,
                type_parameter_names,
            )
            resolved_bounds = {
                name: [
                    qualify_receiver(
                        bound,
                        package_name,
                        explicit_imports,
                        wildcard_packages,
                        query,
                        package_type_names,
                        type_parameter_names,
                    )
                    for bound in receiver_bounds
                ]
                for name, receiver_bounds in bounds.items()
            }
            match_kind = receiver_matches(
                query,
                resolved_declaration,
                resolved_bounds,
                type_parameter_names,
            )
            if not match_kind:
                continue
            scope = declaration_scope(snapshots.get(fun_start, ()))
            visibility = declaration_visibility(masked, fun_start, scope)
            matches.append(
                ExtensionMatch(
                    path=str(path),
                    line=source.count("\n", 0, fun_start) + 1,
                    package=package_name,
                    receiver=receiver_raw,
                    function=function.strip("`"),
                    declaration=f"fun {receiver_raw}.{function}(...)",
                    scope=scope,
                    visibility=visibility,
                    importable=scope == "top-level" and visibility in {"public", "internal"},
                    preferred_package=priority_segment is not None,
                    priority_segment=priority_segment,
                    package_rank=rank,
                    match_kind=match_kind,
                )
            )
    matches.sort(key=lambda item: (item.package_rank, item.path.casefold(), item.line))
    return ScanResult(receiver_name, len(matches), matches, errors)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receiver", help="Receiver type, for example Entity or List<String>")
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
        "--function",
        help="Optional regular expression applied to extension function names",
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable output")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    roots = (args.root_options or []) + args.legacy_roots
    roots = roots or [Path.cwd()]
    missing_roots = [str(root) for root in roots if not root.exists()]
    if missing_roots:
        print(f"ERROR: search root does not exist: {', '.join(missing_roots)}", file=sys.stderr)
        return 1
    try:
        function_pattern = re.compile(args.function) if args.function else None
    except re.error as error:
        print(f"ERROR: invalid --function regex: {error}", file=sys.stderr)
        return 2
    result = find_extensions(args.receiver, roots, function_pattern)
    if args.json:
        print(
            json.dumps(
                {
                    "receiver_query": result.receiver_query,
                    "count": result.count,
                    "matches": [asdict(match) for match in result.matches],
                    "errors": result.errors,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    elif not result.matches:
        print(f"0 matches for {result.receiver_query}.")
    else:
        for match in result.matches:
            priority = "preferred" if match.preferred_package else "normal"
            package_name = match.package or "<default>"
            print(
                f"{priority:<9} {match.path}:{match.line}  {package_name}  "
                f"{match.scope}/{match.visibility}  {match.declaration}  ({match.match_kind})"
            )
    for error in result.errors:
        print(f"WARNING: skipped {error}", file=sys.stderr)
    return 1 if result.errors else 0


if __name__ == "__main__":
    sys.exit(main())
