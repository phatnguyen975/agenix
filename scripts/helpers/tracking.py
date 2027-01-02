"""Shared identity checks, Markdown/ADF conversion and reconciliation for native trackers."""

import re
from typing import Protocol

from .core import (
    ITEM,
    TASK,
    TERMINAL_STATUSES,
    TICKET,
    Invalid,
    Record,
    Unavailable,
    match,
    require,
)

INLINE = re.compile(r"(\*\*([^*\n]+)\*\*|`([^`\n]+)`|\[([^\]\n]+)\]\((https://[^)\s]+)\))")
AUTOLINK = re.compile(r"<https://[^>\s]+>")


class Tracker(Protocol):
    def get(self, key: str) -> Record: ...
    def children(self, key: str) -> list[Record]: ...
    def search(self, item: str) -> list[Record]: ...
    def comments(self, key: str) -> list[Record]: ...
    def prerequisites(self, issue: Record) -> set[str]: ...


def strip_code(markdown: str) -> str:
    """Remove fenced code blocks and inline code spans before scanning prose."""
    kept: list[str] = []
    fence = ""
    for line in markdown.splitlines():
        delimiter = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if re.fullmatch(rf" {{0,3}}{fence[0]}{{{len(fence)},}}\s*", line):
                fence = ""
        elif delimiter:
            fence = delimiter[1]
        else:
            kept.append(re.sub(r"`[^`\n]+`", "", line))
    return "\n".join(kept)


def has_placeholder(text: str, *, markdown: bool = False) -> bool:
    sample = strip_code(text) if markdown else text
    sample = AUTOLINK.sub("", sample)
    return bool(re.search(r"<[^\s<>](?:[^<>]*[^\s<>])?>", sample))


def verify_dependencies(
    tracker: Tracker, issue: Record, expected: dict[str, str], *, native: bool
) -> None:
    if native:
        require(
            tracker.prerequisites(issue) == set(expected.values()),
            "Native dependency mismatch",
        )
    else:
        for item in expected:
            require(
                re.search(rf"(?<![\w-]){item}(?![\w-])", issue.get("description", "")),
                "Missing approved dependency ID",
            )


def parse_remote_metadata(description: str, item_id: str) -> tuple[list[str], list[str]]:
    """Extract covers and depends-on IDs from a rendered native ticket or task description."""
    covers: list[str] = []
    depends: list[str] = []
    cover_match = re.search(r"(?im)^(?:-\s+)?(?:\*\*)?Covers:(?:\*\*)?\s*(.+)$", description)
    if cover_match:
        covers = [part.strip(" `") for part in cover_match[1].split(",") if part.strip(" `")]
    dep_pattern = TASK if re.fullmatch(TASK, item_id) else TICKET
    section = re.search(
        r"(?ims)^(?:#{1,6}\s+)?Dependencies\s*\n(.*?)(?=^#{1,6}\s+|\Z)",
        description,
    )
    if section:
        body = section[1].strip()
        if body.casefold() != "none":
            for found in re.findall(rf"(?<![\w-])({dep_pattern})(?![\w-])", body):
                if found not in depends:
                    depends.append(found)
    return covers, depends


def identity(summary: str) -> str:
    found = re.match(rf"^({ITEM})(?=[:\s]|$)", summary)
    return found[1] if found else ""


def _normalize_assignees(value: str | list[str]) -> list[str]:
    if isinstance(value, str):
        return [value] if value else []
    return [v for v in value if isinstance(v, str) and v]


def _owner_assignees(record: Record) -> list[str]:
    if "assignees" in record and isinstance(record["assignees"], list):
        return [v for v in record["assignees"] if isinstance(v, str) and v]
    owner = record.get("assignee")
    return [owner] if isinstance(owner, str) and owner else []


