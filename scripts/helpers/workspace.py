"""Git-ignored, worktree-local draft and credential storage."""

import os
from pathlib import Path

from .core import FEATURE, ITEM, git, inside, match, project, require

CREDENTIAL = "credentials/jira.yaml"


def private_path(root: Path, name: str) -> Path:
    root = project(root)
    base = root / ".agenix"
    require(
        not base.is_symlink()
        and base.resolve() == base
        and not (base.exists() and getattr(base.lstat(), "st_file_attributes", 0) & 0x400),
        "Unsafe private workspace",
    )
    path = inside(base, name, private=True)
    relative = path.relative_to(root).as_posix()
    require(not git(root, "ls-files", "--", relative), "Private file is tracked")
    for target in (".agenix/", relative):
        require(
            git(root, "check-ignore", "--", target) == target,
            "Private path must be ignored",
        )
    return path


def draft(root: Path, kind: str, name: str, text: str | None = None) -> str:
    require(kind in {"issues", "reviews", "pull-requests"}, "Unknown draft type")
    match(rf"(?:{ITEM}|[a-z][a-z-]*|{FEATURE}-(?:spec|plan))", name, "draft name")
    path = private_path(root, f"drafts/{kind}/{name}.md")
    if text is not None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(text)
    return path.read_text(encoding="utf-8")


def credentials(root: Path, *, initialize: bool = False) -> Path:
    require(not os.environ.get("CI"), "Personal Jira credentials are unavailable in CI")
    path = private_path(root, CREDENTIAL)
    if initialize and not path.exists():
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with os.fdopen(os.open(path, os.O_CREAT | os.O_WRONLY | os.O_EXCL, 0o600), "wb") as stream:
            stream.write(b'email: ""\napi-token: ""\n')
    require(path.is_file(), "Initialize Jira access first")
    return path
