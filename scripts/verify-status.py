"""Verify a selected item without fetching, updating records or changing tracker state."""

from pathlib import Path

from helpers.cli import main, parser, payload
from helpers.core import ITEM, Record, match, project, require
from helpers.evidence import Assessment
from helpers.github_adapter import GitHub
from helpers.jira_adapter import Jira
from helpers.jira_client import Client
from helpers.records import SETTINGS, Records
from helpers.tracking import Tracker


def execute() -> Record:
    arg = parser(__doc__ or "Verify status")
    arg.add_argument("item")
    arg.add_argument(
        "--evidence",
        action="store_true",
        help="Read approved evidence references as JSON from --input or stdin",
    )
    arg.add_argument(
        "--input",
        type=Path,
        help="Read JSON evidence references from a UTF-8 file (requires --evidence)",
    )
    arg.add_argument("--repository", help="Verified GitHub owner/repository for live reads")
    args = arg.parse_args()
    require(args.input is None or args.evidence, "--input requires --evidence")
    key = match(ITEM, args.item, "item")
    root = project(args.project)
    records = Records(root, scope=key)
    records.validate(selected_only=True)
    settings = records.documents.get(SETTINGS, {})
    github = None
    tracker: Tracker | None = None
    if args.repository:
        require(
            settings.get("repository") == args.repository,
            "Repository differs from settings",
        )
        github = GitHub(root, args.repository)
        if records.mode == "github":
            tracker = github
        elif records.mode == "jira":
            target = settings["jira"]
            tracker = Jira(
                Client(root, target["site-url"], target["cloud-id"], target["project-key"]),
                target["mapping"],
            )
            require(tracker.project["id"] == target["project-id"], "Project mismatch")
    assessment = Assessment(records, payload(args.input) if args.evidence else {}, github, tracker)
    result = assessment.assess(key)
    return {"ok": not result["blockers"], **result}


if __name__ == "__main__":
    main(execute)
