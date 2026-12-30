"""Apply work item rules to the GitHub repository identified by the worktree's origin."""

from pathlib import Path
from typing import Any

from .core import (
    ITEM,
    STATUSES,
    TERMINAL_STATUSES,
    Record,
    Unavailable,
    decode,
    git,
    match,
    one,
    project,
    require,
    rows,
    run,
)
from .tracking import confirm, content, identity, prepare

LABELS: dict[str, str] = dict(
    zip(
        STATUSES,
        ("Backlog", "Todo", "In progress", "In review", "Done", "Not planned"),
        strict=True,
    )
)


def _owners(assignee: str | list[str]) -> list[str]:
    values = [assignee] if isinstance(assignee, str) else list(assignee)
    result = [match(r"[\w-]+", v, "login") for v in values]
    require(
        bool(result) and len(result) == len(set(result)),
        "Missing or duplicate assignee",
    )
    return result


class GitHub:
    def __init__(self, root: Path, repository: str):
        self.root = project(root)
        self.repo = match(r"[\w-]+/[\w.-]+", repository, "repository")
        url = git(root, "remote", "get-url", "origin").removesuffix(".git")
        require(
            url
            in {
                f"https://github.com/{repository}",
                f"git@github.com:{repository}",
                f"ssh://git@github.com/{repository}",
            },
            "Repository mismatch",
        )

    def api(
        self,
        path: str = "",
        method: str = "GET",
        data: Record | None = None,
        *,
        pages: bool = False,
    ) -> Any:
        endpoint = f"repos/{self.repo}" + ("/" + path if path else "")
        args = ["gh", "api", "--hostname", "github.com", "-X", method, endpoint]
        if pages:
            args.extend(["--paginate", "--slurp"])
        if data is not None:
            args.extend(["--input", "-"])
        output = run(self.root, args, data)
        result = decode(output) if output.strip() else {}
        if pages:
            return [v for page in result for v in rows(page)]
        return result

    def check(self, *, writes: bool = False) -> Record:
        repo = self.api()
        require(
            repo["full_name"] == self.repo and not repo["archived"],
            "Wrong or archived repository",
        )
        if writes:
            require(
                repo["has_issues"] and repo["permissions"].get("push"),
                "No issue write permission",
            )
        return {
            "repository": self.repo,
            "branch": repo["default_branch"],
            "issues": repo["has_issues"],
        }

    def _path(self, key: str) -> str:
        return "issues/" + match(r"[1-9][0-9]*", key, "issue number")

    def _read(self, issue: Record) -> Record:
        key = str(issue["number"])
        require(
            issue["url"] == f"https://api.github.com/repos/{self.repo}/issues/{key}"
            and "pull_request" not in issue,
            "Issue outside repository",
        )
        names = [v["login"] for v in issue["assignees"]]
        parent = issue.get("parent_issue_url")
        if parent:
            prefix = f"https://api.github.com/repos/{self.repo}/issues/"
            require(parent.startswith(prefix), "Foreign parent")
            parent = match(r"[1-9][0-9]*", parent[len(prefix) :], "parent number")
        label = issue.get("status")
        if isinstance(label, dict):
            label = label["name"]
        mapped = next((s for s, v in LABELS.items() if v == label), None)
        if issue["state"] == "closed":
            status = {"completed": "done", "not_planned": "canceled"}.get(issue["state_reason"])
            require(status and (not label or mapped == status), "Unverified closure")
        else:
            require(
                issue["state"] == "open" and mapped not in TERMINAL_STATUSES,
                "Conflicting issue status",
            )
            status = mapped
        return {
            "key": key,
            "id": issue["id"],
            "title": issue["title"],
            "item": identity(issue["title"]),
            "url": issue["html_url"],
            "description": issue.get("body") or "",
            "parent": parent,
            "status": status,
            "assignee": names[0] if len(names) == 1 else None,
            "assignees": names,
            "detailed": label is not None,
        }

    def get(self, key: str) -> Record:
        return confirm(self._read(self.api(self._path(key))), key=key)

    def children(self, key: str) -> list[Record]:
        result = rows(self.api(self._path(key) + "/sub_issues", pages=True))
        return [confirm(self._read(v), parent=key) for v in result]

    def search(self, item: str) -> list[Record]:
        match(ITEM, item, "item")
        issues = rows(self.api("issues?state=all&per_page=100", pages=True))
        return [
            self._read(v)
            for v in issues
            if "pull_request" not in v and identity(v["title"]) == item
        ]

    def create(
        self,
        item: str,
        title: str,
        description: str,
        assignee: str | list[str],
        parent: str | None = None,
        *,
        fresh: bool = False,
    ) -> Record:
        self.check(writes=True)
        owners = _owners(assignee)
        previous = prepare(self, item, parent, owners, create=fresh)
        summary = f"{item}: {content(title)}"
        body = content(description)
        if previous:
            return confirm(previous, title=summary, description=body)
        for login in owners:
            self.api("assignees/" + login)
        created = self.api("issues", "POST", {"title": summary, "body": body, "assignees": owners})
        key = match(r"[1-9][0-9]*", str(created["number"]), "issue number")
        try:
            if parent:
                self.attach(parent, key)
            fetched = self.get(key)
            confirm(
                fetched,
                item=item,
                parent=parent,
                title=summary,
                description=body,
            )
            if set(fetched["assignees"]) != set(owners):
                raise Unavailable(f"Read-back mismatch on {key}. Reconcile before retry")
            return fetched
        except (ValueError, RuntimeError, KeyError) as exc:
            raise Unavailable(f"Reconcile created issue {key}") from exc

    def attach(self, parent: str, child: str) -> Record:
        owner = self.get(parent)
        task = self.get(child)
        require(
            owner["assignees"]
            and set(task["assignees"]) == set(owner["assignees"])
            and task["item"].rsplit("-", 1)[0] == owner["item"],
            "Wrong parent or owner",
        )
        if not task["parent"]:
            self.api(self._path(parent) + "/sub_issues", "POST", {"sub_issue_id": task["id"]})
        return one([v for v in self.children(parent) if v["key"] == child], "child")

    def blockers(self, key: str) -> list[Record]:
        return [
            self._read(v)
            for v in self.api(self._path(key) + "/dependencies/blocked_by", pages=True)
        ]

    def prerequisites(self, issue: Record) -> set[str]:
        return {v["key"] for v in self.blockers(issue["key"])}

    def link(self, blocker: str, dependent: str) -> Record:
        require(blocker != dependent, "Self-link")
        source = self.get(blocker)
        require(
            all(v["key"] != dependent for v in self.blockers(blocker)),
            "Reversed dependency",
        )
        if not any(v["key"] == blocker for v in self.blockers(dependent)):
            self.api(
                self._path(dependent) + "/dependencies/blocked_by",
                "POST",
                {"issue_id": source["id"]},
            )
        return one(
            [v for v in self.blockers(dependent) if v["id"] == source["id"]],
            "blocking issue",
        )

    def transition(self, key: str, status: str) -> Record:
        current = self.get(key)
        require(status in STATUSES, "Unknown status")
        if current["status"] == status:
            return current
        require(current["status"] not in TERMINAL_STATUSES, "Terminal issue")
        if current["detailed"]:
            data = {"status": LABELS[status]}
        else:
            require(status in TERMINAL_STATUSES, "Use evidence for open issues")
            data = {
                "state": "closed",
                "state_reason": "completed" if status == "done" else "not_planned",
            }
        self.api(self._path(key), "PATCH", data)
        return confirm(self.get(key), status=status)

    def comments(self, key: str) -> list[Record]:
        return [
            {"id": str(v["id"]), "author": v["user"]["login"], "body": v["body"]}
            for v in self.api(self._path(key) + "/comments", pages=True)
        ]

    def comment(self, key: str, text: str) -> Record:
        body = content(text)
        author = decode(run(self.root, ["gh", "api", "--hostname", "github.com", "user"]))["login"]

        def matches() -> list[Record]:
            return [v for v in self.comments(key) if v["body"] == body and v["author"] == author]

        if not matches():
            self.api(self._path(key) + "/comments", "POST", {"body": body})
        return one(matches(), "comment")
