#!/usr/bin/env python3
"""Find candidate color and font literals in HTML style blocks and attributes."""

import argparse
import io
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import override

# Keep each declaration independent so a fallback cannot hide another literal.
LITERALS = re.compile(
    r"(?<!&)#(?:[\da-f]{8}|[\da-f]{6}|[\da-f]{4}|[\da-f]{3})\b"
    + r"|\b(?:rgba?|hsla?)\(\s*[-+.\d][^)]*\)",
    re.IGNORECASE,
)
EXCLUDED = re.compile(
    r"/\*.*?\*/|(?:var|url)\((?:[^()]|\([^()]*\))*\)", re.IGNORECASE | re.DOTALL
)
FONT = re.compile(r"(?:^|[;{])\s*font-family\s*:\s*([^;}]+)", re.IGNORECASE)


class _StyleParser(HTMLParser):
    """Keep each style attribute and style block in its own validation context."""

    def __init__(self) -> None:
        super().__init__()
        self.sections: list[tuple[str, str]] = []
        self.block: bool = False

    @override
    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name == "style" and value:
                self.sections.append(("inline style", value))
        if tag == "style":
            self.block = True

    @override
    def handle_endtag(self, tag: str) -> None:
        if tag == "style":
            self.block = False

    @override
    def handle_data(self, data: str) -> None:
        if self.block:
            self.sections.append(("<style>", data))


def _check_section(content: str, location: str) -> list[str]:
    errors: list[str] = []
    # Ignore selectors such as #abc. A style attribute already contains declarations.
    css = re.sub(r"/\*.*?\*/", "", content, flags=re.DOTALL)
    declarations = (
        [css] if location == "inline style" else re.findall(r"\{([^{}]*)\}", css)
    )
    for block in declarations:
        for match in LITERALS.finditer(EXCLUDED.sub("", block)):
            value = match.group()
            kind = "hex" if value.startswith("#") else value.split("(")[0].lower()
            errors.append(f"Hardcoded {kind} color in {location}: {value}")

    # @font-face defines a family, unlike a declaration that consumes it.
    css = re.sub(r"@font-face\s*\{[^{}]*\}", "", css, flags=re.IGNORECASE)
    for match in FONT.finditer(css):
        family = match[1].strip()
        if not re.match(
            r"var\(|(?:inherit|initial|unset|revert(?:-layer)?)\b",
            family,
            re.IGNORECASE,
        ):
            errors.append(f"Hardcoded font in {location}: {family}")
    return errors


def validate_html(content: str) -> list[str]:
    parser = _StyleParser()
    parser.feed(content)
    parser.close()
    return [
        error
        for location, section in parser.sections
        for error in _check_section(section, location)
    ]


def main() -> int:
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)

    class Arguments(argparse.Namespace):
        def __init__(self) -> None:
            super().__init__()
            self.paths: list[str] = []

    _ = parser.add_argument(
        "paths", nargs="+", help="UTF-8 HTML files or directories (recursive)"
    )
    args = parser.parse_args(namespace=Arguments())
    targets: list[Path] = []
    for name in args.paths:
        path = Path(name)
        if path.is_dir():
            matches = sorted(
                p for p in path.rglob("*.html") if p.is_file() and not p.is_symlink()
            )
            if not matches:
                parser.error(f"No HTML files in {path}")
            targets.extend(matches)
        elif path.is_file():
            targets.append(path)
        else:
            parser.error(f"File not found: {path}")

    count = 0
    for target in targets:
        try:
            errors = validate_html(target.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as exc:
            parser.error(f"{target}: {exc}")
        for error in errors:
            print(f"{target}: {error}")
        count += len(errors)
    print(f"HTML design token scan: files={len(targets)}, findings={count}")
    return int(count > 0)


if __name__ == "__main__":
    sys.exit(main())
