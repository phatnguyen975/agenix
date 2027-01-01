"""Phase-aware artifact discovery and offline integrity checks."""

import re
from collections.abc import Callable
from dataclasses import dataclass, field
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
from urllib.parse import unquote, urlsplit

from .core import (
    FEATURE,
    ITEM,
    JIRA_KEY,
    JIRA_SITE,
    KEBAB_ID,
    MERGE_METHODS,
    METHODS,
    OPERATION_KINDS,
    OPERATION_MODES,
    PERMISSION_ENFORCEMENTS,
    PERMISSION_POLICIES,
    PRIORITIES,
    PRODUCT_TYPES,
    RELEASE_TYPES,
    REPO,
    SHA,
    STATUSES,
    TASK,
    TERMINAL_STATUSES,
    TEST_LEVELS,
    TICKET,
    TICKET_TYPES,
    UUID,
    VERDICTS,
    Invalid,
    Record,
    choice,
    git,
    inside,
    iso_date,
    mapping,
    match,
    require,
    rows,
)
from .tracking import has_placeholder, strip_code
from .yaml_io import load

SETTINGS = "docs/project/settings.yaml"
CATALOG = "docs/features/catalog.yaml"
ENVIRONMENT = "docs/project/environment.yaml"
PHASES = (
    "setup",
    "product",
    "architecture",
    "scaffold",
    "spec",
    "plan",
    "build",
    "review",
    "ship",
)
REMOTE = ("github", "jira")
FEATURE_PATH = rf"docs/features/({FEATURE})/feature\.yaml"
TICKET_PATH = rf"docs/features/({FEATURE})/tickets/({TICKET})\.yaml"

SETTINGS_KEYS = frozenset(
    {
        "repository",
        "default-branch",
        "merge",
        "project",
        "helper",
        "tracking",
        "native-links",
        "jira",
        "release-operations",
    }
)
MERGE_KEYS = frozenset({"method", "queue"})
PROJECT_KEYS = frozenset({"scope", "types", "targets"})
HELPER_KEYS = frozenset({"repository", "revision"})
JIRA_KEYS = frozenset({"site-url", "cloud-id", "project-key", "project-id", "mapping"})
JIRA_MAPPING_KEYS = frozenset({"ticket", "task"})
JIRA_ROLE_KEYS = frozenset({"id", "statuses"})
RELEASE_OPERATION_KEYS = frozenset({"id", "type", "target", "description"})
CATALOG_KEYS = frozenset({"features"})
ENVIRONMENT_KEYS = frozenset({"services", "permissions", "operations"})
SERVICE_KEYS = frozenset({"id", "description", "isolation", "lifecycle"})
SERVICE_LIFECYCLE_KEYS = frozenset({"start", "ready", "init", "migrate", "reset", "cleanup"})
PERMISSION_KEYS = frozenset({"id", "scope", "policy", "enforcement", "notes"})
OPERATION_KEYS = frozenset(
    {
        "id",
        "kind",
        "purpose",
        "argv",
        "cwd",
        "runtime",
        "targets",
        "mode",
        "level",
        "scopes",
        "interfaces",
        "services",
        "permissions",
        "env",
        "fixtures",
        "isolation",
        "expected",
        "ci-jobs",
    }
)
FEATURE_KEYS = frozenset(
    {
        "id",
        "title",
        "outcome",
        "priority",
        "status",
        "depends-on",
        "requirements",
        "journeys",
        "quality-goals",
        "exclusions",
        "references",
        "acceptance",
        "delivery-strategy",
        "tickets",
        "decisions",
        "cancellation",
    }
)
PATH_MAPPING_KEYS = frozenset({"id", "path"})
REMOTE_TICKET_MAP_KEYS = frozenset({"id", "key", "url"})
TICKET_KEYS = frozenset(
    {
        "id",
        "title",
        "outcome",
        "type",
        "scope",
        "priority",
        "status",
        "assignees",
        "depends-on",
        "covers",
        "references",
        "tasks",
        "decisions",
        "cancellation",
    }
)
TASK_KEYS = frozenset(
    {
        "id",
        "title",
        "outcome",
        "status",
        "depends-on",
        "covers",
        "references",
        "criteria",
        "verification",
        "results",
        "cancellation",
    }
)
VERIFICATION_KEYS = frozenset(
    {"method", "level", "environment", "checks", "exception", "procedure"}
)
RESULT_KEYS = frozenset({"revision", "check", "verdict", "observed", "environment", "references"})
DECISION_KEYS = frozenset({"revision", "outcome", "confirmed-by", "confirmed-at", "references"})
CANCELLATION_KEYS = frozenset({"reason", "affected", "canceled-by", "canceled-at", "references"})


def allowed_keys(record: Record, allowed: frozenset[str], label: str) -> None:
    require("state" not in record, "Use status as the only lifecycle field")
    unknown = set(record) - allowed
    require(not unknown, f"Unknown {label} fields: {', '.join(sorted(unknown))}")


