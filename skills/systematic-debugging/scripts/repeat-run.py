#!/usr/bin/env python3
"""Measure command outcomes under repeated execution.

Supply a trusted command after --. Each invocation gets REPEAT_RUN_INDEX
(zero-based). Exit 0 means all passed, 1 means a nonzero exit or timeout,
and 2 means an invalid or incomplete experiment. An interrupt exits 130.

Failure rate counts nonzero exits and timeouts. Use a probe that distinguishes
the target symptom from unrelated failures before inferring a reproduction rate.
Arguments and output excerpts are not redacted. Captured output uses temporary
disk space. Use --show-failures 0 to discard it.
"""

import argparse
import io
import json
import locale
import math
import os
import statistics
import subprocess
import sys
import time
from bisect import insort
from collections import Counter
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from dataclasses import dataclass, field
from tempfile import TemporaryFile
from threading import Event

from _process import run_probe


@dataclass
class Options:
    runs: int = 0
    parallel: int = 1
    timeout: float | None = None
    cwd: str | None = None
    stop_on_fail: bool = False
    show_failures: int = 3
    tail_lines: int = 15
    json: bool = False
    command: list[str] = field(default_factory=list)


def parse_args() -> Options:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    _ = parser.add_argument("--runs", type=int, required=True)
    _ = parser.add_argument("--parallel", type=int, help="concurrent runs (default 1)")
    _ = parser.add_argument("--timeout", type=float, help="positive seconds per run")
    _ = parser.add_argument("--cwd", help="working directory for each run")
    _ = parser.add_argument(
        "--stop-on-fail", action="store_true", help="finish in-flight runs, then stop"
    )
    _ = parser.add_argument(
        "--show-failures", type=int, help="maximum failure samples (default 3)"
    )
    _ = parser.add_argument(
        "--tail-lines",
        type=int,
        help="last lines from the final 64 KiB per sample (default 15)",
    )
    _ = parser.add_argument("--json", action="store_true")
    _ = parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(namespace=Options())
    if args.command[:1] == ["--"]:
        args.command = args.command[1:]
    if not args.command or not args.command[0]:
        parser.error("supply a command after --")
    if args.runs < 1 or args.parallel < 1:
        parser.error("--runs and --parallel must be positive")
    if args.show_failures < 0 or args.tail_lines < 0:
        parser.error("--show-failures and --tail-lines cannot be negative")
    if args.timeout is not None and (
        not math.isfinite(args.timeout) or args.timeout <= 0
    ):
        parser.error("--timeout must be finite and positive")
    return args


@dataclass
class Result:
    index: int
    code: int | None
    seconds: float
    output: str


def tail(fd: int, lines: int) -> str:
    window = 64 * 1024
    offset = max(0, os.lseek(fd, 0, os.SEEK_END) - window)
    _ = os.lseek(fd, offset, os.SEEK_SET)
    raw = os.read(fd, window)
    # A partial UTF-8 character at the cut must not force a locale fallback.
    if offset:
        for _ in range(3):
            if not raw or not 0x80 <= raw[0] <= 0xBF:
                break
            raw = raw[1:]
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        text = raw.decode(locale.getpreferredencoding(False), errors="replace")
    last = text.splitlines()[-lines:]
    return "\n".join(
        line if len(line) <= 300 else line[:147] + " ... " + line[-148:]
        for line in last
    )


def execute(index: int, args: Options, cancel: Event, sample: bool) -> Result:
    start = time.monotonic()
    # Keep the same output device across trials even after filling the sample.
    capture = args.show_failures > 0 and args.tail_lines > 0
    with TemporaryFile() if capture else open(os.devnull, "wb") as output:
        code = run_probe(
            args.command,
            args.cwd,
            args.timeout,
            env=dict(os.environ, REPEAT_RUN_INDEX=str(index)),
            stdout=output.fileno(),
            cancel=cancel,
        )
        excerpt = (
            tail(output.fileno(), args.tail_lines)
            if capture and sample and code != 0
            else ""
        )
        return Result(index, code, time.monotonic() - start, excerpt)


def run(args: Options) -> list[Result]:
    """Bound queued work and retain only the earliest requested failure samples."""
    cancel = Event()
    results: list[Result] = []
    samples: list[Result] = []
    limit = min(args.parallel, args.runs)
    with ThreadPoolExecutor(max_workers=limit) as pool:
        try:
            pending: set[Future[Result]] = set()
            index = 0
            stopped = False
            while pending or (index < args.runs and not stopped):
                while not stopped and index < args.runs and len(pending) < limit:
                    sample = len(samples) < args.show_failures
                    pending.add(pool.submit(execute, index, args, cancel, sample))
                    index += 1
                done, pending = wait(pending, timeout=0.25, return_when=FIRST_COMPLETED)
                for future in done:
                    result = future.result()
                    results.append(result)
                    if result.code != 0:
                        stopped = args.stop_on_fail
                        # Completion order can differ from run order.
                        insort(samples, result, key=lambda r: r.index)
                        if len(samples) > args.show_failures:
                            samples.pop().output = ""
        finally:
            cancel.set()
    return sorted(results, key=lambda r: r.index)


def report(args: Options, results: list[Result]) -> int:
    total = len(results)
    codes = Counter("timeout" if r.code is None else str(r.code) for r in results)
    passed, timed_out = codes["0"], codes["timeout"]
    failed = total - passed - timed_out
    durations = [r.seconds for r in results]
    seconds = {
        "min": round(min(durations), 3),
        "median": round(statistics.median(durations), 3),
        "max": round(max(durations), 3),
    }
    failures = [r for r in results if r.code != 0][: args.show_failures]
    if args.json:
        print(
            json.dumps(
                {
                    "command": args.command,
                    "runs_requested": args.runs,
                    "runs_executed": total,
                    "parallel": args.parallel,
                    "passed": passed,
                    "failed": failed,
                    "timed_out": timed_out,
                    "failure_rate": (total - passed) / total,
                    "exit_codes": codes,
                    "seconds": seconds,
                    "failures": [
                        {
                            "run": r.index,
                            "status": "timeout" if r.code is None else "failed",
                            "exit_code": r.code,
                            "output_tail": r.output,
                        }
                        for r in failures
                    ],
                },
                indent=2,
            )
        )
    else:
        print(
            f"runs requested: {args.runs}, executed: {total}, parallel: {args.parallel}"
        )
        print(f"passed: {passed}, failed: {failed}, timed out: {timed_out}")
        print(f"failure rate (including timeouts): {(total - passed) / total:.2%}")
        print("exit codes: " + ", ".join(f"{k} x{v}" for k, v in sorted(codes.items())))
        print("seconds per run: " + ", ".join(f"{k} {v}" for k, v in seconds.items()))
        for r in failures:
            print(
                f"--- run {r.index} (exit: {r.code if r.code is not None else 'timeout'}) ---"
            )
            if r.output:
                print(r.output)
    return int(passed != total)


def main() -> int:
    args = parse_args()
    try:
        results = run(args)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"error: could not start or complete experiment: {exc}", file=sys.stderr)
        return 2
    return report(args, results)


if __name__ == "__main__":
    try:
        if isinstance(sys.stdout, io.TextIOWrapper):
            sys.stdout.reconfigure(errors="backslashreplace")
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
    except BrokenPipeError:
        sys.exit(2)
