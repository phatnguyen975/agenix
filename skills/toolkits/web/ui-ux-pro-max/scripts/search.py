#!/usr/bin/env python3
"""
UI/UX Pro Max Search - BM25 search engine for UI/UX style guides
Usage: python search.py "<query>" [--domain <domain> | --stack <stack>] [--max-results 3]
       python search.py "<query>" --design-system [-p "Project Name"]
       python search.py "<query>" --design-system --tokens dtcg|css
       python search.py "<query>" --design-system --persist [-p "Project Name"] --output-dir "<project-root>" [--page "dashboard"]
       python search.py "<query>" --design-system --persist --preview [-p "Project Name"] --output-dir "<project-root>"
       python search.py "<query>" --design-system --variance 8 --motion 9 --density 7

Use --help for the available domains and stacks.

Design dials (1-10, only with --design-system):
  --variance   DESIGN_VARIANCE: 1=centered/minimal, 10=bold/asymmetric
  --motion     MOTION_INTENSITY: 1=subtle, 10=complex; attaches a GSAP snippet from motion.csv
  --density    VISUAL_DENSITY: 1=spacious, 10=dense/dashboard; overrides the spacing scale

Token export (only with --design-system):
  --tokens dtcg  Print DTCG-style JSON (color, font, semantic layers)
  --tokens css   Print :root CSS variables
                 With --persist, both formats save tokens.json. CSS also saves tokens.css.

Persistence (Master + Overrides pattern):
  --persist      Save design system to design-system/<project-slug>/MASTER.md
  --output-dir   Directory the design-system/ folder is created under (defaults to cwd --
                 always pass this explicitly, pointed at the project root)
  --page         Also create a page-specific override file in design-system/<project-slug>/pages/
                 Token files are master-level only; --page does not emit page-specific tokens
  --force        Overwrite requested files. Existing files are skipped individually by default.
  --preview      Write preview.html for the generated system (requires --design-system).
                 With --persist, the file is written next to MASTER.md. Without --persist,
                 it is written to --output-dir or to a temp file whose path is printed.
  --lang         Set the preview language tag (e.g. ar, he, zh-Hant); a zh-Hant/zh-Hans tag also selects CJK fonts
  --direction    Set the preview text direction (ltr or rtl)
"""

from __future__ import annotations

import argparse
import io
import json as json_module
import os
import sys
from typing import NoReturn

# Embedded Python builds with a ._pth file do not add this script's directory to sys.path. Resolve sibling
# modules explicitly so `python <path>/search.py` works in those environments.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core import (
    AVAILABLE_STACKS,
    CSV_CONFIG,
    MAX_RESULTS,
    RTL_LEVEL_CHOICES,
    UNTRUNCATED_COLS,
    SearchResult,
    search,
    search_stack,
)
from design_system import DataFileError, generate_design_system

# Force UTF-8 for stdout/stderr to handle emojis on Windows (cp1252 default)
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
if sys.stderr.encoding and sys.stderr.encoding.lower() != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

TRUNCATE_AT = 300


class _Options(argparse.Namespace):
    query: str = ""
    domain: str | None = None
    stack: str | None = None
    project_name: str | None = None
    format: str | None = None
    output_dir: str | None = None
    page: str | None = None
    lang: str | None = None
    direction: str | None = None
    ui_direction: str | None = None
    rtl: str | None = None
    tokens: str | None = None
    max_results: int | None = None
    variance: int | None = None
    motion: int | None = None
    density: int | None = None
    force: bool = False
    persist: bool = False
    preview: bool = False
    design_system: bool = False
    json: bool = False
    full: bool = False


def exit_with_error(error: str, json_payload: object = None) -> NoReturn:
    """Report a data error on stderr and exit non-zero.

    Missing or unreadable data files must not look like a successful (but
    degraded) recommendation, so both text and --json modes fail loudly.
    """
    if json_payload is not None:
        print(json_module.dumps(json_payload, indent=2, ensure_ascii=False))
    print(f"Error: {error}", file=sys.stderr)
    sys.exit(1)


