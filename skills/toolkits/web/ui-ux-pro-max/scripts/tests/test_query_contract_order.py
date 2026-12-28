"""The Query Contract must give one search order for a component bug in a known stack."""

from __future__ import annotations

from pathlib import Path

FILES = [Path(__file__).resolve().parents[2] / "SKILL.md"]
RULE = (
    "For a component bug in a known stack, run the `--domain` search "
    "from item 2 first, then `--stack` for implementation details."
)


def test_component_bug_in_known_stack_runs_domain_first() -> None:
    for path in FILES:
        text = path.read_text(encoding="utf-8")
        assert RULE in text, path
        assert (
            "add a separate domain search only for a distinct design concern"
            not in text
        ), path