def text(value: object, name: str) -> str:
    require(
        isinstance(value, str) and value.strip() and not has_placeholder(value),
        f"Missing or invalid {name}",
    )
    return str(value)


def strings(value: object, name: str, *, empty: bool = False) -> list[str]:
    if not isinstance(value, list) or (not value and not empty):
        raise Invalid(f"Expected list for {name}")
    result = [text(v, name) for v in value]
    require(len(result) == len(set(result)), f"Duplicate {name}")
    return result


def url(value: object) -> str:
    target = text(value, "URL")
    parsed = urlsplit(target)
    require(
        parsed.scheme == "https"
        and parsed.hostname
        and parsed.username is None
        and not parsed.password
        and not re.search(r"[\s\\]", target),
        "Expected HTTPS URL",
    )
    return target


def reference_targets(value: object, *, empty: bool = False) -> list[str]:
    """A section may support several decisions through distinct rows or symbols."""
    if not isinstance(value, list) or (not value and not empty):
        raise Invalid("Expected a list of references")
    seen: set[tuple[str, str]] = set()
    targets: list[str] = []
    for entry in value:
        ref = {"source": entry} if isinstance(entry, str) else mapping(entry, "reference")
        require(ref.keys() <= {"source", "focus", "purpose"}, "Unknown reference field")
        source = text(ref.get("source"), "reference source")
        for name in ("focus", "purpose"):
            if name in ref:
                text(ref[name], f"reference {name}")
        identity = (source, ref.get("focus", ""))
        require(identity not in seen, "Duplicate reference")
        seen.add(identity)
        targets.append(source)
    return targets


def markdown_anchors(body: str) -> set[str]:
    anchors: set[str] = set()
    fence = ""
    for line in body.splitlines():
        delimiter = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if re.fullmatch(rf" {{0,3}}{fence[0]}{{{len(fence)},}}\s*", line):
                fence = ""
        elif delimiter:
            fence = delimiter[1]
        elif heading := re.match(r"^ {0,3}#{1,6}[ \t]+(.+)", line):
            title = re.sub(r"\s+#+\s*$", "", heading[1]).strip()
            title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", title)
            base = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            slug = base
            suffix = 0
            while slug in anchors:
                suffix += 1
                slug = f"{base}-{suffix}"
            anchors.add(slug)
    return anchors


def check_target(root: Path, ref: str) -> None:
    if ref.startswith("https://"):
        url(ref)
        return
    path, separator, fragment = ref.partition("#")
    if separator:
        target = inside(root, path)
        require(target.is_file(), f"Missing referenced file {path}")
        require(
            target.suffix.lower() == ".md" and fragment,
            "Use a Markdown heading or specify focus separately",
        )
        require(
            unquote(fragment) in markdown_anchors(target.read_text("utf-8")),
            f"Unknown heading in {path}",
        )
        return
    is_dir_ref = path.endswith("/")
    target = inside(root, path[:-1] if is_dir_ref else path)
    if is_dir_ref:
        require(target.is_dir(), f"Missing referenced directory {path}")
    else:
        require(target.is_file() or target.is_dir(), f"Missing referenced path {path}")


def references(root: Path, value: object) -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            if key == "id" or key.endswith("-id"):
                text(child, key)
            elif key == "path":
                check_target(root, text(child, key))
            elif key == "references":
                for source in reference_targets(child, empty=True):
                    check_target(root, source)
            elif key == "url":
                url(child)
            else:
                references(root, child)
    elif isinstance(value, list):
        for child in value:
            references(root, child)
    elif isinstance(value, str):
        require(not has_placeholder(value), "Unfilled placeholder")


def document(root: Path, name: str) -> None:
    """Check a rendered artifact without assuming a phase-specific schema."""
    file = inside(root, name)
    require(file.is_file(), f"Missing document {name}")
    if file.suffix in {".yaml", ".yml"}:
        references(root, load(file.read_bytes()))
        return
    require(file.suffix == ".md", "Expected Markdown or YAML")
    body = file.read_text(encoding="utf-8")
    prose = strip_code(body)
    require(body.strip() and "<!--" not in prose, "Missing content or author comments")
    require(not has_placeholder(body, markdown=True), "Unfilled placeholder")
    for ref in re.findall(r"\]\(([^)\s]+)\)", prose):
        if ref.startswith("https://"):
            url(ref)
            continue
        path, separator, anchor = ref.partition("#")
        target = file.parent / path if path else file
        require(target.resolve().is_relative_to(root), "External path")
        relative = target.resolve().relative_to(root).as_posix()
        trailing = "/" if path.endswith("/") and not separator else ""
        check_target(root, relative + trailing + separator + anchor)


def entries(doc: Record, name: str) -> dict[str, Record]:
    result: dict[str, Record] = {}
    for row in rows(doc.get(name), name):
        key = text(row.get("id"), "ID")
        require(key not in result, f"Duplicate ID in {name}")
        result[key] = row
    return result


