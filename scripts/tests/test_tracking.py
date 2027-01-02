import unittest
from email.message import Message
from io import BytesIO
from pathlib import Path
from unittest.mock import Mock, patch
from urllib.error import HTTPError

from helpers.core import Invalid, Record, Unavailable
from helpers.github_adapter import GitHub
from helpers.jira_adapter import CATEGORIES, LABELS, Jira, resolve
from helpers.jira_client import Client, request
from helpers.tracking import (
    adf,
    content,
    has_placeholder,
    identity,
    parse_remote_metadata,
    plain,
    prepare,
    verify_dependencies,
)

from .support import Case


class CommonTests(unittest.TestCase):
    def test_dependencies(self) -> None:
        adapter = Mock()
        expected = {"F001-T01": "1"}
        issue = {"description": "F001-T01-02"}
        adapter.prerequisites.return_value = {"1"}
        verify_dependencies(adapter, issue, expected, native=True)
        adapter.prerequisites.return_value = {"2"}
        for native in (True, False):
            with self.assertRaises(Invalid):
                verify_dependencies(adapter, issue, expected, native=native)
        issue["description"] = "Depends on F001-T01."
        verify_dependencies(adapter, issue, expected, native=False)

    def test_resume(self) -> None:
        api = Mock()
        api.get.return_value = {
            "item": "F001-T01",
            "assignee": "owner",
            "status": "ready",
        }
        existing = {"item": "F001-T01-01", "assignee": "owner", "parent": "1"}
        args = (api, "F001-T01-01", "1", "owner")
        api.search.return_value = []
        with self.assertRaises(Unavailable):
            prepare(*args, create=False)
        self.assertIsNone(prepare(*args, create=True))
        api.search.return_value = [existing]
        self.assertEqual(prepare(*args, create=False), existing)
        api.search.return_value = [existing, existing]
        with self.assertRaises(Invalid):
            prepare(*args, create=True)
        for actor in ("other", "", None):
            api.get.return_value = {
                "item": "F001-T01",
                "assignee": actor,
                "status": "ready",
            }
            with self.assertRaises(Invalid):
                prepare(*args, create=True)

    def test_markdown_and_adf_structures(self) -> None:
        self.assertEqual(identity("F003-T01-02: Test"), "F003-T01-02")
        self.assertEqual(identity("F003-T01xx"), "")
        for invalid in ("", "<pending>", "<...>", "<Replace\nOmit.>", "<!-- placeholder -->"):
            with self.assertRaises(Invalid):
                content(invalid)
        for prose in (
            "p95 < 200 ms and contrast > 4.5:1",
            "latency <200ms and uptime >99%",
            "a < 1\nb > 2",
        ):
            self.assertFalse(has_placeholder(prose))
        for placeholder in ("<pending>", "<...>", "<feature-id>", "<Add row\nOmit if none.>"):
            self.assertTrue(has_placeholder(placeholder))
        md = (
            "## Outcome\n\n"
            "Use `Array<string>` with **bold** and [F003](https://example.org/f3).\n\n"
            "- **Type:** feature\n"
            "- **Covers:** AC-01, AC-02\n\n"
            "1. Step one\n"
            "2. Step two\n\n"
            "| Source | Focus |\n"
            "| ------ | ----- |\n"
            "| https://example.org | AC-01 |\n\n"
            "```python\nx: list[int] = []  # <ok>\n```\n"
        )
        doc = adf(md)
        node_types = [n["type"] for n in doc["content"]]
        self.assertEqual(
            node_types,
            ["heading", "paragraph", "bulletList", "orderedList", "table", "codeBlock"],
        )
        extracted = plain(doc)
        self.assertIn("## Outcome", extracted)
        self.assertIn("Array<string>", extracted)
        self.assertIn("[F003](https://example.org/f3)", extracted)
        self.assertIn("Source | Focus", extracted)
        bare_link = {
            "type": "doc",
            "version": 1,
            "content": [
                {
                    "type": "paragraph",
                    "content": [
                        {
                            "type": "text",
                            "text": "https://example.org/plain",
                            "marks": [
                                {"type": "link", "attrs": {"href": "https://example.org/plain"}}
                            ],
                        },
                        {"type": "text", "text": " "},
                        {
                            "type": "inlineCard",
                            "attrs": {"url": "https://example.org/card"},
                        },
                    ],
                }
            ],
        }
        self.assertEqual(plain(bare_link), "https://example.org/plain https://example.org/card")
        covers, deps = parse_remote_metadata(
            "- **Covers:** AC-01, AC-02\n\n## Dependencies\n\nNone\n", "F001-T02"
        )
        self.assertEqual(covers, ["AC-01", "AC-02"])
        self.assertEqual(deps, [])
        jira_repair = plain(
            adf(
                "## Details\n\n"
                "- **Covers:** AC-01\n\n"
                "## Dependencies\n\n"
                "None\n\n"
                "## References\n\n"
                "| Source | Focus | Purpose |\n"
                "| ------ | ----- | ------- |\n"
                f"| [Failed Run](https://example.org/runs/1) | Repair F001-T01 at {'a' * 40} | Fix |\n"
            )
        )
        self.assertEqual(parse_remote_metadata(jira_repair, "F001-T02"), (["AC-01"], []))
        jira_task = plain(
            adf(
                "## Details\n\n"
                "- **Covers:** AC-01\n\n"
                "## Dependencies\n\n"
                "- [F001-T01-01](https://example.atlassian.net/browse/AGX-9)\n\n"
                "## Notes\n\n"
                "- Preserve behavior verified by F001-T01-03.\n"
            )
        )
        self.assertEqual(
            parse_remote_metadata(jira_task, "F001-T01-02"), (["AC-01"], ["F001-T01-01"])
        )


