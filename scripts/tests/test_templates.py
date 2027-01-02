"""Render representative project data through the shared templates."""

import re
from pathlib import Path

import yaml
from helpers.core import SHA, STATUSES, Invalid
from helpers.records import (
    CATALOG_KEYS,
    ENVIRONMENT,
    ENVIRONMENT_KEYS,
    HELPER_KEYS,
    JIRA_KEYS,
    JIRA_MAPPING_KEYS,
    JIRA_ROLE_KEYS,
    MERGE_KEYS,
    OPERATION_KEYS,
    PATH_MAPPING_KEYS,
    PERMISSION_KEYS,
    PROJECT_KEYS,
    RELEASE_OPERATION_KEYS,
    SERVICE_KEYS,
    SERVICE_LIFECYCLE_KEYS,
    SETTINGS,
    SETTINGS_KEYS,
    Records,
    catalog,
    document,
    environment,
)
from helpers.tracking import adf, parse_remote_metadata, plain
from helpers.yaml_io import load

from .test_records import (
    FEATURE_FILE,
    TICKET_FILE,
    RecordsCase,
    make_environment,
    make_settings,
)

TEMPLATES = Path(__file__).resolve().parents[2] / "templates"
SETUP_ASSETS = Path(__file__).resolve().parents[2] / "skills/workflows/setup/assets"
PRODUCT_ASSETS = Path(__file__).resolve().parents[2] / "skills/workflows/product/assets"
ARCHITECTURE_ASSETS = Path(__file__).resolve().parents[2] / "skills/workflows/architecture/assets"
SCAFFOLD_ASSETS = Path(__file__).resolve().parents[2] / "skills/workflows/scaffold/assets"
SPEC_ASSETS = Path(__file__).resolve().parents[2] / "skills/workflows/spec/assets"


