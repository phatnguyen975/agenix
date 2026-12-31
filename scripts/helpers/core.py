"""Common boundaries for untrusted project data and external commands."""

import datetime
import json
import os
import re
import subprocess
from pathlib import Path
from typing import Any

Record = dict[str, Any]
MAX_BYTES = 4 * 1024 * 1024
FEATURE = r"F(?:00[1-9]|0[1-9][0-9]|[1-9][0-9]{2,})"
NUMBER = r"(?:0[1-9]|[1-9][0-9]+)"
TICKET = FEATURE + "-T" + NUMBER
TASK = TICKET + "-" + NUMBER
ITEM = rf"(?:{FEATURE}|{TICKET}|{TASK})"
SHA = r"[0-9a-f]{40}"
REPO = r"[\w-]+/[\w.-]+"
UUID = r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}"
JIRA_SITE = r"https://[a-z0-9][a-z0-9-]*\.atlassian\.net"
JIRA_KEY = r"[A-Z][A-Z0-9_]{1,30}"
KEBAB_ID = r"[a-z0-9]+(?:-[a-z0-9]+)*"
MERGE_METHODS = ("merge", "squash", "rebase")
PRODUCT_TYPES = ("web-frontend", "backend", "full-stack", "library", "cli", "infrastructure")
RELEASE_TYPES = ("release", "deployment", "activation", "infrastructure")
PERMISSION_POLICIES = ("allowed", "approval-required", "prohibited")
PERMISSION_ENFORCEMENTS = ("enforced", "documented")
OPERATION_KINDS = ("setup", "build", "start", "check", "test", "service", "migration")
OPERATION_MODES = ("offline", "isolated", "integrated")
STATUSES = ("blocked", "ready", "in-progress", "in-review", "done", "canceled")
TERMINAL_STATUSES = ("done", "canceled")
PRIORITIES = ("critical", "high", "medium", "low")
TICKET_TYPES = ("feature", "fix", "refactor", "test", "chore")
METHODS = ("test-first", "test-after", "manual")
TEST_LEVELS = ("unit", "component", "contract", "integration", "system", "e2e")
VERDICTS = ("pass", "fail", "blocked")


class Invalid(ValueError):
    """A precondition failed before a write."""


class Unavailable(RuntimeError):
    """Missing evidence or an uncertain remote outcome. Reconcile before retry."""


def require(condition: object, message: str) -> None:
    if not condition:
        raise Invalid(message)


def match(pattern: str, value: object, field: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(pattern, value):
        raise Invalid(f"Invalid {field}")
    return value


def choice(value: object, allowed: tuple[str, ...], field: str) -> str:
    if not isinstance(value, str) or value not in allowed:
        raise Invalid(f"Invalid {field}")
    return value


def iso_date(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise Invalid(f"Invalid {field}")
    raw = value.strip()
    if raw != value:
        raise Invalid(f"Invalid {field}")
    try:
        if len(raw) == 10:
            datetime.date.fromisoformat(raw)
        else:
            parsed = datetime.datetime.fromisoformat(raw)
            require("T" in raw or " " in raw, f"Invalid {field}")
            require(parsed.year >= 1970, f"Invalid {field}")
    except ValueError:
        raise Invalid(f"Invalid {field}") from None
    return raw


def mapping(value: object, field: str = "record") -> Record:
    if not isinstance(value, dict) or any(not isinstance(k, str) for k in value):
        raise Invalid(f"Expected a mapping for {field}")
    return value


def rows(value: object, field: str = "items") -> list[Record]:
    if not isinstance(value, list):
        raise Invalid(f"Expected a list for {field}")
    return [mapping(row, field) for row in value]


def one(values: list[Record], field: str) -> Record:
    require(len(values) == 1, f"Missing or ambiguous {field}")
    return values[0]


def unique(pairs: list[tuple[str, Any]]) -> Record:
    result = dict(pairs)
    require(len(result) == len(pairs), "Duplicate key")
    return result


def decode(data: bytes) -> Any:
    try:
        return json.loads(data.decode("utf-8"), object_pairs_hook=unique)
    except (ValueError, RecursionError):
        raise Unavailable("Invalid JSON response") from None


def run(root: Path, args: list[str], body: Record | None = None) -> bytes:
    env = {
        k: v
        for k, v in os.environ.items()
        if not k.upper().startswith(
            (
                "GIT_DIR",
                "GIT_INDEX",
                "GIT_WORK_TREE",
                "GIT_COMMON",
                "GIT_OBJECT",
                "GH_DEBUG",
                "GH_REPO",
            )
        )
    }
    env.update(GIT_OPTIONAL_LOCKS="0", GH_PROMPT_DISABLED="1", GH_NO_UPDATE_NOTIFIER="1")
    try:
        result = subprocess.run(
            args,
            cwd=root,
            env=env,
            input=json.dumps(body).encode() if body is not None else b"",
            capture_output=True,
            timeout=45,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        raise Unavailable(f"{args[0]} unavailable or timed out") from None
    if result.returncode:
        raise Unavailable(f"{args[0]} {args[1]} failed (exit {result.returncode})")
    return result.stdout


def git(root: Path, *args: str) -> str:
    flags = ["-c", "core.quotepath=false"]
    if args[0] != "check-ignore":
        flags.append("--literal-pathspecs")
    return run(root, ["git", *flags, *args]).decode("utf-8").rstrip("\r\n")


def project(path: Path) -> Path:
    root = path.resolve(strict=True)
    require(
        root.is_dir() and Path(git(root, "rev-parse", "--show-toplevel")).resolve() == root,
        "Expected the consuming Git worktree root",
    )
    return root


def inside(root: Path, name: str, *, private: bool = False) -> Path:
    require(
        isinstance(name, str) and name and not re.search(r"[\\:\x00-\x1f*?<>|\"]", name),
        "Unsafe project path",
    )
    current = root
    for part in name.split("/"):
        require(
            part and part == part.rstrip(" .") and part.casefold() not in (".git", ".agenix"),
            "Unsafe path component",
        )
        require(
            not re.fullmatch(r"(?i)(con|prn|aux|nul|com[1-9]|lpt[1-9])(\..*)?", part),
            "Reserved path",
        )
        current /= part
        if current.exists() or current.is_symlink():
            info = current.lstat()
            require(
                not current.is_symlink() and not getattr(info, "st_file_attributes", 0) & 0x400,
                "Links are not permitted",
            )
            if private and current.is_file():
                require(info.st_nlink == 1, "Unsafe private file")
    require(current.resolve().is_relative_to(root), "Path outside owning root")
    return current
