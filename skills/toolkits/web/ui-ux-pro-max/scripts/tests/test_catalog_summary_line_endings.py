#!/usr/bin/env python3
"""The catalog snapshot must not depend on the checkout's line endings.

Regression test for bd19ab9 (#462), where catalog-summary.json was regenerated
on a CRLF checkout. Every recorded sha256 was the CRLF hash of the source file,
so `verify:data` failed on every LF platform, including CI.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from typing import cast
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import validate_data

DATA = SCRIPTS.parent / "data"
SNAPSHOT_FILES = (
    "google-fonts.csv",
    "google-font-licenses.json",
    "icons.csv",
    "phosphor-icons-upstream.json",
)


class CatalogSummaryLineEndingsTest(unittest.TestCase):
    def test_crlf_checkout_and_changed_snapshot(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data"
            _ = shutil.copytree(DATA, data)
            for name in SNAPSHOT_FILES:
                path = data / name
                raw = path.read_bytes().replace(b"\r\n", b"\n")
                _ = path.write_bytes(raw.replace(b"\n", b"\r\n"))
            with patch.object(validate_data, "DATA_DIR", data):
                self.assertEqual(validate_data.validate(), [])
                path = data / "google-font-licenses.json"
                _ = path.write_bytes(path.read_bytes() + b"\n")
                self.assertIn(
                    "[catalog:summary] stale snapshot for google-font-licenses.json",
                    validate_data.validate(),
                )

    def test_committed_snapshot_matches_normalized_sources(self) -> None:
        summary = cast(
            dict[str, dict[str, dict[str, str]]],
            json.loads((DATA / "catalog-summary.json").read_text(encoding="utf-8")),
        )
        for name in SNAPSHOT_FILES:
            expected = hashlib.sha256(
                (DATA / name).read_bytes().replace(b"\r\n", b"\n")
            ).hexdigest()
            self.assertEqual(
                summary["snapshots"][name]["sha256"],
                expected,
                f"{name}: committed snapshot hash does not match the LF-normalized source",
            )