def _check_jira(value: object) -> None:
    provider = mapping(value, "Jira settings")
    allowed_keys(provider, JIRA_KEYS, "Jira settings")
    match(JIRA_SITE, provider.get("site-url"), "Jira site URL")
    match(UUID, provider.get("cloud-id"), "Jira cloud ID")
    match(JIRA_KEY, provider.get("project-key"), "Jira project key")
    match(r"\d+", provider.get("project-id"), "Jira project ID")
    raw_mapping = mapping(provider.get("mapping"), "Jira mapping")
    allowed_keys(raw_mapping, JIRA_MAPPING_KEYS, "Jira mapping")
    role_ids: set[str] = set()
    for role in ("ticket", "task"):
        entry = mapping(raw_mapping.get(role), f"Jira {role} mapping")
        allowed_keys(entry, JIRA_ROLE_KEYS, f"Jira {role} mapping")
        role_ids.add(match(r"\d+", entry.get("id"), f"Jira {role} work type ID"))
        statuses = mapping(entry.get("statuses"), f"Jira {role} statuses")
        allowed_keys(statuses, frozenset(STATUSES), f"Jira {role} statuses")
        status_ids = [
            match(r"\d+", statuses.get(status), f"Jira {role} {status} status ID")
            for status in STATUSES
        ]
        require(
            len(set(status_ids)) == len(STATUSES),
            f"Jira {role} statuses must be distinct",
        )
    require(len(role_ids) == 2, "Jira ticket and task work type IDs must differ")


def settings(doc: Record) -> None:
    allowed_keys(doc, SETTINGS_KEYS, "settings")
    match(REPO, doc.get("repository"), "repository")
    branch = text(doc.get("default-branch"), "default branch")
    require(
        not re.search(r"[\s~^:?*\[\\]", branch)
        and ".." not in branch
        and not branch.startswith(("/", "."))
        and not branch.endswith(("/", ".", ".lock")),
        "Invalid default branch",
    )
    merge = mapping(doc.get("merge"), "merge settings")
    allowed_keys(merge, MERGE_KEYS, "merge settings")
    choice(merge.get("method"), MERGE_METHODS, "merge method")
    require(type(merge.get("queue")) is bool, "Expected merge queue boolean")
    proj = mapping(doc.get("project"), "project settings")
    allowed_keys(proj, PROJECT_KEYS, "project settings")
    text(proj.get("scope"), "project scope")
    for kind in strings(proj.get("types"), "project types"):
        choice(kind, PRODUCT_TYPES, "project type")
    strings(proj.get("targets"), "project targets")
    helper = mapping(doc.get("helper"), "helper settings")
    allowed_keys(helper, HELPER_KEYS, "helper settings")
    match(REPO, helper.get("repository"), "helper repository")
    match(SHA, helper.get("revision"), "helper revision")
    mode = choice(doc.get("tracking"), ("local", *REMOTE), "tracking mode")
    if mode == "local":
        require("native-links" not in doc, "Omit native-links in local mode")
    else:
        require(type(doc.get("native-links")) is bool, "Expected native-links boolean")
    if mode == "jira":
        _check_jira(doc.get("jira"))
    else:
        require("jira" not in doc, "Omit jira unless tracking is jira")
    if "release-operations" in doc:
        ops = entries(doc, "release-operations")
        require(bool(ops), "Omit release-operations when empty")
        for op in ops.values():
            allowed_keys(op, RELEASE_OPERATION_KEYS, "release operation")
            choice(op.get("type"), RELEASE_TYPES, "release operation type")
            text(op.get("target"), "release operation target")
            text(op.get("description"), "release operation description")


def verify_settings_pins(
    config: Record | None,
    *,
    repository: str | None = None,
    default_branch: str | None = None,
    helper_repository: str | None = None,
    helper_revision: str | None = None,
) -> None:
    if config is None:
        raise Invalid(f"Missing artifact {SETTINGS}")
    checks = (
        (repository, config["repository"], "repository"),
        (default_branch, config["default-branch"], "default branch"),
        (helper_repository, config["helper"]["repository"], "helper repository"),
        (helper_revision, config["helper"]["revision"], "helper revision"),
    )
    for expected, actual, label in checks:
        if expected is not None:
            require(actual == expected, f"Project {label} differs from expected {label}")


def catalog(doc: Record) -> None:
    allowed_keys(doc, CATALOG_KEYS, "catalog")
    listed = entries(doc, "features")
    require(listed, "Empty feature catalog")
    for item, row in listed.items():
        allowed_keys(row, PATH_MAPPING_KEYS, "catalog entry")
        match(FEATURE, item, "feature ID")
        require(
            row.get("path") == f"docs/features/{item}/feature.yaml",
            "Catalog path mismatch",
        )
    require(
        list(listed) == sorted(listed, key=lambda key: int(key[1:])),
        "Expected catalog entries in numeric feature ID order",
    )


