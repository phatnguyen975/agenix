"""Jira CLI. Read named operation arguments as a JSON object from --input or stdin."""

from pathlib import Path

from helpers.cli import main, parser, payload
from helpers.core import Record, project, require
from helpers.jira_adapter import Jira
from helpers.jira_client import Client
from helpers.workspace import credentials

READ = (
    "identity",
    "permissions",
    "project",
    "statuses",
    "work_types",
    "fields",
    "get",
    "list",
    "search",
    "children",
    "assignees",
    "link_types",
    "get_link",
    "transitions",
    "comments",
    "get_comment",
    "history",
    "mapping",
)
WRITE = ("assign", "create", "edit", "link", "unlink", "transition", "comment")


def execute() -> Record:
    arg = parser(__doc__ or "Jira Cloud")
    arg.add_argument("operation", choices=("initialize", *READ, *WRITE))
    arg.add_argument("--site")
    arg.add_argument("--cloud")
    arg.add_argument("--key")
    arg.add_argument("--input", type=Path, help="Read JSON arguments from a UTF-8 file")
    arg.add_argument("--write", action="store_true", help="Allow this authorized change")
    args = arg.parse_args()
    root = project(args.project)
    op = args.operation
    if op == "initialize":
        require(
            args.write and args.input is None, "Initialization requires --write without --input"
        )
        credentials(root, initialize=True)
        return {"ok": True}
    data = payload(args.input)
    pins = data.pop("mapping", None)
    if op in WRITE:
        require(args.write and pins, "Write requires --write and approved mapping")
    client = Jira(Client(root, args.site, args.cloud, args.key), pins)
    if op in WRITE:
        require(client.mapping == pins, "Mapping changed")
        require(data.pop("project_id", None) == client.project["id"], "Project changed")
        require(data.pop("actor", None) == client.identity(), "Account changed")
    if op == "project":
        return client.project
    if op == "mapping":
        return client.mapping
    if op == "work_types":
        return {
            "result": [
                {"id": t["id"], "name": t["name"], "subtask": t["subtask"]}
                for t in client.work_types()
            ]
        }
    if op == "statuses":
        return {
            "result": [
                {
                    "type": t["id"],
                    "statuses": [
                        (s["id"], s["name"], s["statusCategory"]["key"]) for s in t["statuses"]
                    ],
                }
                for t in client.statuses()
            ]
        }
    if op == "fields":
        return {
            "result": [
                {"field": f["fieldId"], "required": f["required"]}
                for f in client.fields(data["role"])
            ]
        }
    if op == "list":
        return {"result": client.list_issues(**data)}
    return {"result": getattr(client, op)(**data)}


if __name__ == "__main__":
    main(execute)
