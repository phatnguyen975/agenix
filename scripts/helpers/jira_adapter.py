"""Apply work item rules to Jira Cloud operations in one verified project."""

from functools import cached_property

from .core import (
    FEATURE,
    ITEM,
    STATUSES,
    TERMINAL_STATUSES,
    Record,
    Unavailable,
    choice,
    match,
    one,
    require,
    rows,
)
from .jira_client import FIELDS, Client
from .tracking import adf, confirm, content, identity, plain, prepare

LABELS = ("Blocked", "To Do", "In Progress", "In Review", "Done", "Canceled")
CATEGORIES = ("new", "new", "indeterminate", "indeterminate", "done", "done")
PERMISSIONS = (
    "BROWSE_PROJECTS",
    "CREATE_ISSUES",
    "EDIT_ISSUES",
    "ASSIGN_ISSUES",
    "LINK_ISSUES",
    "TRANSITION_ISSUES",
    "ADD_COMMENTS",
)


def resolve(types: list[Record], statuses: list[Record], pins: Record | None = None) -> Record:
    result: Record = {}
    for role, name in (("ticket", "Task"), ("task", "Subtask")):
        pin = pins[role] if pins is not None else None
        choices = [v for v in types if (v["id"] == pin["id"] if pin else v["name"] == name)]
        kind = one(choices, role)
        require(
            kind["subtask"] is (role == "task")
            and kind.get("hierarchyLevel", -1 if role == "task" else 0)
            == (-1 if role == "task" else 0),
            "Wrong Jira hierarchy",
        )
        group = one([v for v in statuses if v["id"] == kind["id"]], role)
        mapped: dict[str, str] = {}
        for status, label, category in zip(STATUSES, LABELS, CATEGORIES, strict=True):
            target = one(
                [
                    s
                    for s in group["statuses"]
                    if (s["id"] == pin["statuses"][status] if pin else s["name"] == label)
                ],
                status,
            )
            require(
                target["statusCategory"]["key"] == category,
                "Unexpected status category",
            )
            mapped[status] = match(r"\d+", target["id"], "status ID")
        require(len(set(mapped.values())) == 6, "Statuses must be distinct")
        result[role] = {"id": kind["id"], "statuses": mapped}
    return result