def _check_argv(value: object) -> None:
    if not isinstance(value, list) or not value:
        raise Invalid("Expected non-empty list for operation argv")
    text(value[0], "operation executable")
    for item in value[1:]:
        require(
            isinstance(item, str) and not has_placeholder(item),
            "Invalid operation argv item",
        )


def _check_env_path(
    value: object,
    field: str,
    root: Path | None,
    *,
    allow_root: bool,
    must_be_dir: bool,
) -> str:
    path = text(value, field)
    if path == ".":
        require(allow_root, f"Invalid {field}")
        return path
    if root is not None:
        target = inside(root, path)
        if must_be_dir:
            require(target.is_dir(), f"Missing {field} directory {path}")
        else:
            require(target.exists(), f"Missing {field} path {path}")
        return path
    require(not re.search(r"[\\:\x00-\x1f*?<>|\"]", path), f"Unsafe {field}")
    for part in path.split("/"):
        require(
            part and part == part.rstrip(" .") and part.casefold() not in (".git", ".agenix"),
            f"Unsafe {field} component",
        )
    return path


def _check_env_map(value: object) -> None:
    env_map = mapping(value, "operation env")
    require(bool(env_map), "Omit env when empty")
    for key, val in env_map.items():
        match(r"[A-Za-z_][A-Za-z0-9_]*", key, "operation env variable")
        require(
            isinstance(val, str) and not has_placeholder(val),
            f"Invalid operation env value for {key}",
        )


def environment(doc: Record, root: Path | None = None) -> None:
    allowed_keys(doc, ENVIRONMENT_KEYS, "environment")
    perms = entries(doc, "permissions")
    require(bool(perms), "Empty environment permissions")
    usable_perms: set[str] = set()
    for perm_id, perm in perms.items():
        allowed_keys(perm, PERMISSION_KEYS, "permission")
        match(KEBAB_ID, perm_id, "permission ID")
        text(perm.get("scope"), "permission scope")
        policy = choice(perm.get("policy"), PERMISSION_POLICIES, "permission policy")
        choice(perm.get("enforcement"), PERMISSION_ENFORCEMENTS, "permission enforcement")
        text(perm.get("notes"), "permission notes")
        if policy != "prohibited":
            usable_perms.add(perm_id)

    ops = entries(doc, "operations")
    require(bool(ops), "Empty environment operations")
    svcs: dict[str, Record] = {}
    if "services" in doc:
        svcs = entries(doc, "services")
        require(bool(svcs), "Omit services when empty")
        for svc_id, svc in svcs.items():
            allowed_keys(svc, SERVICE_KEYS, "service")
            match(KEBAB_ID, svc_id, "service ID")
            text(svc.get("description"), "service description")
            text(svc.get("isolation"), "service isolation")
            lifecycle = mapping(svc.get("lifecycle"), "service lifecycle")
            allowed_keys(lifecycle, SERVICE_LIFECYCLE_KEYS, "service lifecycle")
            for slot in ("start", "cleanup"):
                op_id = text(lifecycle.get(slot), f"service lifecycle {slot}")
                require(op_id in ops, f"Unknown lifecycle operation {op_id}")
            for slot in ("ready", "init", "migrate", "reset"):
                if slot in lifecycle:
                    op_id = text(lifecycle.get(slot), f"service lifecycle {slot}")
                    require(op_id in ops, f"Unknown lifecycle operation {op_id}")

    for op_id, op in ops.items():
        allowed_keys(op, OPERATION_KEYS, "operation")
        match(KEBAB_ID, op_id, "operation ID")
        kind = choice(op.get("kind"), OPERATION_KINDS, "operation kind")
        text(op.get("purpose"), "operation purpose")
        _check_argv(op.get("argv"))
        _check_env_path(op.get("cwd"), "operation cwd", root, allow_root=True, must_be_dir=True)
        text(op.get("runtime"), "operation runtime")
        strings(op.get("targets"), "operation targets")
        choice(op.get("mode"), OPERATION_MODES, "operation mode")
        if kind == "test":
            choice(op.get("level"), TEST_LEVELS, "operation level")
        else:
            require("level" not in op, "Omit level unless operation kind is test")
        if "scopes" in op:
            for scope_dir in strings(op.get("scopes"), "operation scopes"):
                _check_env_path(
                    scope_dir,
                    "operation scope",
                    root,
                    allow_root=False,
                    must_be_dir=True,
                )
        if "interfaces" in op:
            strings(op.get("interfaces"), "operation interfaces")
        if "services" in op:
            for svc_id in strings(op.get("services"), "operation services"):
                require(svc_id in svcs, f"Unknown service {svc_id}")
        for perm_id in strings(op.get("permissions"), "operation permissions"):
            require(perm_id in perms, f"Unknown permission {perm_id}")
            require(perm_id in usable_perms, f"Prohibited permission {perm_id}")
        if "env" in op:
            _check_env_map(op.get("env"))
        if "fixtures" in op:
            for fixture in strings(op.get("fixtures"), "operation fixtures"):
                _check_env_path(
                    fixture,
                    "operation fixture",
                    root,
                    allow_root=False,
                    must_be_dir=False,
                )
        text(op.get("isolation"), "operation isolation")
        text(op.get("expected"), "operation expected")
        if "ci-jobs" in op:
            strings(op.get("ci-jobs"), "operation ci-jobs")