def format_output(result: SearchResult, full: bool = False) -> str:
    """Format results for compact display"""
    if "error" in result:
        return f"Error: {result['error']}"

    assert "query" in result and "file" in result
    assert "count" in result and "results" in result
    output: list[str] = []
    if stack := result.get("stack"):
        output.append("## UI Pro Max Stack Guidelines")
        output.append(f"**Stack:** {stack} | **Query:** {result['query']}")
    else:
        output.append("## UI Pro Max Search Results")
        domain_note = result.get("domain") or ""
        if result.get("auto_detected"):
            domain_note += " (auto-detected"
            if runner := result.get("runner_up_domain"):
                domain_note += f", runner-up: {runner}"
            domain_note += ")"
        output.append(f"**Domain:** {domain_note} | **Query:** {result['query']}")
    output.append(
        f"**Source:** {result['file']} | **Found:** {result['count']} results\n"
    )

    if result["count"] == 0:
        redirect = result.get("redirect")
        if redirect:
            output.append(
                "This legacy style label is now modeled in the "
                + f"`{redirect['domain']}` domain as `{redirect['id']}`. "
                + "Search that domain instead of treating a page composition as a visual style."
            )
            return "\n".join(output)
        output.append(
            "No matches. This is not a match with an empty value -- the query "
            + "did not hit the database. Retry with broader/different keywords "
            + "before falling back to general defaults, and say explicitly that "
            + "no database match was found if you do fall back."
        )
        suggestions = result.get("suggestions") or []
        if suggestions:
            output.append(f"**Closest known terms:** {', '.join(suggestions)}")
        return "\n".join(output)

    for i, row in enumerate(result["results"], 1):
        output.append(f"### Result {i}")
        for key, value in row.items():
            value_str = str(value)
            if (
                not full
                and key not in UNTRUNCATED_COLS
                and len(value_str) > TRUNCATE_AT
            ):
                value_str = value_str[:TRUNCATE_AT] + "..."
            output.append(f"- **{key}:** {value_str}")
        output.append("")

    return "\n".join(output)


def _require_design_system(parser: argparse.ArgumentParser, args: _Options) -> None:
    """Reject flags that only apply to --design-system mode."""
    if args.preview:
        parser.error("--preview requires --design-system")
    if (
        args.lang is not None
        or args.direction is not None
        or args.ui_direction is not None
    ):
        parser.error("--lang, --direction, and --ui-direction require --design-system")
    if args.tokens:
        parser.error("--tokens requires --design-system")

    design_system_only = [
        flag
        for flag, present in (
            ("--variance", args.variance is not None),
            ("--motion", args.motion is not None),
            ("--density", args.density is not None),
            ("--project-name", args.project_name is not None),
            ("--format", args.format is not None),
            ("--persist", args.persist),
            ("--page", args.page is not None),
            ("--output-dir", args.output_dir is not None),
            ("--force", args.force),
        )
        if present
    ]
    if design_system_only:
        verb = "requires" if len(design_system_only) == 1 else "require"
        parser.error(f"{', '.join(design_system_only)} {verb} --design-system")