def prepare(
    tracker: Tracker,
    item: str,
    parent: str | None,
    assignee: str | list[str],
    *,
    create: bool,
) -> Record | None:
    match(ITEM, item, "Agenix ID")
    require("-T" in item and bool(parent) == (item.count("-") == 2), "Invalid item level")
    wanted = _normalize_assignees(assignee)
    require(
        bool(wanted) and len(wanted) == len(set(wanted)),
        "Missing or duplicate assignee",
    )
    if parent:
        owner = tracker.get(parent)
        owner_set = _owner_assignees(owner)
        require(
            owner["item"] == item.rsplit("-", 1)[0] and set(owner_set) == set(wanted),
            "Parent or assignee changed",
        )
        require(owner["status"] not in TERMINAL_STATUSES, "Parent closed")
    existing = tracker.search(item)
    require(len(existing) <= 1, "Duplicate native items")
    if existing:
        old = existing[0]
        require(
            old["parent"] == parent
            and set(_owner_assignees(old)) == set(wanted)
            and old["item"] == item,
            "Conflicting native item",
        )
        return old
    if create is not True:
        raise Unavailable("No confirmed match. Reconcile the earlier attempt before creating")
    return None


def confirm(record: Record, **expected: object) -> Record:
    if any(record.get(k) != v for k, v in expected.items()):
        raise Unavailable(
            f"Read-back mismatch on {record.get('key', 'item')}. Reconcile before retry"
        )
    return record


def content(text: str) -> str:
    if (
        not isinstance(text, str)
        or not text.strip()
        or "<!--" in strip_code(text)
        or has_placeholder(text, markdown=True)
    ):
        raise Invalid("Empty content or unfilled template")
    return text.strip()


def _inline_adf(text: str) -> list[Record]:
    nodes: list[Record] = []
    position = 0
    for found in INLINE.finditer(text):
        if found.start() > position:
            nodes.append({"type": "text", "text": text[position : found.start()]})
        if found[2] is not None:
            nodes.append({"type": "text", "text": found[2], "marks": [{"type": "strong"}]})
        elif found[3] is not None:
            nodes.append({"type": "text", "text": found[3], "marks": [{"type": "code"}]})
        else:
            nodes.append(
                {
                    "type": "text",
                    "text": found[4],
                    "marks": [{"type": "link", "attrs": {"href": found[5]}}],
                }
            )
        position = found.end()
    if position < len(text):
        nodes.append({"type": "text", "text": text[position:]})
    return nodes or [{"type": "text", "text": text}]


def _split_row(line: str) -> list[str]:
    stripped = line.strip().removeprefix("|").removesuffix("|")
    return [cell.strip() for cell in stripped.split("|")]


def _is_table_sep(line: str, columns: int) -> bool:
    cells = _split_row(line)
    return len(cells) == columns and all(re.fullmatch(r":?-{3,}:?", c) for c in cells)