@dataclass(frozen=True)
class Artifact:
    path: str
    due: str
    check: Callable[[Record], None]


REGISTRY = (
    Artifact(SETTINGS, "setup", settings),
    Artifact(CATALOG, "product", catalog),
    Artifact(ENVIRONMENT, "scaffold", environment),
)


def _check_decisions(value: object) -> None:
    items = rows(value, "decisions")
    require(bool(items), "Omit decisions until recorded")
    for entry in items:
        allowed_keys(entry, DECISION_KEYS, "decision")
        text(entry.get("revision"), "decision revision")
        text(entry.get("outcome"), "decision outcome")
        text(entry.get("confirmed-by"), "decision confirmed-by")
        iso_date(entry.get("confirmed-at"), "decision confirmed-at")
        reference_targets(entry.get("references"))


def check_cancellation(value: object) -> None:
    decision = mapping(value, "cancellation")
    allowed_keys(decision, CANCELLATION_KEYS, "cancellation")
    text(decision.get("reason"), "cancellation reason")
    strings(decision.get("affected"), "affected items", empty=True)
    text(decision.get("canceled-by"), "canceled-by")
    iso_date(decision.get("canceled-at"), "canceled-at")
    reference_targets(decision.get("references"))


def _check_verification(value: object) -> None:
    plan = mapping(value, "verification")
    allowed_keys(plan, VERIFICATION_KEYS, "verification")
    method = choice(plan.get("method"), METHODS, "verification method")
    choice(plan.get("level"), TEST_LEVELS, "verification level")
    text(plan.get("environment"), "verification environment")
    strings(plan.get("checks"), "verification checks", empty=method == "manual")
    if method == "test-after":
        text(plan.get("exception"), "test-after exception")
    else:
        require("exception" not in plan, "Omit exception unless method is test-after")
    if method == "manual":
        text(plan.get("procedure"), "manual procedure")
    else:
        require("procedure" not in plan, "Omit procedure unless method is manual")


def _check_results(value: object) -> None:
    items = rows(value, "results")
    require(bool(items), "Omit results until checks run")
    for entry in items:
        allowed_keys(entry, RESULT_KEYS, "result")
        text(entry.get("revision"), "result revision")
        text(entry.get("check"), "result check")
        choice(entry.get("verdict"), VERDICTS, "result verdict")
        text(entry.get("observed"), "result observed")
        if "environment" in entry:
            text(entry["environment"], "result environment")
        if "references" in entry:
            reference_targets(entry["references"])


def validate_item(
    item: Record,
    expected: str,
    parent: str = "",
    *,
    allow_unknown_status: bool = False,
    require_cancellation: bool = True,
    extra_keys: frozenset[str] = frozenset(),
) -> None:
    key = match(ITEM, item.get("id"), "item ID")
    require(
        key == expected and (not parent or key.rsplit("-", 1)[0] == parent),
        "Item path or parent mismatch",
    )
    if not parent:
        allowed_keys(item, FEATURE_KEYS | extra_keys, "feature")
    elif re.fullmatch(TICKET, key):
        allowed_keys(item, TICKET_KEYS | extra_keys, "ticket")
    else:
        allowed_keys(item, TASK_KEYS | extra_keys, "task")
    require(
        "status" in item
        and (item["status"] in STATUSES or (allow_unknown_status and item["status"] is None)),
        "Invalid lifecycle status",
    )
    text(item.get("title"), "title")
    text(item.get("outcome"), "outcome")
    deps = strings(item.get("depends-on"), "dependencies", empty=True)
    for dep in deps:
        match(ITEM, dep, "dependency")
        require(
            dep != key
            and (dep.rsplit("-", 1)[0] == parent if parent else re.fullmatch(FEATURE, dep)),
            "Self or foreign dependency",
        )
    if item["status"] != "canceled":
        require("cancellation" not in item, "Cancellation on active work")
    elif require_cancellation or "cancellation" in item:
        check_cancellation(item.get("cancellation"))
    if not parent:
        choice(item.get("priority"), PRIORITIES, "priority")
        strings(item.get("requirements"), "requirements")
        for name in ("journeys", "quality-goals", "exclusions"):
            if name in item:
                strings(item[name], name)
        reference_targets(item.get("references"))
        if "acceptance" in item:
            strings(item["acceptance"], "acceptance")
        if "delivery-strategy" in item:
            text(item["delivery-strategy"], "delivery-strategy")
            require("acceptance" in item, "delivery-strategy requires acceptance")
        if "tickets" in item:
            require(
                "acceptance" in item and "delivery-strategy" in item,
                "tickets require acceptance and delivery-strategy",
            )
            require(bool(rows(item["tickets"], "tickets")), "Omit tickets until plan")
        if "decisions" in item:
            _check_decisions(item["decisions"])
    elif re.fullmatch(TICKET, key):
        choice(item.get("type"), TICKET_TYPES, "ticket type")
        scope = text(item.get("scope"), "scope")
        require(scope == scope.lower(), "Scope must be lowercase")
        choice(item.get("priority"), PRIORITIES, "priority")
        if "assignees" in item:
            strings(item["assignees"], "assignees")
        strings(item.get("covers"), "coverage")
        reference_targets(item.get("references"))
        if "tasks" in item:
            require(bool(rows(item["tasks"], "tasks")), "Omit tasks until build tasks")
        if "decisions" in item:
            _check_decisions(item["decisions"])
    else:
        strings(item.get("covers"), "coverage")
        if "references" in item:
            reference_targets(item["references"])
        strings(item.get("criteria"), "criteria")
        _check_verification(item.get("verification"))
        if "results" in item:
            _check_results(item["results"])