def validate_args(parser: argparse.ArgumentParser, args: _Options) -> None:
    """Reject incompatible option combinations instead of silently ignoring flags."""
    if args.domain and args.stack:
        parser.error(
            "--domain cannot be combined with --stack; run separate --domain and --stack queries"
        )
    if args.design_system and args.domain:
        parser.error(
            "--domain cannot be combined with --design-system; run a separate --domain query"
        )
    if not args.design_system:
        _require_design_system(parser, args)
        return
    if args.page is not None and not args.persist:
        parser.error("--page requires --persist")
    if not args.persist and not args.preview:
        file_write_only = [
            flag
            for flag, present in (
                ("--output-dir", args.output_dir is not None),
                ("--force", args.force),
            )
            if present
        ]
        if file_write_only:
            verb = "requires" if len(file_write_only) == 1 else "require"
            parser.error(f"{', '.join(file_write_only)} {verb} --persist or --preview")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="UI Pro Max Search")
    _ = parser.add_argument("query", help="Search query")
    _ = parser.add_argument(
        "--domain", "-d", choices=list(CSV_CONFIG.keys()), help="Search domain"
    )
    _ = parser.add_argument(
        "--rtl",
        nargs="?",
        const="all",
        choices=list(RTL_LEVEL_CHOICES),
        metavar="LEVEL",
        help="Filter style/product results by RTL compatibility: full (mirrors without work), "
        + "partial (mirrors with per-component work), caveats (layout depends on reading "
        + "direction); omit the value for all levels. Requires --domain style or product",
    )
    _ = parser.add_argument(
        "--stack",
        "-s",
        choices=AVAILABLE_STACKS,
        help=f"Stack-specific search. Available: {', '.join(AVAILABLE_STACKS)}",
    )
    _ = parser.add_argument(
        "--max-results",
        "-n",
        type=int,
        choices=range(1, 21),
        default=None,
        metavar="1-20",
        help="Max results (default: 3)",
    )
    _ = parser.add_argument("--json", action="store_true", help="Output as JSON")
    _ = parser.add_argument(
        "--full",
        action="store_true",
        help="Do not truncate long field values in text output",
    )
    # Design system generation
    _ = parser.add_argument(
        "--design-system",
        "-ds",
        action="store_true",
        help="Generate complete design system recommendation",
    )
    _ = parser.add_argument(
        "--project-name",
        "-p",
        type=str,
        default=None,
        help="Project name for design system output (only with --design-system)",
    )
    _ = parser.add_argument(
        "--format",
        "-f",
        choices=["ascii", "markdown"],
        default=None,
        help="Output format for design system (default: ascii, only with --design-system, ignored if --json)",
    )
    # Persistence (Master + Overrides pattern)
    _ = parser.add_argument(
        "--persist",
        action="store_true",
        help="Save design system to design-system/<project-slug>/MASTER.md (creates hierarchical structure)",
    )
    _ = parser.add_argument(
        "--page",
        type=str,
        default=None,
        help="Create page-specific override file in design-system/<project-slug>/pages/",
    )
    _ = parser.add_argument(
        "--output-dir",
        "-o",
        type=str,
        default=None,
        help="Output directory for persisted files (default: current directory -- pass this explicitly, pointed at the project root)",
    )
    _ = parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite requested output files (default: skip each existing file)",
    )
    _ = parser.add_argument(
        "--preview",
        action="store_true",
        help="Write a self-contained preview.html of the generated design system (requires --design-system)",
    )
    _ = parser.add_argument(
        "--lang",
        help="Set the preview language tag, e.g. ar, he, zh-Hant or zh-Hans; a Chinese script tag also selects the matching CJK font pairing (requires --design-system)",
    )
    _ = parser.add_argument(
        "--direction",
        choices=["ltr", "rtl"],
        help="Set the preview text direction (requires --design-system)",
    )
    _ = parser.add_argument(
        "--ui-direction",
        choices=["ltr", "rtl"],
        help="Set the preview UI chrome direction independently from mixed-script titles (requires --design-system)",
    )
    _ = parser.add_argument(
        "--tokens",
        choices=["dtcg", "css"],
        default=None,
        help="Export design tokens as DTCG-style JSON or CSS variables (requires --design-system)",
    )
    # Design dials (1-10), only applied with --design-system
    _ = parser.add_argument(
        "--variance",
        type=int,
        choices=range(1, 11),
        metavar="1-10",
        help="DESIGN_VARIANCE dial: 1=centered/minimal, 10=bold/asymmetric (only with --design-system)",
    )
    _ = parser.add_argument(
        "--motion",
        type=int,
        choices=range(1, 11),
        metavar="1-10",
        help="MOTION_INTENSITY dial: 1=subtle, 10=complex; pulls a matching GSAP snippet from motion.csv (only with --design-system)",
    )
    _ = parser.add_argument(
        "--density",
        type=int,
        choices=range(1, 11),
        metavar="1-10",
        help="VISUAL_DENSITY dial: 1=spacious, 10=dense/dashboard; overrides the spacing scale (only with --design-system)",
    )

    args = parser.parse_args(namespace=_Options())
    validate_args(parser, args)
    # Only an explicit --max-results counts as "given"; the default applies to --domain/--stack searches.
    max_results = MAX_RESULTS if args.max_results is None else args.max_results

    # Design system takes priority
    if args.design_system:
        if args.rtl is not None:
            parser.error(
                "--rtl is not supported with --design-system; "
                + "run a separate --domain style or --domain product query"
            )
        if args.stack:
            print(
                f"note: --stack {args.stack} is ignored in --design-system mode; "
                + "run a separate --stack query for stack-specific guidelines",
                file=sys.stderr,
            )
        # Search-only flags have no effect here; say so instead of dropping them silently.
        for flag, present in (
            ("--max-results", args.max_results is not None),
            ("--full", args.full),
        ):
            if present:
                print(
                    f"note: {flag} is ignored in --design-system mode; "
                    + "it only applies to --domain and --stack searches",
                    file=sys.stderr,
                )
        try:
            result = generate_design_system(
                args.query,
                args.project_name,
                args.format or "ascii",
                persist=args.persist,
                page=args.page,
                output_dir=args.output_dir,
                variance=args.variance,
                motion=args.motion,
                density=args.density,
                force=args.force,
                preview=args.preview,
                token_format=args.tokens,
                lang=args.lang,
                direction=args.direction,
                ui_direction=args.ui_direction,
            )
        except DataFileError as exc:
            exit_with_error(
                str(exc),
                {"error": str(exc)} if args.json else None,
            )

        if args.json:
            payload: dict[str, object] = {
                "design_system": result["design_system"],
                "persistence": result["persistence"],
            }
            if args.preview:
                payload["preview"] = result["preview"]
            if result.get("tokens") is not None:
                payload["tokens"] = result["tokens"]
            print(json_module.dumps(payload, indent=2, ensure_ascii=False))
        else:
            # Token export is meant to be redirected; keep a trailing newline
            # without adding a second one.
            text = result["text"]
            if args.tokens:
                _ = sys.stdout.write(text if text.endswith("\n") else text + "\n")
            else:
                print(text)

            if args.persist:
                persistence = result["persistence"]
                assert persistence is not None
                persist_stream = sys.stderr if args.tokens else sys.stdout
                print("\n" + "=" * 60, file=persist_stream)
                if persistence.get("status") == "skipped_exists":
                    print(
                        f"⚠️  {persistence.get('message', 'MASTER.md already exists; not overwritten.')}",
                        file=persist_stream,
                    )
                else:
                    ds_dir = persistence.get(
                        "design_system_dir", "design-system/<project>"
                    )
                    print(
                        f"✅ Design system persisted to {ds_dir}/", file=persist_stream
                    )
                    for f in persistence.get("created_files", []):
                        print(f"   📄 {f}", file=persist_stream)
                    print(file=persist_stream)
                    print(
                        f"📖 Usage: When building a page, check {ds_dir}/pages/[page].md first.",
                        file=persist_stream,
                    )
                    print(
                        "   If it exists, its rules override MASTER.md. Otherwise, use MASTER.md.",
                        file=persist_stream,
                    )
                print("=" * 60, file=persist_stream)

            if args.preview:
                preview = result["preview"]
                assert preview is not None
                preview_stream = sys.stderr if args.tokens else sys.stdout
                print("\n" + "=" * 60, file=preview_stream)
                if preview.get("status") == "skipped_exists":
                    print(
                        f"⚠️  {preview.get('message', 'preview.html already exists; not overwritten.')}",
                        file=preview_stream,
                    )
                else:
                    print(
                        f"✅ Design system preview: {preview.get('preview_file')}",
                        file=preview_stream,
                    )
                print("=" * 60, file=preview_stream)
    # Stack search
    elif args.stack:
        if args.rtl is not None:
            parser.error(
                "--rtl cannot be combined with --stack; "
                + "use --domain style or --domain product"
            )
        result = search_stack(args.query, args.stack, max_results)
        if error := result.get("error"):
            exit_with_error(error, result if args.json else None)
        if args.json:
            print(json_module.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(format_output(result, full=args.full))
    # Domain search
    else:
        try:
            result = search(args.query, args.domain, max_results, rtl=args.rtl)
        except ValueError as exc:
            parser.error(str(exc))
        if error := result.get("error"):
            exit_with_error(error, result if args.json else None)
        if args.json:
            print(json_module.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(format_output(result, full=args.full))
