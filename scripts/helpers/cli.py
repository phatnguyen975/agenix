"""Machine-readable results. Never print raw provider errors or input payloads."""

import argparse
import json
import sys
from collections.abc import Callable
from pathlib import Path

from .core import MAX_BYTES, Invalid, Record, Unavailable, decode, mapping, require


def parser(description: str) -> argparse.ArgumentParser:
    arg = argparse.ArgumentParser(description=description, allow_abbrev=False)
    arg.add_argument("--project", type=Path, required=True, help="Consuming Git worktree root")
    return arg


def payload(path: Path | None = None) -> Record:
    if path is not None:
        try:
            require(path.exists() and not path.is_symlink(), "Missing or unsafe input file")
            info = path.lstat()
            require(
                path.is_file() and not getattr(info, "st_file_attributes", 0) & 0x400,
                "Missing or unsafe input file",
            )
            with path.open("rb") as handle:
                data = handle.read(MAX_BYTES + 1)
        except OSError as exc:
            raise Invalid("Cannot read input file") from exc
    else:
        data = sys.stdin.buffer.read(MAX_BYTES + 1)
    require(len(data) <= MAX_BYTES, "Input too large")
    return mapping(decode(data)) if data.strip() else {}


def main(action: Callable[[], Record]) -> None:
    try:
        result = action()
        code = 0 if result.get("ok", True) else 1
    except Invalid as exc:
        result = {"error": str(exc)}
        code = 1
    except Unavailable as exc:
        result = {"unavailable": str(exc)}
        code = 2
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        IndexError,
        RuntimeError,
        OverflowError,
    ):
        result = {"unavailable": "Unexpected input, permissions or provider response"}
        code = 2
    print(json.dumps(result, allow_nan=False))
    raise SystemExit(code)