def graph(items: dict[str, Record]) -> None:
    deps: dict[str, list[str]] = {}
    for key, item in items.items():
        deps[key] = item["depends-on"]
        for target in deps[key]:
            require(target in items, "Missing dependency")
            if item["status"] != "canceled":
                require(items[target]["status"] != "canceled", "Canceled prerequisite")
                verification = items[target].get("verification")
                if isinstance(verification, dict):
                    require(
                        verification.get("method") != "manual" or verification.get("checks"),
                        "Human-only prerequisite",
                    )
    try:
        TopologicalSorter(deps).prepare()
    except CycleError:
        raise Invalid("Dependency cycle") from None


def related(items: dict[str, Record], selected: str) -> dict[str, Record]:
    """Follow only prerequisite edges when checking one item outside CI."""
    result: dict[str, Record] = {}
    queue = [selected]
    while queue:
        key = queue.pop()
        if key in result:
            continue
        require(key in items, "Missing item or dependency")
        result[key] = items[key]
        queue.extend(strings(items[key].get("depends-on"), "dependencies", empty=True))
    return result


def repair_reference(ticket: Record) -> tuple[str, str] | None:
    """Resolve the failure cited by a fix without adding a dependency."""
    links = []
    for ref in ticket["references"]:
        if not isinstance(ref, dict):
            continue
        found = re.fullmatch(rf"Repair ({TICKET}) at ({SHA})", ref.get("focus", ""))
        if found:
            url(ref["source"])
            links.append(found.groups())
    require(len(links) <= 1, "Ambiguous repair reference")
    return links[0] if links else None


def coverage(expected: list[str], children: dict[str, Record], *, complete: bool) -> None:
    delivered: set[str] = set()
    for child in children.values():
        covered = set(strings(child.get("covers"), "coverage"))
        require(covered.issubset(expected), "Unknown acceptance reference")
        if child.get("status") != "canceled":
            delivered.update(covered)
            if complete:
                require(child.get("status") == "done", "Unfinished child")
    require(bool(delivered) and delivered == set(expected), "Incomplete coverage")


def changed(old: Record, new: Record) -> None:
    for name in (
        "id",
        "title",
        "outcome",
        "type",
        "scope",
        "priority",
        "requirements",
        "journeys",
        "quality-goals",
        "exclusions",
        "depends-on",
        "covers",
        "acceptance",
        "delivery-strategy",
        "criteria",
        "verification",
        "cancellation",
        "path",
        "key",
        "url",
    ):
        if name in old:
            require(old[name] == new.get(name), f"Approved {name} changed")
    for history in ("decisions", "results"):
        if history in old:
            prior = rows(old[history], history)
            require(
                rows(new.get(history), history)[: len(prior)] == prior,
                "Historical evidence changed",
            )
    if old.get("status") in TERMINAL_STATUSES:
        require(old.get("status") == new.get("status"), "Terminal item reopened")
    for group in ("tasks", "tickets"):
        if group in old:
            current = entries(new, group)
            for key, row in entries(old, group).items():
                require(key in current, "Historical item removed")
                changed(row, current[key])