class TemplateTests(RecordsCase):
    def test_markdown_templates(self) -> None:
        for template in (
            "project-instructions.md",
            "tracking/native-ticket.md",
            "tracking/native-task.md",
        ):
            raw = (TEMPLATES / template).read_text(encoding="utf8")
            self.assertNotIn("<!--", raw)
            self.write("example.md", raw)
            with self.assertRaises(Invalid):
                document(self.root, "example.md")
            rendered = re.sub(r"<[^<>]+>", "Verified content", raw)
            self.assertNotRegex(rendered, r"[<>]")
            self.write("example.md", rendered)
            document(self.root, "example.md")
            if template.startswith("tracking/"):
                doc = adf(rendered)
                text = plain(doc)
                self.assertIn("Verified content", text)
                self.assertTrue(any(node["type"] == "table" for node in doc["content"]))
                with self.assertRaises(Invalid):
                    adf("<Incomplete instructions\non two lines>")

    def test_native_ticket_metadata_roundtrip(self) -> None:
        body = (
            "## Outcome\n\nDeliver search index.\n\n"
            "## Details\n\n"
            "- **Feature:** [F001](https://github.com/example/demo/blob/main/docs/features/F001/feature.yaml)\n"
            "- **Type:** feature\n"
            "- **Scope:** core\n"
            "- **Priority:** high\n"
            "- **Covers:** AC-01, AC-02\n\n"
            "## Dependencies\n\n"
            "- [F001-T01](https://github.com/example/demo/issues/11)\n\n"
            "## References\n\n"
            "| Source | Focus | Purpose |\n"
            "| ------ | ----- | ------- |\n"
            "| https://github.com/example/demo | AC-01 | — |\n"
        )
        doc = adf(body)
        covers, deps = parse_remote_metadata(plain(doc), "F001-T02")
        self.assertEqual(covers, ["AC-01", "AC-02"])
        self.assertEqual(deps, ["F001-T01"])

    def test_feature_at_product_and_planning(self) -> None:
        feature = load((TEMPLATES / "feature.yaml").read_bytes())
        ticket = load((TEMPLATES / "tracking/local-ticket.yaml").read_bytes())
        self.assertLessEqual(self.feature.keys(), feature.keys())
        self.assertLessEqual(self.ticket.keys(), ticket.keys())
        self.assertLessEqual(self.task.keys(), ticket["tasks"][0].keys())
        self.assertLessEqual(
            self.task["verification"].keys(), ticket["tasks"][0]["verification"].keys()
        )
        self.write(FEATURE_FILE, feature)
        with self.assertRaises(Invalid):
            Records(self.root).validate()
        product = {
            k: v
            for k, v in self.feature.items()
            if k not in ("acceptance", "delivery-strategy", "tickets")
        }
        product.update(
            status="ready",
            references=[{"source": "docs/PRD.md#search", "focus": "FR-01"}],
        )
        self.write(FEATURE_FILE, product)
        (self.root / TICKET_FILE).unlink()
        Records(self.root, "product").validate()
        with self.assertRaises(Invalid):
            Records(self.root, "plan", "F001").validate()
        self.ticket.pop("tasks")
        self.save()
        Records(self.root, "plan", "F001").validate()
        with self.assertRaises(Invalid):
            Records(self.root, "build", "F001-T01").validate()

    def test_status_is_the_only_lifecycle_field(self) -> None:
        feature = load((TEMPLATES / "feature.yaml").read_bytes())
        ticket = load((TEMPLATES / "tracking/local-ticket.yaml").read_bytes())
        for template in (feature, ticket, ticket["tasks"][0]):
            self.assertIn("status", template)
            self.assertNotIn("state", template)
        for record in (self.feature, self.ticket, self.task):
            status = record["status"]
            record["status"] = None
            self.save()
            with self.assertRaises(Invalid):
                Records(self.root).validate()
            del record["status"]
            record["state"] = status
            self.save()
            with self.assertRaises(Invalid):
                Records(self.root).validate()
            record["status"] = record["state"]
            self.save()
            with self.assertRaises(Invalid):
                Records(self.root).validate()
            del record["state"]
        for field in ("state", "status"):
            self.feature["tickets"][0][field] = "ready"
            self.save()
            with self.assertRaises(Invalid):
                Records(self.root).validate()
            del self.feature["tickets"][0][field]

    def test_optional_fields(self) -> None:
        for field, value in (
            ("journeys", []),
            ("quality-goals", False),
            ("exclusions", []),
            ("delivery-strategy", ""),
            ("unknown-field", "bad"),
        ):
            with self.subTest(field=field), self.assertRaises(Invalid):
                self.write(FEATURE_FILE, {**self.feature, field: value})
                Records(self.root).validate()

    def test_settings_template(self) -> None:
        raw = load((SETUP_ASSETS / "settings.yaml").read_bytes())
        self.assertEqual(raw.keys(), SETTINGS_KEYS)
        self.assertEqual(raw["merge"].keys(), MERGE_KEYS)
        self.assertEqual(raw["project"].keys(), PROJECT_KEYS)
        self.assertEqual(raw["helper"].keys(), HELPER_KEYS)
        self.assertEqual(raw["helper"]["repository"], "phatnguyen975/agenix")
        self.assertEqual(raw["jira"].keys(), JIRA_KEYS)
        self.assertEqual(raw["jira"]["mapping"].keys(), JIRA_MAPPING_KEYS)
        for role in ("ticket", "task"):
            self.assertEqual(raw["jira"]["mapping"][role].keys(), JIRA_ROLE_KEYS)
            self.assertEqual(raw["jira"]["mapping"][role]["statuses"].keys(), set(STATUSES))
        self.assertEqual(raw["release-operations"][0].keys(), RELEASE_OPERATION_KEYS)
        self.write(SETTINGS, raw)
        with self.assertRaises(Invalid):
            Records(self.root).validate()
        self.write(SETTINGS, make_settings("local"))
        self.cli("validate-artifacts.py", "--phase", "setup")

    def test_ci_artifacts_template(self) -> None:
        raw_text = (SETUP_ASSETS / "ci-artifacts.yml").read_text(encoding="utf8")
        workflow = yaml.safe_load(raw_text)
        self.assertEqual(workflow["name"], "Artifacts CI")
        triggers = workflow.get("on", workflow.get(True))
        self.assertEqual(set(triggers), {"pull_request", "merge_group", "push"})
        self.assertEqual(triggers["push"]["branches"], ["<default-branch>"])
        self.assertEqual(workflow["permissions"], {"contents": "read"})
        validate_job = workflow["jobs"]["validate"]
        gate_job = workflow["jobs"]["gate"]
        self.assertEqual(validate_job["name"], "Validate Artifacts (${{ matrix.os }})")
        self.assertEqual(gate_job["name"], "Artifacts Gate")
        self.assertEqual(
            validate_job["strategy"]["matrix"]["os"],
            ["ubuntu-latest", "windows-latest", "macos-latest"],
        )
        self.assertEqual(validate_job["env"]["HELPER_REPOSITORY"], "phatnguyen975/agenix")
        self.assertEqual(validate_job["env"]["HELPER_REVISION"], "<helper-revision>")
        self.assertEqual(gate_job["permissions"], {})
        for step in validate_job["steps"]:
            self.assertIn("name", step)
            if "uses" in step:
                _, _, ref = step["uses"].partition("@")
                self.assertRegex(ref, rf"^{SHA}$")
        self.assertNotIn("helpers.", raw_text)
        self.assertIn("--helper-revision", raw_text)

    def test_catalog_template(self) -> None:
        raw = load((PRODUCT_ASSETS / "catalog.yaml").read_bytes())
        self.assertEqual(raw.keys(), CATALOG_KEYS)
        self.assertEqual(len(raw["features"]), 1)
        self.assertEqual(raw["features"][0].keys(), PATH_MAPPING_KEYS)
        with self.assertRaises(Invalid):
            catalog(raw)
        raw["features"][0].update(id="F001", path=FEATURE_FILE)
        catalog(raw)

    def test_architecture_templates(self) -> None:
        for name in (
            "tech-stack-template.md",
            "ui-design-template.md",
            "convention-template.md",
        ):
            raw = (ARCHITECTURE_ASSETS / name).read_text(encoding="utf8")
            with self.subTest(template=name):
                self.assertNotIn("<!--", raw)
                for field in ("Status", "Owner", "Revision"):
                    self.assertRegex(raw, rf"(?m)^> \*\*{field}:\*\* .+  $")
                self.assertRegex(raw, r"(?m)^> \*\*Last Updated:\*\* .+(?<!  )$")
                self.write("blueprint.md", raw)
                with self.assertRaises(Invalid):
                    document(self.root, "blueprint.md")
                rendered = re.sub(r"<[^<>]+>", "Verified content", raw)
                self.assertNotRegex(re.sub(r"(?m)^> ", "", rendered), r"[<>]")
                self.write("blueprint.md", rendered)
                document(self.root, "blueprint.md")

    def test_environment_template(self) -> None:
        raw = load((SCAFFOLD_ASSETS / "environment.yaml").read_bytes())
        self.assertEqual(raw.keys(), ENVIRONMENT_KEYS)
        self.assertEqual(raw["services"][0].keys(), SERVICE_KEYS)
        self.assertEqual(raw["services"][0]["lifecycle"].keys(), SERVICE_LIFECYCLE_KEYS)
        self.assertEqual(raw["permissions"][0].keys(), PERMISSION_KEYS)
        self.assertEqual(raw["operations"][0].keys(), OPERATION_KEYS)
        with self.assertRaises(Invalid):
            environment(raw)
        self.write(ENVIRONMENT, raw)
        with self.assertRaises(Invalid):
            Records(self.root).validate()
        self.write(ENVIRONMENT, make_environment(with_services=True))
        self.cli("validate-artifacts.py", "--phase", "scaffold")

    def test_scope_instructions_template(self) -> None:
        raw = (SCAFFOLD_ASSETS / "scope-instructions-template.md").read_text(encoding="utf8")
        self.assertNotIn("<!--", raw)
        self.write("apps/api/README.md", raw)
        with self.assertRaises(Invalid):
            document(self.root, "apps/api/README.md")
        rendered = re.sub(r"<[^<>]+>", "Verified content", raw)
        self.assertNotRegex(rendered, r"[<>]")
        self.write("apps/api/README.md", rendered)
        document(self.root, "apps/api/README.md")

    def test_ui_prototype_template(self) -> None:
        raw = (SPEC_ASSETS / "ui-prototype-template.md").read_text(encoding="utf8")
        self.assertNotIn("<!--", raw)
        for field in ("Status", "Owner", "Revision"):
            self.assertRegex(raw, rf"(?m)^> \*\*{field}:\*\* .+  $")
        self.assertRegex(raw, r"(?m)^> \*\*Last Updated:\*\* .+(?<!  )$")
        self.write("docs/features/F001/ui-prototype/README.md", raw)
        with self.assertRaises(Invalid):
            document(self.root, "docs/features/F001/ui-prototype/README.md")
        rendered = re.sub(r"<[^<>]+>", "Verified content", raw)
        self.assertNotRegex(re.sub(r"(?m)^> ", "", rendered), r"[<>]")
        self.write("docs/features/F001/ui-prototype/README.md", rendered)
        document(self.root, "docs/features/F001/ui-prototype/README.md")