def adf(text: str) -> Record:
    """Convert standard Markdown (headings, lists, tables, code, inline marks) to Jira ADF v1."""
    lines = content(text).splitlines()
    blocks: list[Record] = []
    index = 0
    while index < len(lines):
        line = lines[index]
        if not line.strip():
            index += 1
            continue
        fence = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            delimiter = fence[1]
            lang = fence[2].strip()
            code_lines: list[str] = []
            index += 1
            while index < len(lines) and not re.fullmatch(
                rf" {{0,3}}{delimiter[0]}{{{len(delimiter)},}}\s*", lines[index]
            ):
                code_lines.append(lines[index])
                index += 1
            if index < len(lines):
                index += 1
            node: Record = {
                "type": "codeBlock",
                "content": [{"type": "text", "text": "\n".join(code_lines)}],
            }
            if lang:
                node["attrs"] = {"language": lang}
            blocks.append(node)
            continue
        heading = re.match(r"^(#{1,6})\s+(.+)", line)
        if heading:
            blocks.append(
                {
                    "type": "heading",
                    "attrs": {"level": len(heading[1])},
                    "content": _inline_adf(heading[2].strip()),
                }
            )
            index += 1
            continue
        if (
            "|" in line
            and index + 1 < len(lines)
            and _is_table_sep(lines[index + 1], len(_split_row(line)))
        ):
            headers = _split_row(line)
            table_rows: list[Record] = [
                {
                    "type": "tableRow",
                    "content": [
                        {
                            "type": "tableHeader",
                            "content": [{"type": "paragraph", "content": _inline_adf(cell)}],
                        }
                        for cell in headers
                    ],
                }
            ]
            index += 2
            while index < len(lines) and lines[index].strip() and "|" in lines[index]:
                cells = _split_row(lines[index])
                if len(cells) != len(headers):
                    break
                table_rows.append(
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableCell",
                                "content": [{"type": "paragraph", "content": _inline_adf(cell)}],
                            }
                            for cell in cells
                        ],
                    }
                )
                index += 1
            blocks.append({"type": "table", "content": table_rows})
            continue
        if re.match(r"^[-*]\s+(.+)", line):
            items: list[Record] = []
            while index < len(lines):
                bullet = re.match(r"^[-*]\s+(.+)", lines[index])
                if not bullet:
                    break
                items.append(
                    {
                        "type": "listItem",
                        "content": [{"type": "paragraph", "content": _inline_adf(bullet[1])}],
                    }
                )
                index += 1
            blocks.append({"type": "bulletList", "content": items})
            continue
        if re.match(r"^\d+\.\s+(.+)", line):
            items = []
            while index < len(lines):
                ordered = re.match(r"^\d+\.\s+(.+)", lines[index])
                if not ordered:
                    break
                items.append(
                    {
                        "type": "listItem",
                        "content": [{"type": "paragraph", "content": _inline_adf(ordered[1])}],
                    }
                )
                index += 1
            blocks.append({"type": "orderedList", "content": items})
            continue
        para_lines = [line.strip()]
        index += 1
        while (
            index < len(lines)
            and lines[index].strip()
            and not re.match(r"^(?:#{1,6}\s+|[-*]\s+|\d+\.\s+| {0,3}(?:`{3,}|~{3,}))", lines[index])
            and not (
                "|" in lines[index]
                and index + 1 < len(lines)
                and _is_table_sep(lines[index + 1], len(_split_row(lines[index])))
            )
        ):
            para_lines.append(lines[index].strip())
            index += 1
        blocks.append({"type": "paragraph", "content": _inline_adf(" ".join(para_lines))})
    return {"type": "doc", "version": 1, "content": blocks}


def plain(doc: Record | None) -> str:
    """Extract deterministic plain text from an ADF document for read-back checks."""
    if not doc:
        return ""
    kind = doc.get("type")
    if kind == "text":
        text = str(doc.get("text", ""))
        for mark in doc.get("marks", []):
            if isinstance(mark, dict) and mark.get("type") == "link":
                href = (mark.get("attrs") or {}).get("href")
                if isinstance(href, str) and href and href != text:
                    return f"[{text}]({href})"
        return text
    if kind == "inlineCard":
        url = (doc.get("attrs") or {}).get("url")
        return str(url) if isinstance(url, str) else ""
    if kind == "hardBreak":
        return "\n"
    children = doc.get("content", [])
    if kind == "heading":
        raw_level = (doc.get("attrs") or {}).get("level", 2)
        level = raw_level if isinstance(raw_level, int) and 1 <= raw_level <= 6 else 2
        text = "".join(plain(c) for c in children)
        return f"{'#' * level} {text}" if text else ""
    if kind in {"paragraph", "codeBlock"}:
        return "".join(plain(c) for c in children)
    if kind == "tableRow":
        return " | ".join(plain(c) for c in children)
    if kind in {"tableCell", "tableHeader", "listItem"}:
        return "\n".join(part for c in children if (part := plain(c)))
    return "\n".join(part for c in children if (part := plain(c)))
