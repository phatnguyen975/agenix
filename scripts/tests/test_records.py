import os
import unittest
from pathlib import Path
from unittest.mock import patch

from helpers.core import Invalid, Record, Unavailable, inside, iso_date, project
from helpers.records import (
    CATALOG,
    ENVIRONMENT,
    SETTINGS,
    Records,
    catalog,
    document,
    environment,
    graph,
    references,
)
from helpers.workspace import credentials, draft, private_path
from helpers.yaml_io import load

from .support import Case


class YamlTests(unittest.TestCase):
    def test_types(self) -> None:
        data = load(
            'items: [true, false, null, -42, 2.5, 2e3, "01", "yes", "On", "2026-01-01", Việt]'.encode()
        )
        self.assertEqual(
            data["items"],
            [
                True,
                False,
                None,
                -42,
                2.5,
                2000.0,
                "01",
                "yes",
                "On",
                "2026-01-01",
                "Việt",
            ],
        )
        self.assertIs(type(data["items"][0]), bool)

    def test_multiline_folded_scalar(self) -> None:
        data = load(b"outcome: >-\n  First sentence.\n  Second sentence.\n\n  Second paragraph.\n")
        self.assertEqual(data["outcome"], "First sentence. Second sentence.\nSecond paragraph.")

    def test_invalid(self) -> None:
        for raw in [
            b"",
            b"[]",
            b"2: true",
            b"key:",
            b"k: 1\nk: 2",
            b"a: {a: 1, a: 1}",
            b"x: [",
            b"---\nx: 2\n---\nx: 3",
            b"x: \xff",
            b"v: !!str 3",
            b"v: &v [*v]",
            b"x: {<<: 1}",
            b"a: *missing",
            b"x: !tag hi",
        ]:
            with self.subTest(raw=raw), self.assertRaises(Invalid):
                load(raw)

    def test_ambiguous(self) -> None:
        for token in [
            "01",
            "0xFF",
            "on",
            "False",
            "YES",
            "2025-01-01",
            "1:30",
            "1_000",
            ".inf",
            "~",
            "+2",
            "1e99999",
            ".Nan",
            "12.",
        ]:
            with self.subTest(token=token), self.assertRaises(Invalid):
                load(f"value: {token}".encode())

    def test_iso_dates(self) -> None:
        for good in ("2026-12-30", "2026-12-30T07:30:00Z", "2026-12-30T07:30:00+07:00"):
            self.assertEqual(iso_date(good, "date"), good)
        for bad in (
            "",
            " 2026-12-30",
            "2026-13-01",
            "30-12-2026",
            "20261230",
            20261230,
        ):
            with self.subTest(bad=bad), self.assertRaises(Invalid):
                iso_date(bad, "date")


class WorkspaceTests(Case):
    def test_escapes(self) -> None:
        for ref in (
            "../out",
            "a/../b",
            "a//b",
            "C:/data",
            r"a\b",
            "/absolute",
            ".git/config",
            ".AGENIX/private",
            "name:stream",
            "con.txt",
            "folder./a",
        ):
            with self.subTest(ref=ref), self.assertRaises(Invalid):
                inside(self.root, ref)
        with self.assertRaises(Invalid):
            project(self.write("sub/file", "").parent)

    def test_private(self) -> None:
        for kind in ("issues", "pull-requests", "reviews"):
            self.assertEqual(draft(self.root, kind, "F003-T02", kind), kind)
        draft(self.root, "issues", "F003-T02-01", "Một")
        self.assertEqual(draft(self.root, "pull-requests", "F003-spec", "Spec"), "Spec")
        with self.assertRaises(Invalid):
            draft(self.root, "pull-requests", "F01-spec", "Bad ID")
        self.git("switch", "-qc", "other")
        with self.assertRaises(FileExistsError):
            draft(self.root, "issues", "F003-T02", "overwritten")
        self.assertEqual(draft(self.root, "issues", "F003-T02-01"), "Một")
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.git("add", "-f", ".agenix/drafts/issues/F003-T02.md")
        with self.assertRaises(Invalid):
            draft(self.root, "issues", "F003-T02")
        self.write(".gitignore", "")
        with self.assertRaises((Invalid, Unavailable)):
            private_path(self.root, "scratch/results")

    def test_link(self) -> None:
        original = self.write(".agenix/scratch/one", "content")
        os.link(original, original.parent / "two")
        with self.assertRaises(Invalid):
            private_path(self.root, "scratch/one")
        with (
            patch.object(Path, "is_symlink", return_value=True),
            self.assertRaises(Invalid),
        ):
            inside(self.root, ".gitignore")

    def test_storage(self) -> None:
        with patch.dict(os.environ, {"CI": ""}):
            path = credentials(self.root, initialize=True)
            self.assertEqual(load(path.read_bytes()), {"email": "", "api-token": ""})
            before = path.stat().st_mtime_ns
            credentials(self.root, initialize=True)
            self.assertEqual(path.stat().st_mtime_ns, before)
        with patch.dict(os.environ, {"CI": "true"}), self.assertRaises(Invalid):
            credentials(self.root)

    def test_private_file_is_preserved(self) -> None:
        with patch.dict(os.environ, {"CI": ""}):
            path = self.write(".agenix/credentials/jira.yaml", "fixture content")
            before = path.stat()
            self.assertEqual(credentials(self.root, initialize=True), path)
            self.assertEqual(path.stat().st_mode, before.st_mode)
            self.assertEqual(path.stat().st_mtime_ns, before.st_mtime_ns)
            self.assertEqual(path.read_text(encoding="utf8"), "fixture content")
            self.git("add", "-f", ".agenix/credentials/jira.yaml")
            with self.assertRaises(Invalid):
                credentials(self.root)

    def test_generic_cli(self) -> None:
        self.write("custom.yaml", {"operations": [{"id": "run", "path": ".gitignore"}]})
        self.cli("validate-artifacts.py", "--record", "custom.yaml")
        self.write("custom.yaml", "id: 1\nid: 1")
        self.cli("validate-artifacts.py", "--record", "custom.yaml", expect=1)
        self.cli("jira.py", "initialize", expect=1)
        self.cli("jira.py", "create", stdin="{}", expect=1)
        self.cli(
            "validate-artifacts.py",
            "--record",
            "custom.yaml",
            "--phase",
            "setup",
            expect=1,
        )
        self.cli("jira.py", "identity", stdin="not-json", expect=2)
        self.cli("jira.py", "create", "--input", str(self.root / "missing.json"), expect=1)
        payload_file = self.write(
            ".agenix/scratch/jira-input.json",
            '{"description": "Use `code` and tiếng Việt"}',
        )
        self.cli("jira.py", "initialize", "--write", "--input", str(payload_file), expect=1)
        self.cli("jira.py", "create", "--input", str(payload_file), expect=1)
        bad_json = self.write(".agenix/scratch/bad.json", "not-json")
        self.cli("jira.py", "identity", "--input", str(bad_json), expect=2)
        payload_file.unlink()
        bad_json.unlink()
        payload_file.parent.rmdir()
        payload_file.parent.parent.rmdir()
        self.assertFalse((self.root / ".agenix").exists())


