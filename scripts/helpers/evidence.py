"""Read-only assessment. Never promote a declaration or a missing check to proof."""

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Protocol
from urllib.parse import quote

from .core import (
    FEATURE,
    SHA,
    TASK,
    TICKET,
    Invalid,
    Record,
    Unavailable,
    git,
    mapping,
    match,
    one,
    require,
    rows,
)
from .github_adapter import GitHub
from .records import (
    ENVIRONMENT,
    SETTINGS,
    Records,
    check_cancellation,
    coverage,
    entries,
    graph,
    references,
    repair_reference,
    strings,
    validate_item,
)
from .tracking import Tracker, confirm, parse_remote_metadata, verify_dependencies
from .yaml_io import load


class _GitHubReader(Protocol):
    root: Path
    repo: str

    def api(self, path: str = "") -> Any: ...
    def check(self) -> Record: ...
    def comments(self, key: str) -> list[Record]: ...


class _CachedGitHub:
    """Per-assessment read-only cache for repeated GitHub GET calls."""

    def __init__(self, inner: _GitHubReader) -> None:
        self._inner = inner
        self.root = inner.root
        self.repo = inner.repo
        self._api: dict[str, Any] = {}
        self._comments: dict[str, list[Record]] = {}
        self._check: Record | None = None

    def api(self, path: str = "") -> Any:
        if path not in self._api:
            self._api[path] = self._inner.api(path)
        return self._api[path]

    def comments(self, key: str) -> list[Record]:
        if key not in self._comments:
            self._comments[key] = self._inner.comments(key)
        return self._comments[key]

    def check(self) -> Record:
        if self._check is None:
            self._check = self._inner.check()
        return self._check


def _detail(prefix: str, report: Record) -> str:
    reasons = "; ".join(str(b) for b in report.get("blockers", []))
    return f"{prefix}: {reasons}" if reasons else prefix


def verify_jobs(
    github: _GitHubReader, revision: str, names: list[str], *, conclusion: str = "success"
) -> None:
    if not names:
        return
    found: list[Record] = []
    for page in range(1, 101):
        response = github.api(
            f"commits/{revision}/check-runs?filter=latest&per_page=100&page={page}"
        )
        batch = rows(response["check_runs"])
        found.extend(batch)
        if len(found) == response["total_count"]:
            break
        require(batch, "Incomplete CI pagination")
    else:
        raise Unavailable("Too many check runs")
    for name in names:
        check = one([v for v in found if v["name"] == name], "required check")
        require(
            check.get("head_sha") == revision
            and check.get("status") == "completed"
            and check.get("conclusion") == conclusion,
            f"Expected {conclusion} for {name} at {revision}",
        )


def ancestor(root: Path, older: str, newer: str) -> None:
    require(
        git(root, "merge-base", older, newer) == older,
        "Revision outside expected history",
    )


def merged_record(root: Path, item: Record, revision: str) -> None:
    key = item["id"]
    folder = "docs/features/" + key.split("-")[0]
    if re.fullmatch(TICKET, key) and "key" in item:
        plan = load(git(root, "show", f"{revision}:{folder}/feature.yaml").encode())
        stored = entries(plan, "tickets")[key]
        require(
            stored.get("id") == item["id"]
            and stored.get("key") == item["key"]
            and stored.get("url") == item["url"],
            "Merged mapping changed",
        )
    else:
        path = "feature.yaml" if re.fullmatch(FEATURE, key) else f"tickets/{key}.yaml"
        stored = load(git(root, "show", f"{revision}:{folder}/{path}").encode())
        require(
            stored == item and stored.get("status") == "done",
            "Merged record differs from the selected item",
        )


