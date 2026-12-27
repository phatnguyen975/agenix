"""Check UTF-8 input even under a non-UTF-8 locale."""

import os
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent

CRASH_TEXT = "ā 你好"


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ)
    _ = env.pop("PYTHONIOENCODING", None)
    env.update({"PYTHONUTF8": "0", "LC_ALL": "C", "PYTHONCOERCECLOCALE": "0"})
    return subprocess.run(
        [sys.executable, *args],
        capture_output=True,
        env=env,
        check=False,
        encoding="utf-8",
        errors="replace",
    )


def test_html_token_validator_reads_utf8_html(tmp_path: Path) -> None:
    page = tmp_path / "page.html"
    _ = page.write_text(
        f"<html><body><h1 style='color:#abc'>{CRASH_TEXT}</h1></body></html>",
        encoding="utf-8",
    )

    result = _run(str(SCRIPTS / "html-token-validator.py"), str(page))

    assert "Traceback" not in result.stderr, result.stderr
    # The page is validated and reported (it contains a literal), not skipped.
    assert result.returncode == 1, result.stderr
    assert "HTML design token scan" in result.stdout, result.stdout
    assert "#abc" in result.stdout
    assert "page.html" in result.stdout, result.stdout