FEATURE_FILE = "docs/features/F001/feature.yaml"
TICKET_FILE = "docs/features/F001/tickets/F001-T01.yaml"


def make_settings(
    tracking: str = "local",
    *,
    repository: str = "example/demo",
    native_links: bool = True,
    release_operations: list[Record] | None = None,
    jira_overrides: Record | None = None,
) -> Record:
    doc: Record = {
        "repository": repository,
        "default-branch": "main",
        "merge": {"method": "squash", "queue": False},
        "project": {
            "scope": "Demo API service for search indexing; UI stays out of scope.",
            "types": ["backend"],
            "targets": ["Linux x64", "Python 3.11+"],
        },
        "helper": {
            "repository": "phatnguyen975/agenix",
            "revision": "a" * 40,
        },
        "tracking": tracking,
    }
    if tracking != "local":
        doc["native-links"] = native_links
    if tracking == "jira":
        jira: Record = {
            "site-url": "https://example.atlassian.net",
            "cloud-id": "01234567-0123-0123-0123-0123456789ab",
            "project-key": "EX",
            "project-id": "10001",
            "mapping": {
                "ticket": {
                    "id": "10001",
                    "statuses": {
                        "blocked": "10",
                        "ready": "11",
                        "in-progress": "12",
                        "in-review": "13",
                        "done": "14",
                        "canceled": "15",
                    },
                },
                "task": {
                    "id": "10002",
                    "statuses": {
                        "blocked": "20",
                        "ready": "21",
                        "in-progress": "22",
                        "in-review": "23",
                        "done": "24",
                        "canceled": "25",
                    },
                },
            },
        }
        if jira_overrides:
            jira.update(jira_overrides)
        doc["jira"] = jira
    if release_operations is not None:
        doc["release-operations"] = release_operations
    return doc


def make_environment(*, with_services: bool = False) -> Record:
    doc: Record = {
        "permissions": [
            {
                "id": "local-workspace",
                "scope": "Current worktree files and local virtualenv with no outbound network",
                "policy": "allowed",
                "enforcement": "documented",
                "notes": "Stay within the active worktree and use disposable temp directories.",
            },
            {
                "id": "production-resources",
                "scope": "Production databases, cloud accounts and live user data",
                "policy": "prohibited",
                "enforcement": "enforced",
                "notes": "No production credentials exist in the local or CI environment.",
            },
        ],
        "operations": [
            {
                "id": "unit",
                "kind": "test",
                "purpose": "Run isolated unit tests",
                "argv": ["python", "-B", "-m", "unittest"],
                "cwd": ".",
                "runtime": "Python 3.12 (.venv)",
                "targets": ["Linux", "Windows", "macOS"],
                "mode": "offline",
                "level": "unit",
                "permissions": ["local-workspace"],
                "isolation": "No network access; temporary directories cleaned on exit.",
                "expected": "Exit code 0 with all unit tests passing.",
                "ci-jobs": ["Application Gate"],
            }
        ],
    }
    if with_services:
        doc["services"] = [
            {
                "id": "postgres",
                "description": "PostgreSQL 18 ephemeral container",
                "isolation": "Isolated Docker Compose project with ephemeral tmpfs storage",
                "lifecycle": {
                    "start": "db-start",
                    "ready": "db-ready",
                    "init": "db-init",
                    "migrate": "db-migrate",
                    "reset": "db-reset",
                    "cleanup": "db-cleanup",
                },
            }
        ]
        doc["operations"].extend(
            [
                {
                    "id": "db-start",
                    "kind": "service",
                    "purpose": "Start disposable PostgreSQL container",
                    "argv": ["docker", "compose", "up", "-d", "--wait"],
                    "cwd": ".",
                    "runtime": "Docker Engine 27",
                    "targets": ["Linux", "Windows", "macOS"],
                    "mode": "isolated",
                    "permissions": ["local-workspace"],
                    "isolation": "Uses ephemeral compose project and tmpfs volume.",
                    "expected": "Exit code 0 and container reports healthy.",
                },
                {
                    "id": "db-ready",
                    "kind": "service",
                    "purpose": "Verify PostgreSQL accepts connections",
                    "argv": ["docker", "compose", "exec", "-T", "postgres", "pg_isready"],
                    "cwd": ".",
                    "runtime": "Docker Engine 27",
                    "targets": ["Linux", "Windows", "macOS"],
                    "mode": "isolated",
                    "services": ["postgres"],
                    "permissions": ["local-workspace"],
                    "isolation": "Read-only readiness check against disposable container.",
                    "expected": "Exit code 0 with accepting connections output.",
                },
                {
                    "id": "db-init",
                    "kind": "service",
                    "purpose": "Load baseline reference data",
                    "argv": ["python", "-m", "app.init_ref"],
                    "cwd": ".",
                    "runtime": "Python 3.12 (.venv)",
                    "targets": ["Linux", "Windows", "macOS"],
                    "mode": "isolated",
                    "services": ["postgres"],
                    "permissions": ["local-workspace"],
                    "isolation": "Targets only the disposable local database.",
                    "expected": "Exit code 0 with reference rows present.",
                },
                {
                    "id": "db-migrate",
                    "kind": "migration",
                    "purpose": "Apply forward schema migrations",
                    "argv": ["alembic", "upgrade", "head"],
                    "cwd": ".",
                    "runtime": "Python 3.12 (.venv)",
                    "targets": ["Linux", "Windows", "macOS"],
                    "mode": "isolated",
                    "services": ["postgres"],
                    "permissions": ["local-workspace"],
                    "isolation": "Applies migrations only to the disposable local database.",
                    "expected": "Exit code 0 at head revision.",
                },
                {
                    "id": "db-reset",
                    "kind": "service",
                    "purpose": "Truncate disposable test tables between runs",
                    "argv": ["python", "-m", "app.reset_db"],
                    "cwd": ".",
                    "runtime": "Python 3.12 (.venv)",
                    "targets": ["Linux", "Windows", "macOS"],
                    "mode": "isolated",
                    "services": ["postgres"],
                    "permissions": ["local-workspace"],
                    "isolation": "Resets only disposable database tables.",
                    "expected": "Exit code 0 with clean baseline state.",
                },
                {
                    "id": "db-cleanup",
                    "kind": "service",
                    "purpose": "Stop and remove disposable containers and volumes",
                    "argv": ["docker", "compose", "down", "-v"],
                    "cwd": ".",
                    "runtime": "Docker Engine 27",
                    "targets": ["Linux", "Windows", "macOS"],
                    "mode": "isolated",
                    "permissions": ["local-workspace"],
                    "isolation": "Removes only the isolated test compose project.",
                    "expected": "Exit code 0 with no leftover test containers or volumes.",
                },
            ]
        )
    return doc