def task_checks(github: _GitHubReader, item: Record, head: str, commit: str | None) -> str:
    verification = mapping(item.get("verification"), "task verification")
    method = str(verification.get("method", ""))
    operations = strings(verification.get("checks"), "task checks", empty=method == "manual")
    if not operations:
        return method
    if commit is None:
        raise Invalid("Missing implementation revision")
    environment = load(git(github.root, "show", f"{head}:{ENVIRONMENT}").encode())
    configured = entries(environment, "operations")
    required: set[str] = set()
    for operation in operations:
        require(operation in configured, f"Unknown verification check {operation}")
        definition = configured[operation]
        if "ci-jobs" in definition:
            required.update(strings(definition["ci-jobs"], "operation ci-jobs"))
            continue
        results = [r for r in rows(item.get("results"), "local results") if r["check"] == operation]
        require(
            results
            and results[-1]["verdict"] == "pass"
            and results[-1]["revision"]
            in (commit, head, git(github.root, "rev-parse", commit + "^{tree}")),
            "Missing or stale local result",
        )
    verify_jobs(github, head, sorted(required))
    return method


def native_repair(description: str) -> tuple[str, str] | None:
    """Read the references table from GitHub Markdown or Jira plain text."""
    refs = []
    for row in description.splitlines():
        cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
        if len(cells) == 3 and cells[1].startswith("Repair "):
            source = cells[0]
            linked = re.fullmatch(r"\[[^\]]+\]\((https://[^)\s]+)\)", source)
            refs.append({"source": linked.group(1) if linked else source, "focus": cells[1]})
    return repair_reference({"references": refs})


def verify_delivery(github: _GitHubReader, merge: str, proof: Record, repaired: str | None) -> str:
    post = strings(proof.get("post-checks"), "merged checks")
    if repaired:
        link = mapping(proof["repair"], "repair")
        require(merge == link["revision"] and repaired != merge, "Wrong repair revision")
        ancestor(github.root, merge, repaired)
        if "failed-jobs" in link:
            failed = strings(link["failed-jobs"], "failed jobs")
            require(set(failed) <= set(post), "Failure outside required checks")
            verify_jobs(github, merge, failed, conclusion="failure")
        else:
            verify_jobs(github, merge, post)
    verify_jobs(github, repaired or merge, post)
    return repaired or merge


def publication(
    github: _GitHubReader, item: Record, proof: Record, repaired: str | None = None
) -> str:
    key = item["id"]
    head = match(SHA, proof.get("head"), "reviewed head")
    task = bool(re.fullmatch(TASK, key))
    method = ""
    if task:
        if not proof.get("pr"):
            require(head == git(github.root, "rev-parse", "HEAD"), "Stale task candidate")
        verification = mapping(item.get("verification"), "task verification")
        method = str(verification.get("method", ""))
        checks = strings(verification.get("checks"), "task checks", empty=method == "manual")
        implementation: str | None = None
        if proof.get("commit") is not None or method != "manual" or checks:
            implementation = match(SHA, proof.get("commit"), "implementation revision")
            ancestor(github.root, implementation, head)
            message = git(github.root, "log", "-1", "--format=%B", implementation)
            require(re.search(rf"\b{key}\b", message), "Implementation commit missing task ID")
        method = task_checks(github, item, head, implementation)
        if not proof.get("pr") and method != "manual" and not proof.get("decision"):
            return head
    delivered = head
    number = match(r"[1-9]\d*", proof.get("pr"), "pull request number")
    pr = github.api("pulls/" + number)
    require(
        pr["head"]["sha"] == head and pr["base"]["repo"]["full_name"] == github.repo,
        "Stale PR head or wrong repository",
    )
    if not task:
        default = github.check()["branch"]
        require(
            pr["merged"] is True and pr["base"]["ref"] == default,
            "PR not merged to default branch",
        )
        merge = match(SHA, pr["merge_commit_sha"], "merged revision")
        integration = match(SHA, proof.get("integration"), "tested integration")
        current = match(
            SHA,
            github.api("branches/" + quote(default, safe=""))["commit"]["sha"],
            "default branch",
        )
        ancestor(github.root, merge, current)
        require(
            git(github.root, "rev-parse", integration + "^{tree}")
            == git(github.root, "rev-parse", merge + "^{tree}"),
            "Integration changed",
        )
        require(
            pr["head"]["repo"]["full_name"] == github.repo,
            "Unverified source repository",
        )
        merged_record(github.root, item, merge)
        if current != merge:
            merged_record(github.root, item, current)
        verify_jobs(github, head, strings(proof.get("checks"), "PR checks"))
        delivered = verify_delivery(github, merge, proof, repaired)
        verify_jobs(
            github,
            integration,
            strings(proof.get("integration-checks", []), "integration checks", empty=True),
        )
    elif method != "manual" and not proof.get("decision"):
        return head
    decision = mapping(proof.get("decision"), "approval")
    comment = one(
        [v for v in github.comments(number) if v["id"] == decision.get("id")],
        "decision comment",
    )
    require(
        comment["author"] == decision.get("author")
        and comment["body"] == decision.get("body")
        and head in comment["body"]
        and re.search(rf"(?<![\w-]){key}(?![\w-])", comment["body"]),
        "Decision does not match approved evidence",
    )
    return delivered


