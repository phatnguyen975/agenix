"""Check documented commands against the installed skill."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PREFIX = "<skill-dir>/"
INVOCATION = re.compile(
    r"""(?<![\w/.-])(?:python3?|py -3|node|bash)[ \t]+(["']?)([^\s"'`]+\.(?:py|cjs|js|mjs|sh))\1"""
)


def test_documented_script_paths() -> None:
    for md in [ROOT / "SKILL.md", *(ROOT / "references").rglob("*.md")]:
        text = md.read_text(encoding="utf-8")
        commands = [(m[1], m[2]) for m in INVOCATION.finditer(text)]
        if md.name == "SKILL.md":
            assert ('"', PREFIX + "scripts/search.py") in commands
        for quote, path in commands:
            assert quote == '"' and path.startswith(PREFIX), (md, path)
            target = (ROOT / path.removeprefix(PREFIX)).resolve()
            assert target.is_relative_to(ROOT / "scripts") and target.is_file(), (
                md,
                path,
            )