class EnvironmentTests(Case):
    def test_environment_valid_and_invalid_cases(self) -> None:
        minimal = make_environment()
        environment(minimal)
        full = make_environment(with_services=True)
        full["operations"][0].update(
            {
                "argv": ["python", "-c", "pass", "-c", ""],
                "scopes": ["apps/api"],
                "interfaces": ["docs/contracts/api.openapi.yaml"],
                "services": ["postgres"],
                "env": {"APP_ENV": "test", "EMPTY_OPT": ""},
                "fixtures": ["tests/fixtures/sample.json"],
            }
        )
        (self.root / "apps/api").mkdir(parents=True)
        self.write("tests/fixtures/sample.json", "{}\n")
        environment(full, self.root)

        bad_cases: list[tuple[str, Record]] = [
            ("unknown top key", {**minimal, "scopes": []}),
            ("empty permissions", {**minimal, "permissions": []}),
            ("empty operations", {**minimal, "operations": []}),
            ("empty services", {**minimal, "services": []}),
            (
                "invalid permission ID",
                {**minimal, "permissions": [{**minimal["permissions"][0], "id": "Local_Work"}]},
            ),
            (
                "invalid policy",
                {**minimal, "permissions": [{**minimal["permissions"][0], "policy": "allow"}]},
            ),
            (
                "invalid enforcement",
                {
                    **minimal,
                    "permissions": [{**minimal["permissions"][0], "enforcement": "verified"}],
                },
            ),
            (
                "prohibited permission on operation",
                {
                    **minimal,
                    "operations": [
                        {**minimal["operations"][0], "permissions": ["production-resources"]}
                    ],
                },
            ),
            (
                "unknown permission on operation",
                {
                    **minimal,
                    "operations": [{**minimal["operations"][0], "permissions": ["missing"]}],
                },
            ),
            (
                "unknown service on operation",
                {
                    **minimal,
                    "operations": [{**minimal["operations"][0], "services": ["postgres"]}],
                },
            ),
            (
                "missing level on test",
                {
                    **minimal,
                    "operations": [
                        {k: v for k, v in minimal["operations"][0].items() if k != "level"}
                    ],
                },
            ),
            (
                "level on non-test",
                {
                    **minimal,
                    "operations": [{**minimal["operations"][0], "kind": "check", "level": "unit"}],
                },
            ),
            (
                "empty argv",
                {**minimal, "operations": [{**minimal["operations"][0], "argv": []}]},
            ),
            (
                "empty executable",
                {**minimal, "operations": [{**minimal["operations"][0], "argv": ["", "--help"]}]},
            ),
            (
                "unsafe cwd",
                {**minimal, "operations": [{**minimal["operations"][0], "cwd": "../outside"}]},
            ),
            (
                "dot scope",
                {**minimal, "operations": [{**minimal["operations"][0], "scopes": ["."]}]},
            ),
            (
                "empty env map",
                {**minimal, "operations": [{**minimal["operations"][0], "env": {}}]},
            ),
            (
                "invalid env var name",
                {**minimal, "operations": [{**minimal["operations"][0], "env": {"BAD-KEY": "1"}}]},
            ),
            (
                "non-string env value",
                {**minimal, "operations": [{**minimal["operations"][0], "env": {"PORT": 5432}}]},
            ),
            (
                "unknown lifecycle operation",
                {
                    **full,
                    "services": [
                        {
                            **full["services"][0],
                            "lifecycle": {
                                **full["services"][0]["lifecycle"],
                                "start": "missing-op",
                            },
                        }
                    ],
                },
            ),
            (
                "missing cleanup lifecycle",
                {
                    **full,
                    "services": [
                        {
                            **full["services"][0],
                            "lifecycle": {"start": "db-start"},
                        }
                    ],
                },
            ),
        ]
        for label, bad in bad_cases:
            with self.subTest(case=label), self.assertRaises(Invalid):
                environment(bad, self.root)

        missing_dir = make_environment()
        missing_dir["operations"][0]["cwd"] = "apps/missing"
        with self.assertRaisesRegex(Invalid, "Missing operation cwd directory"):
            environment(missing_dir, self.root)

        missing_fixture = make_environment()
        missing_fixture["operations"][0]["fixtures"] = ["tests/fixtures/missing.json"]
        with self.assertRaisesRegex(Invalid, "Missing operation fixture path"):
            environment(missing_fixture, self.root)