@dataclass
class Records:
    root: Path
    phase: str | None = None
    scope: str | None = None
    baseline: str | None = None
    documents: dict[str, Record] = field(default_factory=dict)
    items: dict[str, Record] = field(default_factory=dict)
    mode: str = "local"

    def due(self, phase: str) -> bool:
        return self.phase is not None and PHASES.index(self.phase) >= PHASES.index(phase)

    def read(self, path: str) -> Record:
        file = inside(self.root, path)
        require(file.is_file(), f"Missing artifact {path}")
        try:
            data = load(file.read_bytes())
            references(self.root, data)
        except Invalid as e:
            raise Invalid(f"{path}: {e}") from e
        self.documents[path] = data
        return data

    def validate(self, *, selected_only: bool = False) -> None:
        self.documents.clear()
        self.items.clear()
        if self.scope:
            match(ITEM, self.scope, "scope")
        target = self.scope if selected_only else None
        if selected_only:
            require(
                target and not self.baseline and not self.phase,
                "Expected one status scope",
            )
        if self.due("spec"):
            match(TICKET if self.due("build") else FEATURE, self.scope, "phase scope")
        for rule in REGISTRY:
            if self.due(rule.due) or inside(self.root, rule.path).exists():
                if target and rule.path == CATALOG:
                    self.documents[CATALOG] = load(inside(self.root, CATALOG).read_bytes())
                elif rule.path == ENVIRONMENT:
                    environment(self.read(rule.path), self.root)
                else:
                    rule.check(self.read(rule.path))
        self.mode = self.documents.get(SETTINGS, {}).get("tracking", "local")
        folder = inside(self.root, "docs/features")
        features: dict[str, Record] = {}
        native: set[str] = set()
        if target:
            pending = [target.split("-")[0]]
            while pending:
                feature = match(FEATURE, pending.pop(), "feature")
                if feature in features:
                    continue
                path = f"docs/features/{feature}/feature.yaml"
                doc = self.read(path)
                validate_item(doc, feature)
                features[feature] = doc
                pending.extend(doc["depends-on"])
        elif folder.exists():
            for directory in folder.iterdir():
                if directory.is_dir() or directory.is_symlink():
                    feature = match(FEATURE, directory.name, "feature directory")
                    path = f"docs/features/{feature}/feature.yaml"
                    doc = self.read(path)
                    validate_item(doc, feature)
                    features[feature] = doc
        if features and not target:
            require(CATALOG in self.documents, f"Missing artifact {CATALOG}")
            document(self.root, "docs/PRD.md")
        if CATALOG in self.documents:
            allowed_keys(self.documents[CATALOG], CATALOG_KEYS, "catalog")
            listed = entries(self.documents[CATALOG], "features")
            if target:
                require(features.keys() <= listed.keys(), "Feature missing from catalog")
                catalog({"features": [row for k, row in listed.items() if k in features]})
            else:
                require(
                    listed.keys() == features.keys(),
                    "Feature catalog mismatch",
                )
        graph(features)
        self.items.update(features)
        for feature, doc in features.items():
            selected = target if target and target.startswith(feature + "-") else None
            self._feature(feature, doc, native, selected)
        if self.scope and not (self.mode in REMOTE and re.fullmatch(TASK, self.scope)):
            require(self.scope in self.items, "Unknown scope")
        if self.baseline:
            self._compare()

    def _feature(self, key: str, doc: Record, native: set[str], target: str | None) -> None:
        selected = self.scope is not None and self.scope.split("-")[0] == key
        spec_path = f"docs/features/{key}/spec.md"
        if selected and self.due("spec"):
            strings(doc.get("acceptance"), "acceptance criteria")
            require(
                doc["status"] not in ("blocked", "ready"),
                "Feature status must advance once specification is approved",
            )
            document(self.root, spec_path)
        elif not target and ("acceptance" in doc or inside(self.root, spec_path).exists()):
            document(self.root, spec_path)
        if not target:
            for optional in (
                f"docs/features/{key}/api-contract.md",
                f"docs/features/{key}/data-impact.md",
                f"docs/features/{key}/ui-prototype/README.md",
            ):
                if inside(self.root, optional).exists():
                    document(self.root, optional)
        if (selected and self.due("plan")) or doc["status"] == "done":
            text(doc.get("delivery-strategy"), "delivery-strategy")
            require("tickets" in doc, "Missing planned tickets")
        planned = entries(doc, "tickets") if "tickets" in doc else {}
        folder = inside(self.root, f"docs/features/{key}/tickets")
        if not target and folder.exists():
            require(self.mode == "local", "Remote tickets must stay in their tracker")
            require(
                {p.name for p in folder.iterdir()} == {f"{k}.yaml" for k in planned},
                "Ticket set mismatch",
            )
        if not planned:
            return
        if self.mode == "local":
            self._local_tickets(key, doc, planned, target)
        else:
            self._remote_tickets(key, planned, native)

    def _local_tickets(
        self, key: str, doc: Record, planned: dict[str, Record], target: str | None
    ) -> None:
        loaded: dict[str, Record] = {}
        to_load = [("-".join(target.split("-")[:2]))] if target else list(planned)
        while to_load:
            ticket = to_load.pop()
            if ticket in loaded:
                continue
            require(ticket in planned, "Missing ticket or dependency")
            row = planned[ticket]
            match(TICKET, ticket, "ticket ID")
            require(ticket.startswith(key + "-T"), "Incorrect feature")
            allowed_keys(row, PATH_MAPPING_KEYS, "local ticket mapping")
            expected_path = f"docs/features/{key}/tickets/{ticket}.yaml"
            require(row.get("path") == expected_path, "Local ticket path mismatch")
            record = self.read(expected_path)
            validate_item(record, ticket, key)
            self._tasks(ticket, record)
            if self.scope == ticket and self.due("review") and record["status"] != "canceled":
                require("decisions" in record, "Missing review decision")
            loaded[ticket] = record
            if target:
                to_load.extend(record["depends-on"])
                link = repair_reference(record)
                if link:
                    to_load.append(link[0])
        graph(loaded)
        deliveries = {}
        for ticket, item in loaded.items():
            link = repair_reference(item)
            if link:
                original, _ = link
                require(
                    original in loaded
                    and loaded[original]["status"] == "done"
                    and item["type"] == "fix"
                    and original not in related(loaded, ticket)
                    and set(item["covers"]) <= set(loaded[original]["covers"]),
                    "Invalid repair scope or dependency",
                )
            else:
                deliveries[ticket] = item
        self.items.update(loaded)
        if not target and doc["status"] != "canceled":
            coverage(
                strings(doc.get("acceptance"), "acceptance criteria"),
                deliveries,
                complete=doc["status"] == "done",
            )

    def _remote_tickets(self, key: str, planned: dict[str, Record], native: set[str]) -> None:
        for ticket, row in planned.items():
            match(TICKET, ticket, "ticket ID")
            require(ticket.startswith(key + "-T"), "Incorrect feature")
            allowed_keys(row, REMOTE_TICKET_MAP_KEYS, "remote ticket mapping")
            match(
                r"[1-9]\d*" if self.mode == "github" else rf"{JIRA_KEY}-[1-9]\d*",
                row.get("key"),
                "native key",
            )
            require(
                row["key"] not in native and url(row.get("url")) == self._native_url(row["key"]),
                "Native mapping mismatch",
            )
            native.add(row["key"])
            self.items[ticket] = {**row, "status": None, "depends-on": []}

    def _native_url(self, key: str) -> str:
        config = self.documents[SETTINGS]
        if self.mode == "github":
            return f"https://github.com/{config.get('repository')}/issues/{key}"
        target = mapping(config.get("jira"), "Jira settings")
        require(key.split("-")[0] == target.get("project-key"), "Wrong Jira project")
        return f"{target.get('site-url')}/browse/{key}"

    def _tasks(self, key: str, ticket: Record) -> None:
        if "tasks" not in ticket:
            if ticket["status"] != "canceled" and (
                ticket["status"] == "done" or (self.scope == key and self.due("build"))
            ):
                raise Invalid("Missing task plan")
            return
        tasks = entries(ticket, "tasks")
        known_ops = (
            set(entries(self.documents[ENVIRONMENT], "operations"))
            if ENVIRONMENT in self.documents
            else None
        )
        for task, data in tasks.items():
            match(TASK, task, "task ID")
            validate_item(data, task, key)
            if known_ops is not None and data["status"] != "canceled":
                for check_id in data["verification"]["checks"]:
                    require(check_id in known_ops, f"Unknown verification check {check_id}")
        graph(tasks)
        if ticket["status"] != "canceled":
            coverage(ticket["covers"], tasks, complete=ticket["status"] == "done")
        self.items.update(tasks)

    def _check_additions(self, old: Record, current: Record, baseline: str) -> None:
        prior = entries(old, "tickets") if "tickets" in old else {}
        for key in entries(current, "tickets").keys() - prior.keys():
            link = repair_reference(self.items[key])
            if not link:
                require(
                    old["status"] != "done",
                    "Only linked repairs may extend a completed plan",
                )
                continue
            original, revision = link
            require(
                original in prior and git(self.root, "merge-base", revision, baseline) == revision,
                "Missing original ticket or failed revision outside baseline history",
            )
            path = prior[original]["path"]
            ticket = load(git(self.root, "show", f"{revision}:{path}").encode())
            require(
                ticket.get("id") == original and ticket.get("status") == "done",
                "Missing original delivery at failed revision",
            )

    def _compare(self) -> None:
        sha = match(SHA, self.baseline, "baseline SHA")
        history = git(
            self.root,
            "ls-tree",
            "-r",
            "--name-only",
            sha,
            "--",
            "docs/project",
            "docs/features",
        )
        for path in history.splitlines():
            if path in {a.path for a in REGISTRY} or re.fullmatch(
                FEATURE_PATH + "|" + TICKET_PATH, path
            ):
                require(path in self.documents, f"Deleted record {path}")
                if path.endswith("feature.yaml") or "/tickets/" in path:
                    old = load(git(self.root, "show", f"{sha}:{path}").encode())
                    current = self.documents[path]
                    changed(old, current)
                    if self.mode != "local":
                        continue
                    if "tickets" in current:
                        self._check_additions(old, current, sha)
                    elif "/tickets/" in path:
                        require(
                            repair_reference(old) == repair_reference(current),
                            "Repair reference changed",
                        )