@dataclass
class Assessment:
    records: Records
    proofs: Record
    github: GitHub | None = None
    tracker: Tracker | None = None
    _reports: dict[str, Record] = field(default_factory=dict)
    _deliveries: dict[str, str] = field(default_factory=dict)
    _pending: set[str] = field(default_factory=set)
    _github_reader: _CachedGitHub | None = field(default=None, init=False)

    def __post_init__(self) -> None:
        if self.github is not None:
            self._github_reader = _CachedGitHub(self.github)

    def _native(self, key: str, item: Record) -> Record:
        if self.records.mode == "local" or re.fullmatch(FEATURE, key):
            return item
        if not self.tracker:
            raise Unavailable("Tracker access required")
        native = confirm(self.tracker.get(item["key"]), item=key)
        enriched: Record = {**item, "status": native["status"]}
        if re.fullmatch(TICKET, key):
            confirm(native, url=item["url"])
            parsed_covers, parsed_deps = parse_remote_metadata(native.get("description", ""), key)
            proof = self.proofs.get(key)
            if isinstance(proof, dict) and "covers" in proof:
                enriched["covers"] = strings(proof["covers"], "coverage")
            elif parsed_covers:
                enriched["covers"] = parsed_covers
            if isinstance(proof, dict) and "depends-on" in proof:
                enriched["depends-on"] = strings(proof["depends-on"], "dependencies", empty=True)
            elif parsed_deps:
                enriched["depends-on"] = parsed_deps
        else:
            confirm(native, parent=self.records.items[key.rsplit("-", 1)[0]]["key"])
        config = self.records.documents.get(SETTINGS, {})
        expected = {v: self.records.items[v]["key"] for v in enriched["depends-on"]}
        verify_dependencies(self.tracker, native, expected, native=config.get("native-links", True))
        return enriched

    def _tasks(self, ticket: Record) -> dict[str, Record]:
        if self.records.mode == "local":
            return entries(ticket, "tasks")
        if not self.tracker:
            raise Unavailable("Tracker access required")
        proof = mapping(self.proofs.get(ticket["id"]), "task plan")
        tasks = entries(proof, "tasks")
        children = self.tracker.children(ticket["key"])
        require(
            len(children) == len(tasks) and {v["item"] for v in children} == tasks.keys(),
            "Incomplete child mapping",
        )
        comments = self.tracker.comments(ticket["key"])
        approval = mapping(proof.get("plan"), "parent discussion")
        comment = one([v for v in comments if v["id"] == approval.get("id")], "task approval")
        confirm(comment, author=approval["author"], body=approval["body"])
        for child in children:
            key = child["item"]
            data = tasks[key]
            confirm(child, key=data["key"], parent=ticket["key"])
            require(
                key in comment["body"] and child["url"] in comment["body"],
                "Missing child mapping",
            )
            data = {**data, "status": child["status"]}
            validate_item(
                data,
                key,
                ticket["id"],
                allow_unknown_status=self.records.mode == "github",
                require_cancellation=False,
                extra_keys=frozenset({"key"}),
            )
            for result in data.get("results", []):
                fields = (
                    key,
                    result["revision"],
                    result["check"],
                    result["verdict"],
                    result["observed"],
                )
                require(
                    any(
                        all(
                            re.search(rf"(?<![\w-]){re.escape(value)}(?![\w-])", c["body"])
                            for value in fields
                        )
                        for c in comments
                    ),
                    "Unconfirmed remote task result",
                )
            tasks[key] = data
        graph(tasks)
        self.records.items.update(tasks)
        return tasks

    def _complete(self, item: Record) -> None:
        key = item["id"]
        if not self._github_reader:
            raise Unavailable("GitHub evidence required")
        proof = mapping(self.proofs.get(key), "delivery evidence")
        if re.fullmatch(FEATURE, key):
            children = {
                v["id"]: self._native(v["id"], self.records.items[v["id"]]) for v in item["tickets"]
            }
            coverage(item["acceptance"], children, complete=True)
        elif re.fullmatch(TICKET, key):
            children = self._tasks(item)
            coverage(item["covers"], children, complete=True)
        else:
            children = {}
        for child, definition in children.items():
            if definition["status"] == "canceled":
                child_proof = self.proofs.get(child)
                cancellation = definition.get("cancellation")
                if (
                    cancellation is None
                    and self.records.mode != "local"
                    and isinstance(child_proof, dict)
                ):
                    cancellation = child_proof.get("cancellation")
                require(cancellation is not None, "Missing cancellation decision")
                check_cancellation(cancellation)
                references(self.records.root, cancellation)
            else:
                if re.fullmatch(TASK, child):
                    task_proof = mapping(self.proofs.get(child), "task evidence")
                    require(
                        task_proof.get("head") == proof.get("head"),
                        "Task candidate differs from reviewed head",
                    )
                    require(
                        task_proof.get("pr", proof.get("pr")) == proof.get("pr"),
                        "Task PR mismatch",
                    )
                child_report = self.assess(child)
                require(
                    child_report["verified"], _detail(f"Child {child} unverified", child_report)
                )
        repaired = self._repair(key, proof["repair"]) if "repair" in proof else None
        self._deliveries[key] = publication(self._github_reader, item, proof, repaired)

    def _repair(self, original: str, value: object) -> str:
        link = mapping(value, "repair")
        key = match(TICKET, link.get("id"), "repair ticket")
        revision = match(SHA, link.get("revision"), "failed revision")
        feature = original.split("-")[0]
        require(
            re.fullmatch(TICKET, original)
            and key != original
            and key in entries(self.records.items[feature], "tickets"),
            "Invalid repair pair",
        )
        if self.records.mode == "local":
            if key not in self.records.items:
                selected = Records(self.records.root, scope=key)
                selected.validate(selected_only=True)
                self.records.items.update(selected.items)
            require(
                repair_reference(self.records.items[key]) == (original, revision),
                "Repair reference mismatch",
            )
        else:
            if not self.tracker:
                raise Unavailable("Tracker access required")
            native = confirm(self.tracker.get(self.records.items[key]["key"]), item=key)
            require(
                native_repair(native["description"]) == (original, revision),
                "Repair reference mismatch",
            )
        repair_report = self.assess(key)
        require(repair_report["verified"], _detail(f"Repair {key} unverified", repair_report))
        return self._deliveries[key]

    def assess(self, key: str) -> Record:
        if key in self._reports:
            return self._reports[key]
        require(key not in self._pending, "Circular evidence")
        self._pending.add(key)
        gaps: list[str] = []
        report: Record = {
            "id": key,
            "declared": None,
            "verified": False,
            "ready": None,
            "blockers": gaps,
        }
        try:
            if key not in self.records.items and re.fullmatch(TASK, key):
                self._tasks(self.records.items[key.rsplit("-", 1)[0]])
            item = self._native(key, self.records.items[key])
            report["declared"] = item["status"]
            unmet: list[tuple[str, Record]] = []
            for dep in item["depends-on"]:
                dep_report = self.assess(dep)
                if not dep_report["verified"]:
                    unmet.append((dep, dep_report))
            report["ready"] = not unmet
            gaps.extend(
                _detail("Unverified dependency " + v, dep_report) for v, dep_report in unmet
            )
            if item["status"] == "done" and not unmet:
                self._complete(item)
                report["verified"] = True
            elif item["status"] == "canceled":
                gaps.append("Canceled work cannot satisfy dependencies")
        except (Invalid, Unavailable) as exc:
            gaps.append(str(exc))
        except (KeyError, TypeError, ValueError):
            gaps.append("Missing record or malformed evidence")
        finally:
            self._pending.remove(key)
        self._reports[key] = report
        return report