class CatalogTests(Case):
    def test_catalog_shape(self) -> None:
        entry = {"id": "F001", "path": FEATURE_FILE}
        for doc in (
            {"features": [entry], "status": "ready"},
            {"features": [dict(entry, title="Search")]},
            {"features": []},
            {"features": entry},
            {"features": [entry, entry]},
            {"features": [{"id": "F001"}]},
            {"features": [dict(entry, id="F002")]},
            {"features": [dict(entry, id="F01", path="docs/features/F01/feature.yaml")]},
        ):
            with self.subTest(doc=doc), self.assertRaises(Invalid):
                catalog(doc)

    def test_numeric_order_across_id_widths(self) -> None:
        items = [
            {"id": key, "path": f"docs/features/{key}/feature.yaml"}
            for key in ("F002", "F999", "F1000")
        ]
        catalog({"features": items})
        with self.assertRaisesRegex(Invalid, "order"):
            catalog({"features": items[::-1]})

    def test_product_files_in_full_and_scoped_checks(self) -> None:
        self.write(SETTINGS, make_settings())
        Records(self.root, "setup").validate()
        index = []
        for key, deps in (("F001", []), ("F002", ["F001"])):
            path = f"docs/features/{key}/feature.yaml"
            index.append({"id": key, "path": path})
            self.write(
                path,
                {
                    "id": key,
                    "title": "Search",
                    "outcome": "Find available items.",
                    "priority": "high",
                    "status": "blocked" if deps else "ready",
                    "depends-on": deps,
                    "requirements": ["FR-01"],
                    "references": [SETTINGS],
                },
            )
        with self.assertRaisesRegex(Invalid, "catalog.yaml"):
            Records(self.root, "setup").validate()
        self.write(CATALOG, {"features": index})
        for phase in ("product", "setup"):
            with self.assertRaisesRegex(Invalid, "Missing document"):
                Records(self.root, phase).validate()
        self.write("docs/PRD.md", "# Search\n\nFR-01\n")
        Records(self.root, "product").validate()
        Records(self.root, scope="F002").validate(selected_only=True)
        self.write(CATALOG, {"features": index, "extra": True})
        with self.assertRaisesRegex(Invalid, "Unknown catalog"):
            Records(self.root, scope="F002").validate(selected_only=True)


class RecordsCase(Case):
    def setUp(self) -> None:
        super().setUp()
        self.write(SETTINGS, make_settings("local"))
        self.write(ENVIRONMENT, make_environment())
        self.write(CATALOG, {"features": [{"id": "F001", "path": FEATURE_FILE}]})
        self.write("docs/PRD.md", "# Product\n\n## Search\n\nFR-01\n")
        self.write("docs/features/F001/spec.md", "# Search\n\nAC-01\n")
        self.task: Record = {
            "id": "F001-T01-01",
            "title": "Build search index",
            "outcome": "Build the search index while keeping existing lookups intact.",
            "status": "ready",
            "depends-on": [],
            "covers": ["AC-01"],
            "criteria": ["Given sample docs, searching returns matching IDs."],
            "verification": {
                "method": "test-first",
                "level": "unit",
                "environment": "api / isolated",
                "checks": ["unit"],
            },
        }
        self.ticket: Record = {
            "id": "F001-T01",
            "title": "Implement search index",
            "outcome": "Deliver search indexing; UI stays out of scope.",
            "type": "feature",
            "scope": "core",
            "priority": "high",
            "status": "ready",
            "assignees": ["owner"],
            "depends-on": [],
            "covers": ["AC-01"],
            "references": [{"source": "docs/features/F001/spec.md#search", "focus": "AC-01"}],
            "tasks": [self.task],
        }
        self.feature: Record = {
            "id": "F001",
            "title": "Product Search",
            "outcome": "Users can find items by keyword.",
            "priority": "high",
            "status": "in-progress",
            "depends-on": [],
            "requirements": ["FR-01"],
            "references": [
                {"source": "docs/PRD.md#search", "focus": "FR-01"},
                {"source": "docs/features/F001/spec.md#search", "focus": "AC-01"},
            ],
            "acceptance": ["AC-01"],
            "delivery-strategy": "Deliver core search indexing in one vertical slice.",
            "tickets": [{"id": "F001-T01", "path": TICKET_FILE}],
        }
        self.save()

    def save(self) -> None:
        self.write(TICKET_FILE, self.ticket)
        self.write(FEATURE_FILE, self.feature)


