"""Exercise write/read-back paths without an account or network access."""

from unittest.mock import Mock, patch

from helpers.core import Invalid, Record, Unavailable
from helpers.github_adapter import GitHub
from helpers.jira_adapter import Jira, resolve
from helpers.jira_client import Client
from helpers.tracking import adf

from .support import Case
from .test_tracking import statuses, types


class AdapterTests(Case):
    def test_github_issue_roundtrip(self) -> None:
        adapter = GitHub(self.root, "example/demo")
        issue: Record = {
            "number": 3,
            "id": 35,
            "url": "https://api.github.com/repos/example/demo/issues/3",
            "html_url": "https://github.com/example/demo/issues/3",
            "title": "F001-T01: Author",
            "body": "Goal",
            "state": "open",
            "assignees": [{"login": "dev1"}, {"login": "dev2"}],
        }
        child = {
            **issue,
            "number": 4,
            "id": 47,
            "title": "F001-T01-01: Child",
            "url": "https://api.github.com/repos/example/demo/issues/4",
            "parent_issue_url": issue["url"],
        }

        def reply(
            path: str = "",
            method: str = "GET",
            data: Record | None = None,
            *,
            pages: bool = False,
        ) -> object:
            if not path:
                return {
                    "full_name": "example/demo",
                    "archived": False,
                    "has_issues": True,
                    "permissions": {"push": True},
                    "default_branch": "main",
                }
            if path.startswith("issues?"):
                self.assertTrue(pages)
                return []
            if path.startswith("assignees/"):
                return {}
            if path.endswith("/sub_issues"):
                return [child]
            if path.endswith("/4"):
                return child
            if method == "PATCH" and data:
                issue.update(data)
            return issue

        with patch.object(adapter, "api", side_effect=reply) as requests:
            created = adapter.create("F001-T01", "Author", "Goal", ["dev1", "dev2"], fresh=True)
            self.assertEqual(created["id"], 35)
            self.assertEqual(created["assignees"], ["dev1", "dev2"])
            self.assertEqual(adapter.attach("3", "4")["id"], 47)
            with self.assertRaises(Invalid):
                adapter.transition("3", "ready")
            self.assertEqual(adapter.transition("3", "done")["status"], "done")
            self.assertEqual(
                requests.call_args_list[-2].args,
                ("issues/3", "PATCH", {"state": "closed", "state_reason": "completed"}),
            )
            issue.update(state="open", state_reason="reopened", status="Todo")
            self.assertEqual(adapter.transition("3", status="blocked")["status"], "blocked")
            self.assertEqual(
                requests.call_args_list[-2].args,
                ("issues/3", "PATCH", {"status": "Backlog"}),
            )
            with self.assertRaises(Invalid):
                adapter.link("3", "3")
        with patch.object(adapter, "api", side_effect=[issue, [], [], {}, [issue]]) as api:
            self.assertEqual(adapter.link("3", "4")["id"], 35)
            self.assertEqual(
                api.call_args_list[3].args,
                ("issues/4/dependencies/blocked_by", "POST", {"issue_id": 35}),
            )
        comment = {"body": "Reviewed", "user": {"login": "dev"}, "id": 22}
        with (
            patch("helpers.github_adapter.run", return_value=b'{"login":"dev"}'),
            patch.object(adapter, "api", side_effect=[[], comment, [comment]]),
        ):
            self.assertEqual(adapter.comment("3", "Reviewed")["id"], "22")

    def test_jira_fields_and_readback(self) -> None:
        client = Mock(spec=Client)
        client.project = "AGX"
        client.site = "https://example.atlassian.net"
        actor = {"active": True, "accountId": "dev", "displayName": "Dev User"}
        fields: Record = {
            "summary": "F001-T01: Report",
            "project": {"id": "20"},
            "issuetype": {"id": "1"},
            "status": {"id": "11", "statusCategory": {"key": "new"}},
            "assignee": actor,
            "description": adf("Goal"),
            "issuelinks": [],
        }
        issue = {"key": "AGX-1", "id": "100", "fields": fields}
        unmapped = {
            "key": "AGX-9",
            "id": "109",
            "fields": {**fields, "issuetype": {"id": "999"}, "summary": "Other"},
        }
        comment = {"id": "200", "author": actor, "body": adf("Evidence")}

        def reply(
            path: str, method: str = "GET", body: Record | None = None, **params: object
        ) -> object:
            if path == "myself":
                return actor
            if path == "project/AGX":
                return {"id": "20", "key": "AGX"}
            if path == "project/AGX/statuses":
                return statuses()
            if path == "mypermissions":
                return {
                    "permissions": {
                        k: {"havePermission": True} for k in str(params["permissions"]).split(",")
                    }
                }
            if path == "user/assignable/search":
                return [actor]
            if path.endswith("/editmeta"):
                return {
                    "fields": {
                        "description": {"operations": ["set"]},
                        "summary": {"operations": ["set"]},
                    }
                }
            if path == "issue" and method == "POST" and body:
                self.assertEqual(body["fields"]["assignee"], {"accountId": "dev"})
                self.assertEqual(body["fields"]["reporter"], {"accountId": "dev"})
                return issue
            if path.endswith("/assignee") and body:
                fields["assignee"] = actor if body["accountId"] else None
                return {}
            if "/comment" in path:
                return comment
            if path.endswith("/transitions"):
                return {"transitions": [{"id": "42", "to": {"id": "12"}}]}
            if path == "issue/AGX-1":
                if method == "PUT" and body:
                    fields.update(body["fields"])
                return issue
            raise AssertionError(path)

        def pages(path: str, name: str) -> list[Record]:
            if name == "issueTypes":
                return types()
            if name == "fields":
                return [{"fieldId": "reporter", "required": True}]
            if name == "values":
                return [
                    {
                        "id": "123",
                        "created": "date",
                        "items": [{"field": "status", "from": "11", "to": "12"}],
                    }
                ]
            return []

        client.call.side_effect = reply
        client.pages.side_effect = pages
        client.search.return_value = []
        api = Jira(client)
        self.assertEqual(api.mapping, resolve(types(), statuses()))
        self.assertEqual(
            api.create("F001-T01", "Report", "Goal", "dev", fresh=True)["status"],
            "ready",
        )
        self.assertEqual(
            api.assignees(query="Dev"),
            [{"accountId": "dev", "displayName": "Dev User"}],
        )
        self.assertEqual(api.assign("AGX-1", "dev")["assignee"], "dev")
        self.assertIsNone(api.assign("AGX-1", None)["assignee"])
        self.assertEqual(api.assign("AGX-1", "dev")["assignee"], "dev")
        self.assertEqual(api.edit("AGX-1", "New")["description"], "New")
        self.assertEqual(api.edit("AGX-1", title="Renamed")["title"], "F001-T01: Renamed")
        with self.assertRaises(Invalid):
            api.edit("AGX-1")
        self.assertEqual(api.comment("AGX-1", "Evidence")["id"], "200")
        self.assertEqual(api.get_comment("AGX-1", "200")["body"], "Evidence")
        self.assertEqual(api.history("AGX-1")[0]["changes"][0]["to"], "12")
        self.assertEqual(api.transitions("AGX-1")[0]["destination"], "12")
        client.search.return_value = [issue, unmapped]
        self.assertEqual(api.search("F001-T01")[0]["key"], "AGX-1")
        self.assertEqual(len(api.list_issues()), 1)
        self.assertEqual(len(api.list_issues(feature="F001", status="ready")), 1)
        self.assertEqual(len(api.list_issues(feature="F002")), 0)
        with self.assertRaises(Invalid):
            api.list_issues(status="READY")
        with self.assertRaises(Unavailable):
            api.children("AGX-1")
        fields["project"]["id"] = "99"
        with self.assertRaises(Invalid):
            api.get("AGX-1")

    def test_jira_link_endpoints(self) -> None:
        client = Mock(spec=Client)
        client.project = "AGX"
        link = {
            "id": "123",
            "type": {"id": "4"},
            "inwardIssue": {"key": "AGX-1"},
            "outwardIssue": {"key": "AGX-2"},
        }
        link_types = {
            "issueLinkTypes": [
                {
                    "name": "Blocks",
                    "id": "4",
                    "inward": "is blocked by",
                    "outward": "blocks",
                }
            ]
        }
        api = Jira(client)
        with (
            patch.object(api, "get", return_value={"links": []}),
            patch.object(api, "_allow"),
        ):
            client.call.side_effect = [link, link_types]
            with self.assertRaises(Unavailable):
                api.unlink("123", "AGX-2", "AGX-1")
            client.call.side_effect = [link, link_types, {}]
            self.assertEqual(api.unlink("123", "AGX-1", "AGX-2")["id"], "123")
            client.call.assert_called_with("issueLink/123", "DELETE")

    def test_jira_response_boundaries(self) -> None:
        site = "https://example.atlassian.net"
        cloud = "01234567-0123-0123-0123-012345678901"
        with (
            patch("helpers.jira_client.credentials") as source,
            patch("helpers.jira_client.request") as transport,
        ):
            transport.return_value = {"cloudId": "different"}
            with self.assertRaises(Invalid):
                Client(self.root, site, cloud, "AGX")
            source.assert_not_called()
            transport.return_value = {"cloudId": cloud}
            source.return_value.read_bytes.return_value = (
                b'email: "fixture@example.invalid"\napi-token: "test-only"'
            )
            client = Client(self.root, site, cloud, "AGX")
            for bad in (
                "https://example.invalid",
                "../admin",
                "//other",
                "issue/../users",
                "issue?redirect",
            ):
                with self.assertRaises(Invalid):
                    client.call(bad)
            client.call("myself")
            transport.return_value = {
                "emailAddress": "omitted",
                "data": ["test-only", "fixture@example.invalid"],
            }
            self.assertEqual(client.call("myself"), {"data": ["[redacted]", "[redacted]"]})
            self.assertEqual(
                transport.call_args.args[0],
                f"https://api.atlassian.com/ex/jira/{cloud}/rest/api/3/myself",
            )