class Jira:
    def __init__(self, client: Client, pins: Record | None = None):
        self.client = client
        self.key = client.project
        self.pins = pins

    def identity(self) -> str:
        actor = self.client.call("myself")
        require(actor.get("active"), "Inactive Jira account")
        return match(r"[\w:-]+", actor["accountId"], "account ID")

    @cached_property
    def project(self) -> Record:
        data = self.client.call(f"project/{self.key}")
        require(data["key"] == self.key, "Wrong project")
        return {"key": self.key, "id": match(r"\d+", data["id"], "project ID")}

    def work_types(self) -> list[Record]:
        return self.client.pages(f"issue/createmeta/{self.key}/issuetypes", "issueTypes")

    def fields(self, role: str) -> list[Record]:
        key = self.mapping[role]["id"]
        return self.client.pages(f"issue/createmeta/{self.key}/issuetypes/{key}", "fields")

    def statuses(self) -> list[Record]:
        return rows(self.client.call(f"project/{self.key}/statuses"))

    @cached_property
    def mapping(self) -> Record:
        return resolve(self.work_types(), self.statuses(), self.pins)

    def _key(self, key: str) -> str:
        return match(self.key + r"-[1-9][0-9]*", key, "issue key")

    def permissions(self, key: str | None = None) -> dict[str, bool]:
        scope: Record = {"issueKey": self._key(key)} if key else {"projectKey": self.key}
        response = self.client.call("mypermissions", permissions=",".join(PERMISSIONS), **scope)[
            "permissions"
        ]
        return {p: response[p]["havePermission"] is True for p in PERMISSIONS}

    @cached_property
    def _project_permissions(self) -> dict[str, bool]:
        return self.permissions()

    def _allow(self, action: str, key: str | None = None) -> None:
        require(
            self._project_permissions[action] and (not key or self.permissions(key)[action]),
            "Jira permission denied",
        )

    def _read(self, issue: Record) -> Record:
        f = issue["fields"]
        key = self._key(issue["key"])
        require(f["project"]["id"] == self.project["id"], "Cross-project issue")
        role = one(
            [v for v in self.mapping.values() if v["id"] == f["issuetype"]["id"]],
            "work type",
        )
        native_status = f["status"]
        status = one(
            [{"name": k} for k, v in role["statuses"].items() if v == native_status["id"]],
            "status",
        )["name"]
        require(
            CATEGORIES[STATUSES.index(status)] == native_status["statusCategory"]["key"],
            "Invalid category",
        )
        parent = (f.get("parent") or {}).get("key")
        if parent:
            self._key(parent)
        if role == self.mapping["task"]:
            require(parent, "Missing Jira parent")
        links = []
        for link in f.get("issuelinks", []):
            direction = "outwardIssue" if "outwardIssue" in link else "inwardIssue"
            target = link[direction]
            links.append(
                {
                    "id": link["id"],
                    "type": link["type"]["id"],
                    "direction": direction,
                    "key": self._key(target["key"]),
                    "target": target["id"],
                }
            )
        return {
            "key": key,
            "id": issue["id"],
            "item": identity(f["summary"]),
            "title": f["summary"],
            "parent": parent if role == self.mapping["task"] else None,
            "assignee": (f.get("assignee") or {}).get("accountId"),
            "status": status,
            "links": links,
            "description": plain(f.get("description")),
            "type": f["issuetype"]["id"],
            "url": self.client.site + "/browse/" + key,
        }

    def get(self, key: str) -> Record:
        return confirm(
            self._read(self.client.call("issue/" + self._key(key), fields=FIELDS)),
            key=key,
        )

    def list_issues(self, feature: str | None = None, status: str | None = None) -> list[Record]:
        if feature is not None:
            match(FEATURE, feature, "feature ID")
        if status is not None:
            choice(status, STATUSES, "status")
        mapped_types = {v["id"] for v in self.mapping.values()}
        results: list[Record] = []
        for raw in self.client.search():
            if raw.get("fields", {}).get("issuetype", {}).get("id") not in mapped_types:
                continue
            item = self._read(raw)
            if feature and not item["item"].startswith(feature + "-"):
                continue
            if status and item["status"] != status:
                continue
            results.append(
                {
                    "key": item["key"],
                    "id": item["id"],
                    "item": item["item"],
                    "title": item["title"],
                    "parent": item["parent"],
                    "assignee": item["assignee"],
                    "status": item["status"],
                    "type": item["type"],
                    "url": item["url"],
                }
            )
        return results

    def search(self, item: str) -> list[Record]:
        match(ITEM, item, "item")
        return [
            self._read(v) for v in self.client.search() if identity(v["fields"]["summary"]) == item
        ]

    def children(self, key: str) -> list[Record]:
        return [confirm(self._read(v), parent=key) for v in self.client.search(self._key(key))]

    def assignees(self, account: str | None = None, query: str | None = None) -> list[Record]:
        params: Record = {"project": self.key}
        if account is not None:
            match(r"[\w:-]+", account, "account ID")
            params["accountId"] = account
        if query is not None:
            require(isinstance(query, str) and query.strip(), "Invalid assignee query")
            params["query"] = query.strip()
        users = rows(self.client.call("user/assignable/search", **params))
        return [
            {"accountId": u["accountId"], "displayName": str(u.get("displayName", ""))}
            for u in users
            if u.get("active") and (account is None or u["accountId"] == account)
        ]

    def assign(self, key: str, account: str | None = None) -> Record:
        self.get(key)
        self._allow("ASSIGN_ISSUES", key)
        if account is not None:
            require(self.assignees(account), "Assignee unavailable")
        self.client.call(f"issue/{key}/assignee", "PUT", {"accountId": account})
        return confirm(self.get(key), assignee=account)

    def create(
        self,
        item: str,
        title: str,
        description: str,
        assignee: str,
        parent: str | None = None,
        *,
        fresh: bool = False,
    ) -> Record:
        previous = prepare(self, item, parent, assignee, create=fresh)
        summary = f"{item}: {content(title)}"
        if previous:
            return confirm(previous, title=summary, description=plain(adf(description)))
        role = "task" if parent else "ticket"
        self._allow("CREATE_ISSUES")
        self._allow("ASSIGN_ISSUES")
        require(self.assignees(assignee), "Assignee unavailable")
        fields: Record = {
            "summary": summary,
            "description": adf(description),
            "project": {"id": self.project["id"]},
            "issuetype": {"id": self.mapping[role]["id"]},
            "assignee": {"accountId": assignee},
        }
        if parent:
            owner = confirm(self.get(parent), assignee=assignee)
            fields["parent"] = {"id": owner["id"]}
        for f in self.fields(role):
            if f["fieldId"] == "reporter" and f["required"] and not f.get("hasDefaultValue"):
                fields["reporter"] = {"accountId": self.identity()}
            require(
                not f["required"] or f.get("hasDefaultValue") or f["fieldId"] in fields,
                "Missing required Jira field",
            )
        new = self.client.call("issue", "POST", {"fields": fields})
        key = self._key(new["key"])
        try:
            return confirm(
                self.get(key),
                id=new["id"],
                item=item,
                title=summary,
                parent=parent,
                assignee=assignee,
                type=self.mapping[role]["id"],
                description=plain(fields["description"]),
            )
        except (ValueError, RuntimeError, KeyError) as exc:
            raise Unavailable(f"Reconcile created issue {key}") from exc

    def edit(self, key: str, description: str | None = None, title: str | None = None) -> Record:
        require(description is not None or title is not None, "Provide description or title")
        current = self.get(key)
        self._allow("EDIT_ISSUES", key)
        meta = self.client.call(f"issue/{key}/editmeta")["fields"]
        update: Record = {}
        expected: Record = {}
        if description is not None:
            require(
                "set" in meta.get("description", {}).get("operations", []),
                "Description is read-only",
            )
            doc = adf(description)
            update["description"] = doc
            expected["description"] = plain(doc)
        if title is not None:
            require(current["item"], "Issue missing Agenix ID")
            require(
                "set" in meta.get("summary", {}).get("operations", []),
                "Summary is read-only",
            )
            summary = f"{current['item']}: {content(title)}"
            update["summary"] = summary
            expected["title"] = summary
        self.client.call(f"issue/{key}", "PUT", {"fields": update})
        return confirm(self.get(key), **expected)

    def transitions(self, key: str) -> list[Record]:
        result = self.client.call(
            f"issue/{self._key(key)}/transitions", expand="transitions.fields"
        )
        return [
            {
                "id": t["id"],
                "destination": t["to"]["id"],
                "required": [
                    k
                    for k, v in t.get("fields", {}).items()
                    if v["required"] and not v.get("hasDefaultValue")
                ],
            }
            for t in result["transitions"]
        ]

    def transition(self, key: str, status: str) -> Record:
        item = self.get(key)
        require(status in STATUSES, "Unknown status")
        if item["status"] == status:
            return item
        require(item["status"] not in TERMINAL_STATUSES, "Terminal issue")
        self._allow("TRANSITION_ISSUES", key)
        role = one([v for v in self.mapping.values() if v["id"] == item["type"]], "work type")
        action = one(
            [t for t in self.transitions(key) if t["destination"] == role["statuses"][status]],
            "transition",
        )
        require(not action["required"], "Missing transition fields")
        self.client.call(f"issue/{key}/transitions", "POST", {"transition": {"id": action["id"]}})
        return confirm(self.get(key), status=status)

    def link_types(self) -> list[Record]:
        return [
            {
                "id": v["id"],
                "name": v["name"],
                "inward": v["inward"],
                "outward": v["outward"],
            }
            for v in rows(self.client.call("issueLinkType")["issueLinkTypes"])
        ]

    def get_link(self, link_id: str) -> Record:
        link = self.client.call("issueLink/" + match(r"\d+", link_id, "link ID"))
        require(link["id"] == link_id, "Link ID mismatch")
        return {
            "id": link_id,
            "type": link["type"]["id"],
            "blocker": self._key(link["inwardIssue"]["key"]),
            "dependent": self._key(link["outwardIssue"]["key"]),
        }

    def prerequisites(self, issue: Record) -> set[str]:
        if not issue["links"]:
            return set()
        kind = one([t for t in self.link_types() if t["name"] == "Blocks"], "blocking type")
        return {
            v["key"]
            for v in issue["links"]
            if v["type"] == kind["id"] and v["direction"] == "inwardIssue"
        }

    def link(self, blocker: str, dependent: str) -> Record:
        require(blocker != dependent, "Self-link")
        kind = one([t for t in self.link_types() if t["name"] == "Blocks"], "blocking type")
        left = self.get(blocker)
        right = self.get(dependent)
        self._allow("LINK_ISSUES", blocker)
        self._allow("LINK_ISSUES", dependent)

        def links() -> list[Record]:
            return [
                v
                for v in self.get(blocker)["links"]
                if v["type"] == kind["id"] and v["target"] == right["id"]
            ]

        if not links():
            self.client.call(
                "issueLink",
                "POST",
                {
                    "type": {"id": kind["id"]},
                    "inwardIssue": {"id": left["id"]},
                    "outwardIssue": {"id": right["id"]},
                },
            )
        link = one(links(), "blocking link")
        require(link["direction"] == "outwardIssue", "Reversed blocking link")
        return confirm(
            self.get_link(link["id"]),
            type=kind["id"],
            blocker=blocker,
            dependent=dependent,
        )

    def unlink(self, link_id: str, blocker: str, dependent: str) -> Record:
        info = self.get_link(link_id)
        kind = one([t for t in self.link_types() if t["name"] == "Blocks"], "blocking type")
        confirm(info, blocker=blocker, dependent=dependent, type=kind["id"])
        for key in (blocker, dependent):
            self._allow("LINK_ISSUES", key)
        self.client.call(f"issueLink/{link_id}", "DELETE")
        require(
            all(v["id"] != link_id for v in self.get(blocker)["links"]),
            "Link still present",
        )
        return info

    @staticmethod
    def _comment(data: Record) -> Record:
        return {
            "id": data["id"],
            "author": data["author"]["accountId"],
            "body": plain(data["body"]),
        }

    def comments(self, key: str) -> list[Record]:
        return [
            self._comment(c)
            for c in self.client.pages(f"issue/{self._key(key)}/comment", "comments")
        ]

    def get_comment(self, key: str, comment_id: str) -> Record:
        match(r"\d+", comment_id, "comment ID")
        return confirm(
            self._comment(self.client.call(f"issue/{self._key(key)}/comment/{comment_id}")),
            id=comment_id,
        )

    def comment(self, key: str, text: str) -> Record:
        self.get(key)
        self._allow("ADD_COMMENTS", key)
        doc = adf(text)
        author = self.identity()
        existing = [
            v for v in self.comments(key) if v["author"] == author and v["body"] == plain(doc)
        ]
        if existing:
            return one(existing, "comment")
        result = self.client.call(f"issue/{key}/comment", "POST", {"body": doc})
        return confirm(self.get_comment(key, result["id"]), author=author, body=plain(doc))

    def history(self, key: str) -> list[Record]:
        return [
            {
                "id": v["id"],
                "created": v["created"],
                "changes": [
                    {"field": f["field"], "from": f.get("from"), "to": f.get("to")}
                    for f in v["items"]
                    if f["field"] in {"status", "assignee", "parent"}
                ],
            }
            for v in self.client.pages(f"issue/{self._key(key)}/changelog", "values")
        ]
