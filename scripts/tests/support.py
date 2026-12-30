"""Independent repositories for offline checks. Never use the system temp directory."""

import json
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
FIXTURES = SCRIPTS.parent / ".agenix/testing/fixtures/s02"
sys.path.insert(0, str(SCRIPTS))


class Case(unittest.TestCase):
    root: Path

    def setUp(self) -> None:
        FIXTURES.mkdir(parents=True, exist_ok=True)
        temp = tempfile.TemporaryDirectory(prefix="Việt worktree ", dir=FIXTURES)
        self.addCleanup(self.cleanup_fixture, temp)
        self.root = Path(temp.name)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.git("remote", "add", "origin", "https://github.com/example/demo.git")
        self.write(".gitignore", "/.agenix/\n")
        self.commit()

    def git(self, *args: str) -> str:
        return (
            subprocess.check_output(
                ["git", "-C", str(self.root), "-c", "maintenance.auto=false", *args]
            )
            .decode()
            .strip()
        )

    @staticmethod
    def cleanup_fixture(temp: tempfile.TemporaryDirectory[str]) -> None:
        # Windows can retain a child process's directory handle briefly after exit.
        for delay in (0.1, 0.25, 0.5, 1.0):
            try:
                temp.cleanup()
                return
            except PermissionError as error:
                if getattr(error, "winerror", None) != 32:
                    raise
                time.sleep(delay)
        temp.cleanup()

    def commit(self) -> str:
        self.git("add", "--all")
        self.git("commit", "-qm", "Fixture")
        return self.git("rev-parse", "HEAD")

    def write(self, path: str, body: object) -> Path:
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(
            body if isinstance(body, str) else json.dumps(body, ensure_ascii=False),
            encoding="utf8",
        )
        return file

    def cli(self, script: str, *args: str, stdin: str = "", expect: int = 0) -> str:
        result = subprocess.run(
            [
                sys.executable,
                "-B",
                str(SCRIPTS / script),
                "--project",
                str(self.root),
                *args,
            ],
            input=stdin,
            cwd=self.root,
            text=True,
            capture_output=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(result.returncode, expect, result.stdout + result.stderr)
        self.assertFalse(result.stderr, result.stderr)
        return result.stdout