class ValidationTests(RecordsCase):
    def test_baseline(self) -> None:
        base = self.commit()
        self.task["status"] = "in-progress"
        self.save()
        self.cli(
            "validate-artifacts.py",
            "--phase",
            "build",
            "--scope",
            "F001-T01",
            "--baseline",
            base,
        )
        self.task["criteria"] = ["Different"]
        self.save()
        self.cli("validate-artifacts.py", "--baseline", base, expect=1)
        self.write(TICKET_FILE, {k: v for k, v in self.ticket.items() if k != "tasks"})
        self.cli("validate-artifacts.py", "--baseline", base, expect=1)
        self.task["criteria"] = ["Given sample docs, searching returns matching IDs."]
        self.save()
        (self.root / ENVIRONMENT).unlink()
        self.assertIn("Deleted", self.cli("validate-artifacts.py", "--baseline", base, expect=1))

    def test_graph(self) -> None:
        for deps in [["F002"], ["F001"]]:
            with self.assertRaises(Invalid):
                graph({"F001": {"status": "ready", "depends-on": deps}})
        for status in ("ready", "canceled"):
            with self.assertRaises(Invalid):
                graph(
                    {
                        "F001": {"status": "ready", "depends-on": ["F002"]},
                        "F002": {
                            "status": status,
                            "depends-on": ["F001"] if status == "ready" else [],
                        },
                    }
                )
        with self.assertRaisesRegex(Invalid, "Human-only prerequisite"):
            graph(
                {
                    "F001-T01-01": {
                        "status": "ready",
                        "depends-on": [],
                        "verification": {"method": "manual", "checks": []},
                    },
                    "F001-T01-02": {
                        "status": "ready",
                        "depends-on": ["F001-T01-01"],
                        "verification": {"method": "test-first", "checks": ["unit"]},
                    },
                }
            )

    def test_coverage_and_enums(self) -> None:
        for key, value in (
            ("covers", ["AC-02"]),
            ("status", "canceled"),
            ("status", "READY"),
            ("depends-on", ["F002-T01-02"]),
            ("depends-on", ["F001-T01-01"]),
            ("id", "F01-T1-1"),
            ("id", 2),
            ("criteria", []),
            ("unknown", "bad"),
            ("assignee", "owner"),
        ):
            with self.subTest(field=key, value=value), self.assertRaises(Invalid):
                self.write(TICKET_FILE, {**self.ticket, "tasks": [{**self.task, key: value}]})
                Records(self.root).validate()
        for verification in (
            {**self.task["verification"], "checks": []},
            {**self.task["verification"], "method": "test-after"},
            {**self.task["verification"], "method": "manual"},
            {**self.task["verification"], "level": "manual"},
            {**self.task["verification"], "exception": "Not test-after"},
            {**self.task["verification"], "procedure": "Not manual"},
        ):
            with self.subTest(verification=verification), self.assertRaises(Invalid):
                self.write(
                    TICKET_FILE,
                    {
                        **self.ticket,
                        "tasks": [{**self.task, "verification": verification}],
                    },
                )
                Records(self.root).validate()
        for change in (
            {"tasks": [self.task, self.task]},
            {"status": "done"},
            {"status": "CANCELLED"},
            {"id": "F001-T02"},
            {"type": "docs"},
            {"scope": "Core"},
            {"priority": "urgent"},
            {"assignees": []},
            {"extra": True},
        ):
            with self.subTest(change=change), self.assertRaises(Invalid):
                self.write(TICKET_FILE, {**self.ticket, **change})
                Records(self.root).validate()

    def test_valid_test_after_and_manual_tasks(self) -> None:
        self.ticket["tasks"] = [
            self.task,
            {
                **self.task,
                "id": "F001-T01-02",
                "verification": {
                    "method": "test-after",
                    "level": "system",
                    "environment": "cli / isolated",
                    "checks": ["unit"],
                    "exception": "Approved during task planning for exploratory CLI wiring.",
                },
            },
            {
                **self.task,
                "id": "F001-T01-03",
                "verification": {
                    "method": "manual",
                    "level": "e2e",
                    "environment": "web / desktop",
                    "checks": [],
                    "procedure": "Run checkout flow and verify visual focus order with reviewer.",
                },
            },
        ]
        self.save()
        Records(self.root).validate()

    def test_later_phase(self) -> None:
        (self.root / ENVIRONMENT).unlink()
        Records(self.root, "product").validate()
        with self.assertRaises(Invalid):
            Records(self.root, "scaffold").validate()
        self.write(ENVIRONMENT, make_environment())
        self.task["verification"]["checks"] = ["missing-op"]
        self.save()
        with self.assertRaisesRegex(Invalid, "Unknown verification check"):
            Records(self.root, "build", "F001-T01").validate()
        self.task["status"] = "canceled"
        self.task["cancellation"] = {
            "reason": "Superseded.",
            "affected": [],
            "canceled-by": "owner",
            "canceled-at": "2026-12-31",
            "references": [SETTINGS],
        }
        replacement = {
            **self.task,
            "id": "F001-T01-02",
            "status": "ready",
            "verification": {**self.task["verification"], "checks": ["unit"]},
        }
        replacement.pop("cancellation")
        self.ticket["tasks"] = [self.task, replacement]
        self.save()
        Records(self.root).validate()
        self.write(CATALOG, {"features": []})
        with self.assertRaises(Invalid):
            Records(self.root).validate()

    def test_spec_phase_validation(self) -> None:
        self.write("docs/features/F001/api-contract.md", "# API Contract\n\nValid.\n")
        self.write("docs/features/F001/data-impact.md", "# Data Impact\n\nValid.\n")
        self.write(
            "docs/features/F001/ui-prototype/README.md",
            "# UI Prototype\n\n- [Spec](../spec.md#search)\n",
        )
        Records(self.root, "spec", "F001").validate()
        Records(self.root).validate()
        for bad_scope in (None, "F001-T01"):
            with self.subTest(scope=bad_scope), self.assertRaises(Invalid):
                Records(self.root, "spec", bad_scope).validate()
        for bad_status in ("ready", "blocked"):
            with self.subTest(status=bad_status), self.assertRaises(Invalid):
                self.write(FEATURE_FILE, {**self.feature, "status": bad_status})
                Records(self.root, "spec", "F001").validate()
        self.save()
        self.write("docs/features/F001/spec.md", "# Search\n\n<pending>\n")
        with self.assertRaises(Invalid):
            Records(self.root, "spec", "F001").validate()
        with self.assertRaises(Invalid):
            Records(self.root).validate()
        self.write("docs/features/F001/spec.md", "# Search\n\nAC-01\n")
        for optional in (
            "docs/features/F001/api-contract.md",
            "docs/features/F001/data-impact.md",
            "docs/features/F001/ui-prototype/README.md",
        ):
            original = (self.root / optional).read_text(encoding="utf8")
            with self.subTest(optional=optional), self.assertRaises(Invalid):
                self.write(optional, "# Bad\n\n<unfilled>\n")
                Records(self.root).validate()
            self.write(optional, original)
        (self.root / "docs/features/F001/spec.md").unlink()
        with self.assertRaises(Invalid):
            Records(self.root).validate()

    def test_review_phase_requires_decision(self) -> None:
        with self.assertRaisesRegex(Invalid, "Missing review decision"):
            Records(self.root, "review", "F001-T01").validate()
        self.ticket["decisions"] = [
            {
                "revision": "a" * 40,
                "outcome": "Approved ticket implementation for ship.",
                "confirmed-by": "reviewer",
                "confirmed-at": "2026-12-31",
                "references": ["https://github.com/example/demo/pull/10"],
            }
        ]
        self.save()
        Records(self.root, "review", "F001-T01").validate()

    def test_selection(self) -> None:
        self.write("docs/features/F002/feature.yaml", "invalid: [")
        Records(self.root, scope="F001-T01").validate(selected_only=True)
        with self.assertRaises(Invalid):
            Records(self.root).validate()
        self.feature["depends-on"] = ["F002"]
        self.save()
        with self.assertRaises(Invalid):
            Records(self.root, scope="F001-T01").validate(selected_only=True)

    def test_history_decisions_and_results(self) -> None:
        results: list[Record] = [
            {
                "revision": "a" * 40,
                "check": "unit",
                "verdict": "fail",
                "observed": "Expected assertion failed in TDD red phase.",
            }
        ]
        self.task["results"] = results
        self.ticket["decisions"] = [
            {
                "revision": "a" * 40,
                "outcome": "Approved task plan.",
                "confirmed-by": "reviewer",
                "confirmed-at": "2026-12-30",
                "references": [{"source": "https://example.org/pr/1", "focus": "comment 1"}],
            }
        ]
        self.save()
        base = self.commit()
        self.task["results"].append(
            {
                "revision": "b" * 40,
                "check": "unit",
                "verdict": "pass",
                "observed": "All unit assertions passed.",
                "environment": "api / isolated",
                "references": [{"source": "https://example.org/run/2"}],
            }
        )
        self.save()
        Records(self.root, baseline=base).validate()
        self.task["results"].pop(0)
        self.save()
        with self.assertRaises(Invalid):
            Records(self.root, baseline=base).validate()

    def test_markdown_and_code_placeholders(self) -> None:
        self.write(
            "AGENTS.md",
            "# Project\n\nRead [settings](docs/project/settings.yaml) or <https://example.org>.\n"
            "Use `Array<string>` and `ship <ticket-id>`.\n\n"
            "```ts\nconst items: Array<number> = []; // <!-- example -->\n```\n",
        )
        self.cli("validate-artifacts.py", "--record", "AGENTS.md")
        for body in (
            "<Replace me>",
            "<!-- Private -->",
            "[Broken](missing.md)",
            "[Unsafe](.agenix/scratch/a)",
        ):
            self.write("AGENTS.md", body)
            self.cli("validate-artifacts.py", "--record", "AGENTS.md", expect=1)

    def test_references(self) -> None:
        references(self.root, {"references": ["docs/features/F001/spec.md#search"]})
        for key in ("id", "ticket-id", "project-id"):
            with self.assertRaises(Invalid):
                references(self.root, {key: 123})
        for ref in (
            "<path>",
            "missing",
            "../other",
            "docs/features/F001/spec.md#unknown",
        ):
            with self.assertRaises(Invalid):
                references(self.root, {"references": [ref]})

    def test_precise_references(self) -> None:
        target = "docs/PRD.md#payment-rules"
        self.write("docs/PRD.md", "# Rules\n\n## Payment Rules\n\nR-17\nR-18\n")
        refs = [
            {"source": target, "focus": "R-17", "purpose": "Partial refund"},
            {"source": target, "focus": "R-18"},
        ]
        self.feature["references"] = [*refs, "docs/features/F001/spec.md#search"]
        self.ticket["references"] = refs
        self.task["results"] = [
            {
                "revision": "abc",
                "check": "unit",
                "verdict": "pass",
                "observed": "pass",
                "references": [{"source": "https://example.org/report", "focus": "case 2"}],
            }
        ]
        self.save()
        Records(self.root).validate()
        for bad in (
            [{"source": target, "focus": ""}],
            [{"source": target, "purpose": False}],
            [{"source": "../outside"}],
            [{"focus": "R-17"}],
            [{"source": target, "fokus": "R-17"}],
            [{"source": target, "purpose": "<Confirm>"}],
            [refs[0], refs[0]],
            [target, {"source": target}],
        ):
            with self.subTest(ref=bad), self.assertRaises(Invalid):
                references(self.root, {"references": bad})

    def test_markdown_fragments(self) -> None:
        self.write("rules.md", "# Kiểm tra\n~~~text\n## Example\n~~~\n## Limits\n## Limits\n")
        self.write("docs/blueprint/conventions/code.md", "# Code\n")
        self.write(
            "AGENTS.md",
            "# Guide\n\n- [Conventions](docs/blueprint/conventions/)\n- [Rules](rules.md#limits-1)\n",
        )
        references(
            self.root,
            {
                "references": [
                    "rules.md#ki%E1%BB%83m-tra",
                    "rules.md#limits-1",
                    "docs/blueprint/conventions/",
                ]
            },
        )
        document(self.root, "rules.md")
        document(self.root, "AGENTS.md")
        for target in (
            "rules.md#",
            "rules.md#example",
            "rules.md#limits-2",
            "rules.md/",
            "docs/blueprint/missing/",
            "docs/blueprint/conventions/#code",
            "docs/blueprint/conventions#code",
            "docs/features/catalog.yaml#missing",
        ):
            with self.subTest(target=target), self.assertRaises(Invalid):
                references(self.root, {"references": [{"source": target, "focus": "row 4"}]})
        self.write("bad-dir-link.md", "# Bad\n\n- [File as dir](rules.md/)\n")
        with self.assertRaises(Invalid):
            document(self.root, "bad-dir-link.md")

    def test_jira_mapping(self) -> None:
        (self.root / TICKET_FILE).unlink()
        (self.root / TICKET_FILE).parent.rmdir()
        self.write(SETTINGS, make_settings("jira"))
        self.feature["tickets"] = [
            {
                "id": "F001-T01",
                "key": "EX-12",
                "url": "https://example.atlassian.net/browse/EX-12",
            }
        ]
        self.write(FEATURE_FILE, self.feature)
        Records(self.root).validate()
        self.feature["tickets"] = [
            {
                "id": "F001-T01",
                "key": "XX-12",
                "url": "https://example.atlassian.net/browse/XX-12",
            }
        ]
        self.write(FEATURE_FILE, self.feature)
        with self.assertRaises(Invalid):
            Records(self.root).validate()

    def test_cancellation(self) -> None:
        self.ticket["tasks"].append(
            {
                **self.task,
                "id": "F001-T01-02",
                "status": "canceled",
                "cancellation": {
                    "reason": "Duplicate",
                    "affected": [],
                    "canceled-by": "maintainer",
                    "canceled-at": "2026-12-30",
                    "references": [{"source": "https://example.org/pr/9"}],
                },
            }
        )
        self.save()
        Records(self.root).validate()
        self.task["depends-on"] = ["F001-T01-02"]
        self.save()
        with self.assertRaisesRegex(Invalid, "Canceled prerequisite"):
            Records(self.root).validate()

    def test_remote(self) -> None:
        (self.root / TICKET_FILE).unlink()
        (self.root / TICKET_FILE).parent.rmdir()
        self.write(SETTINGS, make_settings("github"))
        self.feature["tickets"] = [
            {
                "id": "F001-T01",
                "key": "12",
                "url": "https://github.com/example/demo/issues/12",
            }
        ]
        self.write(FEATURE_FILE, self.feature)
        Records(self.root).validate()
        for bad in (
            {
                "id": "F001-T01",
                "key": 12,
                "url": "https://github.com/example/demo/issues/12",
            },
            {
                "id": "F001-T01",
                "path": TICKET_FILE,
                "key": "12",
                "url": "https://github.com/example/demo/issues/12",
            },
        ):
            self.feature["tickets"] = [bad]
            self.write(FEATURE_FILE, self.feature)
            with self.assertRaises(Invalid):
                Records(self.root).validate()

    def test_settings_schema(self) -> None:
        ops: list[Record] = [
            {
                "id": "publish-pkg",
                "type": "release",
                "target": "npm registry",
                "description": "Publish package and verify checksum.",
            },
            {
                "id": "deploy-api",
                "type": "deployment",
                "target": "production API",
                "description": "Deploy container image and verify health check.",
            },
            {
                "id": "enable-flag",
                "type": "activation",
                "target": "production checkout",
                "description": "Enable search feature flag and confirm metrics.",
            },
            {
                "id": "apply-infra",
                "type": "infrastructure",
                "target": "production database",
                "description": "Apply Terraform state and verify drift check.",
            },
        ]
        for valid in (
            make_settings("local", release_operations=ops),
            {
                **make_settings("local"),
                "merge": {"method": "merge", "queue": True},
                "project": {
                    "scope": "Web app and API.",
                    "types": ["web-frontend", "backend", "cli"],
                    "targets": ["Linux x64", "Chrome latest"],
                },
            },
        ):
            self.write(SETTINGS, valid)
            Records(self.root).validate()
        base = make_settings("local")
        invalid_local: list[Record] = [
            {k: v for k, v in base.items() if k != "repository"},
            {k: v for k, v in base.items() if k != "default-branch"},
            {k: v for k, v in base.items() if k != "merge"},
            {k: v for k, v in base.items() if k != "project"},
            {k: v for k, v in base.items() if k != "helper"},
            {k: v for k, v in base.items() if k != "tracking"},
            {**base, "helper-revision": "a" * 40},
            {**base, "languages": {"discussion": "vi"}},
            {**base, "github": {"status-mode": "detailed"}},
            {**base, "minimum-versions": {"python": "3.11"}},
            {**base, "independent-task-closure": True},
            {**base, "state": "ready"},
            {**base, "repository": "https://github.com/example/demo"},
            {**base, "default-branch": "main branch"},
            {**base, "default-branch": "release..1"},
            {**base, "default-branch": "main.lock"},
            {**base, "merge": {"method": "fast-forward", "queue": False}},
            {**base, "merge": {"method": "squash", "queue": "false"}},
            {**base, "merge": {"method": "squash", "queue": False, "extra": True}},
            {**base, "project": {**base["project"], "scope": ""}},
            {**base, "project": {**base["project"], "types": []}},
            {**base, "project": {**base["project"], "types": ["mobile"]}},
            {**base, "project": {**base["project"], "types": ["backend", "backend"]}},
            {**base, "project": {**base["project"], "targets": []}},
            {**base, "project": {**base["project"], "extra": "x"}},
            {**base, "helper": {"repository": "invalid", "revision": "a" * 40}},
            {**base, "helper": {"repository": "phatnguyen975/agenix", "revision": "A" * 40}},
            {**base, "helper": {"repository": "phatnguyen975/agenix", "revision": "short"}},
            {**base, "tracking": "linear"},
            {**base, "native-links": False},
            {**base, "jira": make_settings("jira")["jira"]},
            {**base, "release-operations": []},
            {**base, "release-operations": [ops[0], ops[0]]},
            {**base, "release-operations": [{**ops[0], "type": "build"}]},
            {**base, "release-operations": [{**ops[0], "target": ""}]},
            {**base, "release-operations": [{**ops[0], "extra": "bad"}]},
        ]
        for bad in invalid_local:
            with self.subTest(bad=bad), self.assertRaises(Invalid):
                self.write(SETTINGS, bad)
                Records(self.root).validate()

        (self.root / TICKET_FILE).unlink()
        (self.root / TICKET_FILE).parent.rmdir()
        self.feature["tickets"] = [
            {
                "id": "F001-T01",
                "key": "12",
                "url": "https://github.com/example/demo/issues/12",
            }
        ]
        self.write(FEATURE_FILE, self.feature)
        gh_base = make_settings("github", native_links=False)
        self.write(SETTINGS, gh_base)
        Records(self.root).validate()
        for bad in (
            {k: v for k, v in gh_base.items() if k != "native-links"},
            {**gh_base, "native-links": "true"},
            {**gh_base, "jira": make_settings("jira")["jira"]},
        ):
            with self.subTest(github_bad=bad), self.assertRaises(Invalid):
                self.write(SETTINGS, bad)
                Records(self.root).validate()

        self.feature["tickets"] = [
            {
                "id": "F001-T01",
                "key": "EX-12",
                "url": "https://example.atlassian.net/browse/EX-12",
            }
        ]
        self.write(FEATURE_FILE, self.feature)
        jira_base = make_settings("jira")
        jira_cfg = jira_base["jira"]
        ticket_map = jira_cfg["mapping"]["ticket"]
        task_map = jira_cfg["mapping"]["task"]
        for bad in (
            {k: v for k, v in jira_base.items() if k != "jira"},
            {k: v for k, v in jira_base.items() if k != "native-links"},
            make_settings("jira", jira_overrides={"site-url": "https://example.atlassian.net/"}),
            make_settings("jira", jira_overrides={"site-url": "http://example.atlassian.net"}),
            make_settings(
                "jira", jira_overrides={"cloud-id": "01234567-0123-0123-0123-0123456789AB"}
            ),
            make_settings("jira", jira_overrides={"project-key": "ex"}),
            make_settings("jira", jira_overrides={"project-id": 10001}),
            make_settings("jira", jira_overrides={"project-id": "abc"}),
            make_settings("jira", jira_overrides={"extra": "bad"}),
            make_settings("jira", jira_overrides={"mapping": {"ticket": ticket_map}}),
            make_settings(
                "jira",
                jira_overrides={
                    "mapping": {"ticket": ticket_map, "task": {**task_map, "id": "10001"}}
                },
            ),
            make_settings(
                "jira",
                jira_overrides={
                    "mapping": {
                        "ticket": {
                            "id": "10001",
                            "statuses": {**ticket_map["statuses"], "ready": "10"},
                        },
                        "task": task_map,
                    }
                },
            ),
            make_settings(
                "jira",
                jira_overrides={
                    "mapping": {
                        "ticket": {
                            "id": "10001",
                            "statuses": {
                                k: v for k, v in ticket_map["statuses"].items() if k != "canceled"
                            },
                        },
                        "task": task_map,
                    }
                },
            ),
            make_settings(
                "jira",
                jira_overrides={
                    "mapping": {
                        "ticket": {
                            "id": "10001",
                            "statuses": {**ticket_map["statuses"], "done": 14},
                        },
                        "task": task_map,
                    }
                },
            ),
        ):
            with self.subTest(jira_bad=bad), self.assertRaises(Invalid):
                self.write(SETTINGS, bad)
                Records(self.root).validate()

    def test_validate_settings_pins_cli(self) -> None:
        base = self.commit()
        good_args = (
            "--phase",
            "setup",
            "--baseline",
            base,
            "--repository",
            "example/demo",
            "--default-branch",
            "main",
            "--helper-repository",
            "phatnguyen975/agenix",
            "--helper-revision",
            "a" * 40,
        )
        self.cli("validate-artifacts.py", *good_args)
        for flag, wrong in (
            ("--repository", "other/demo"),
            ("--repository", ""),
            ("--default-branch", "develop"),
            ("--helper-repository", "other/agenix"),
            ("--helper-revision", "b" * 40),
        ):
            with self.subTest(flag=flag, wrong=wrong):
                self.cli("validate-artifacts.py", flag, wrong, expect=1)
        self.cli(
            "validate-artifacts.py",
            "--record",
            "docs/PRD.md",
            "--repository",
            "example/demo",
            expect=1,
        )
        (self.root / SETTINGS).unlink()
        self.cli("validate-artifacts.py", "--repository", "example/demo", expect=1)
