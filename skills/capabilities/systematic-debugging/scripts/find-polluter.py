#!/usr/bin/env python3
"""Locate the first observed state change in an ordered test sequence.

Use a clean, isolated working directory. Supply a trusted runner after --
with {test} in one of its arguments. Each candidate runs in a new process.
A runner exit code alone says nothing about the observed state.

Exit 0 means no change was observed, 1 identifies a candidate, 2 means the
experiment is inconclusive or invalid, and 130 means interrupted. Inspect
any state left behind. This helper never removes it.
"""

import argparse
import glob
import io
import math
import os
import shlex
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

from _process import run_probe


@dataclass
class Options:
    pollution_path: str | None = None
    check_command: str | None = None
    polluted_exit_code: int | None = None
    glob: list[str] = field(default_factory=list)
    tests_file: str | None = None
    test: list[str] = field(default_factory=list)
    cwd: str = "."
    timeout: float | None = None
    runner: list[str] = field(default_factory=list)


def parse_args() -> Options:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    group = parser.add_mutually_exclusive_group(required=True)
    _ = group.add_argument(
        "--pollution-path",
        help="path that must be absent, relative to --cwd or absolute",
    )
    _ = group.add_argument(
        "--check-command",
        help="checker command line, zero for clean, nonzero for changed",
    )
    _ = parser.add_argument(
        "--polluted-exit-code",
        type=int,
        help="accept only this nonzero checker code for changed state",
    )
    _ = parser.add_argument(
        "--glob", action="append", help="pattern relative to --cwd, sorted per pattern"
    )
    _ = parser.add_argument(
        "--tests-file",
        help="UTF-8 list relative to invocation directory, one test per line",
    )
    _ = parser.add_argument(
        "--test", action="append", help="one candidate (repeatable)"
    )
    _ = parser.add_argument("--cwd", help="working directory for runner and checker")
    _ = parser.add_argument(
        "--timeout",
        type=float,
        help="positive seconds per runner or checker invocation",
    )
    _ = parser.add_argument("runner", nargs=argparse.REMAINDER)
    args = parser.parse_args(namespace=Options())
    if args.runner[:1] == ["--"]:
        args.runner = args.runner[1:]
    if (
        not args.runner
        or not args.runner[0]
        or not any("{test}" in part for part in args.runner)
    ):
        parser.error("supply a runner containing {test} after --")
    if args.timeout is not None and (
        not math.isfinite(args.timeout) or args.timeout <= 0
    ):
        parser.error("--timeout must be finite and positive")
    if args.polluted_exit_code is not None and (
        not args.check_command or args.polluted_exit_code <= 0
    ):
        parser.error(
            "--polluted-exit-code requires --check-command and a positive exit code"
        )
    if not args.pollution_path and not (args.check_command or "").strip():
        parser.error("supply a nonempty state check")
    if not Path(args.cwd).is_dir():
        parser.error("--cwd must be a directory")
    return args


def candidates(args: Options) -> list[str]:
    tests: list[str] = []
    for pattern in args.glob:
        matches = sorted(glob.glob(pattern, root_dir=args.cwd, recursive=True))
        if not matches:
            raise ValueError(f"no candidates for {pattern!r}")
        tests.extend(
            os.path.relpath(os.path.join(args.cwd, item), args.cwd) for item in matches
        )
    if args.tests_file:
        lines = Path(args.tests_file).read_text(encoding="utf-8-sig").splitlines()
        tests.extend(
            line.strip()
            for line in lines
            if line.strip() and not line.lstrip().startswith("#")
        )
    tests.extend(args.test)
    if not tests or any(not test.strip() for test in tests):
        raise ValueError("supply nonempty test candidates")
    return tests


def run(command: str | list[str], args: Options, role: str) -> int:
    try:
        code = run_probe(command, args.cwd, args.timeout)
    except OSError as exc:
        raise ValueError(f"cannot start or complete {role}: {exc}") from exc
    if code is None:
        raise ValueError(f"{role} timeout, inspect remaining state")
    if code < 0:
        raise ValueError(f"{role} terminated by signal {-code}")
    return code


def changed(args: Options) -> bool:
    if args.pollution_path:
        try:
            _ = (Path(args.cwd) / args.pollution_path).lstat()
        except FileNotFoundError:
            return False
        return True
    raw = (args.check_command or "").strip()
    command = raw if sys.platform == "win32" else shlex.split(raw)
    code = run(command, args, "checker")
    if code == 0:
        return False
    if args.polluted_exit_code is not None and code != args.polluted_exit_code:
        raise ValueError(f"unexpected checker exit {code}")
    return True


def investigate(args: Options) -> int:
    tests = candidates(args)
    if changed(args):
        raise ValueError("initial state is not clean, inspect it before retrying")
    for position, test in enumerate(tests, 1):
        argv = [part.replace("{test}", test) for part in args.runner]
        code = run(argv, args, f"runner for {test!r}")
        print(
            f"[{position}/{len(tests)}] {test!r} (runner exit code: {code})", flush=True
        )
        if changed(args):
            print(f"state change after candidate {test!r}, confirm in a clean replay")
            return 1
    print(f"no state change observed after {len(tests)} candidates")
    return 0


def main() -> int:
    args = parse_args()
    try:
        return investigate(args)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    try:
        if isinstance(sys.stdout, io.TextIOWrapper):
            sys.stdout.reconfigure(errors="backslashreplace")
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