class GithubTests(Case):
    def test_gh(self) -> None:
        github = GitHub(self.root, "example/demo")
        with patch(
            "helpers.github_adapter.run",
            return_value=b'[[{"number":1}],[{"number":2}]]',
        ) as call:
            self.assertEqual(len(github.api("issues", pages=True)), 2)
            self.assertIn("--paginate", call.call_args.args[1])
            self.assertIn("repos/example/demo/issues", call.call_args.args[1])
        with self.assertRaises(Invalid):
            GitHub(self.root, "other/demo")
        with self.assertRaises(Invalid):
            github.get("../bad")

    def test_status(self) -> None:
        gh = GitHub(self.root, "example/demo")
        issue: Record = {
            "title": "F001-T01: Demo",
            "id": 123,
            "number": 12,
            "html_url": "https://github.com/example/demo/issues/12",
            "url": "https://api.github.com/repos/example/demo/issues/12",
            "assignees": [{"login": "owner"}],
            "state": "open",
            "status": {"name": "Todo"},
        }
        with patch.object(gh, "api", return_value=issue):
            self.assertEqual(gh.get("12")["status"], "ready")
            for label, expected in (
                ("Backlog", "blocked"),
                ("In progress", "in-progress"),
                ("In review", "in-review"),
            ):
                issue["status"] = {"name": label}
                self.assertEqual(gh.get("12")["status"], expected)
            issue["status"] = "Done"
            with self.assertRaises(Invalid):
                gh.get("12")
            issue["status"] = "Draft"
            self.assertIsNone(gh.get("12")["status"])
            self.assertTrue(gh.get("12")["detailed"])
            issue.pop("status")
            self.assertIsNone(gh.get("12")["status"])
            self.assertFalse(gh.get("12")["detailed"])
            issue.update(state="closed", state_reason="duplicate")
            with self.assertRaises(Invalid):
                gh.get("12")
            issue.update(state="closed", state_reason="completed", status={"name": "Done"})
            self.assertEqual(gh.get("12")["status"], "done")
            issue.update(state_reason="not_planned")
            with self.assertRaises(Invalid):
                gh.get("12")
            issue.update(status="Not planned")
            self.assertEqual(gh.get("12")["status"], "canceled")
            issue.update(parent_issue_url="https://api.github.com/repos/other/demo/issues/11")
            with self.assertRaises(Invalid):
                gh.get("12")

    def test_partial_attachment(self) -> None:
        gh = GitHub(self.root, "example/demo")
        with (
            patch.object(gh, "check"),
            patch("helpers.github_adapter.prepare", return_value=None),
            patch.object(gh, "api", side_effect=[{}, {"number": 5}]) as api,
            patch.object(gh, "attach", side_effect=Unavailable("lost")),
        ):
            with self.assertRaisesRegex(Unavailable, "issue 5"):
                gh.create("F001-T01-02", "Child", "Goal", "dev", "1", fresh=True)
            self.assertEqual(api.call_count, 2)


def types() -> list[Record]:
    return [
        {"id": "1", "subtask": False, "name": "Task"},
        {"id": "2", "subtask": True, "name": "Subtask"},
    ]


def statuses() -> list[Record]:
    return [
        {
            "id": str(i),
            "statuses": [
                {
                    "id": str(i * 10 + j),
                    "name": label,
                    "statusCategory": {"key": CATEGORIES[j]},
                }
                for j, label in enumerate(LABELS)
            ],
        }
        for i in (1, 2)
    ]


class JiraTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = Mock(spec=Client)
        self.client.project = "AGX"
        self.client.site = "https://example.atlassian.net"
        self.api = Jira(self.client)
        self.api.mapping = resolve(types(), statuses())
        self.api.project = {"key": "AGX", "id": "20"}

    def test_mapping(self) -> None:
        self.assertEqual(len(self.api.mapping["ticket"]["statuses"]), 6)
        self.assertEqual(resolve(types(), statuses(), self.api.mapping), self.api.mapping)
        for i in range(2):
            for index in range(6):
                data = statuses()
                data[i]["statuses"].pop(index)
                with self.assertRaises(Invalid):
                    resolve(types(), data)
        data = statuses()
        data[0]["statuses"][1]["statusCategory"]["key"] = "done"
        with self.assertRaises(Invalid):
            resolve(types(), data)
        self.api.mapping["ticket"]["statuses"]["ready"] = "10"
        with self.assertRaises(Invalid):
            resolve(types(), statuses(), self.api.mapping)

    def test_safe_transport(self) -> None:
        with patch("helpers.jira_client.request") as send:
            for site in (
                "http://evil.atlassian.net",
                "https://evil.example",
                "https://invalid.atlassian.net/../",
                "https://user@evil.atlassian.net",
            ):
                with self.assertRaises(Invalid):
                    Client(Path.cwd(), site, "x", "AGX")
            send.assert_not_called()
        for code, expected, safe in [
            (401, 1, True),
            (403, 1, True),
            (302, 1, True),
            (429, 3, True),
            (503, 1, False),
        ]:
            with (
                patch("helpers.jira_client.build_opener") as opener,
                patch("helpers.jira_client.time.sleep"),
            ):
                headers = Message()
                headers["Retry-After"] = "1"
                fetch = opener.return_value.open
                fetch.side_effect = HTTPError(
                    "https://example.invalid",
                    code,
                    "hidden",
                    headers,
                    BytesIO(b"private"),
                )
                with self.assertRaisesRegex(Unavailable, f"^Jira HTTP {code}$"):
                    request("https://example.invalid", safe=safe)
                self.assertEqual(fetch.call_count, expected)
        with patch("helpers.jira_client.build_opener") as opener:
            opener.return_value.open.side_effect = TimeoutError()
            with self.assertRaises(Unavailable):
                request("https://example.invalid", "POST", safe=False)
            opener.return_value.open.assert_called_once()

    def test_pages(self) -> None:
        client = Client.__new__(Client)
        client.project = "AGX"
        with patch.object(client, "call") as call:
            call.side_effect = [
                {"comments": [{"id": "1"}], "startAt": 0, "total": 2},
                {"comments": [{"id": "2"}], "startAt": 1, "total": 2},
            ]
            self.assertEqual(len(client.pages("issue/AGX-1/comment", "comments")), 2)
            call.side_effect = [
                {"issues": [{}], "nextPageToken": "t"},
                {"issues": [{}], "isLast": True},
            ]
            self.assertEqual(len(client.search()), 2)
            call.side_effect = [{"issues": [], "nextPageToken": "t"}] * 2
            with self.assertRaises(Invalid):
                client.search()
            with self.assertRaises(Invalid):
                client.search("XYZ-2")
            call.side_effect = [{"comments": [], "total": 1}]
            with self.assertRaises(Invalid):
                client.pages("issue/AGX-1/comment", "comments")

    def test_denied(self) -> None:
        with (
            patch.object(
                self.api,
                "permissions",
                side_effect=[{"EDIT_ISSUES": True}, {"EDIT_ISSUES": False}],
            ),
            patch.object(self.api, "get", return_value={}),
        ):
            with self.assertRaisesRegex(Invalid, "permission"):
                self.api.edit("AGX-1", "Update")
            self.client.call.assert_not_called()
        with self.assertRaises(Invalid):
            self.api.get("OTHER-123")

    def test_transition(self) -> None:
        before = {"status": "ready", "type": "1", "key": "AGX-1"}
        after = {**before, "status": "blocked"}
        with (
            patch.object(self.api, "_allow"),
            patch.object(self.api, "get", side_effect=[before, after]),
            patch.object(
                self.api,
                "transitions",
                return_value=[{"id": "52", "destination": "10", "required": []}],
            ),
        ):
            self.assertEqual(self.api.transition("AGX-1", "blocked"), after)
            self.client.call.assert_called_once_with(
                "issue/AGX-1/transitions", "POST", {"transition": {"id": "52"}}
            )
        for actions in (
            [],
            [{"destination": "10", "required": ["reason"]}],
            [{"destination": "10"}] * 2,
        ):
            with (
                patch.object(self.api, "_allow"),
                patch.object(self.api, "get", return_value=before),
                patch.object(self.api, "transitions", return_value=actions),
                self.assertRaises(Invalid),
            ):
                self.api.transition("AGX-1", "blocked")

    def test_link(self) -> None:
        source = {"id": "20", "links": []}
        target = {"id": "21", "links": []}
        linked = {"links": [{"id": "5", "type": "3", "target": "21", "direction": "outwardIssue"}]}
        result = {"type": "3", "blocker": "AGX-1", "dependent": "AGX-2", "id": "5"}
        with (
            patch.object(self.api, "link_types", return_value=[{"id": "3", "name": "Blocks"}]),
            patch.object(self.api, "get", side_effect=[source, target, source, linked]),
            patch.object(self.api, "_allow"),
            patch.object(self.api, "get_link", return_value=result),
        ):
            self.client.call.return_value = {}
            self.assertEqual(self.api.link("AGX-1", "AGX-2"), result)
            self.client.call.assert_called_once()
