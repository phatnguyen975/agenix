"""Validate project records offline, optionally at a phase boundary."""

from helpers.cli import main, parser
from helpers.core import Record, project, require
from helpers.records import PHASES, SETTINGS, Records, document, verify_settings_pins


def execute() -> Record:
    arg = parser(__doc__ or "Validate artifacts")
    arg.add_argument("--baseline", help="Full Git commit SHA to compare")
    arg.add_argument("--phase", choices=PHASES)
    arg.add_argument("--scope", help="Full feature or ticket ID")
    arg.add_argument(
        "--record",
        help="One rendered YAML or Markdown file, relative to the project root",
    )
    arg.add_argument("--repository", help="Verified GitHub owner/repository")
    arg.add_argument("--default-branch", help="Verified GitHub default branch name")
    arg.add_argument("--helper-repository", help="Pinned Agenix helper owner/repository")
    arg.add_argument("--helper-revision", help="Pinned 40-character Agenix helper commit SHA")
    args = arg.parse_args()
    root = project(args.project)
    pins = (
        args.repository,
        args.default_branch,
        args.helper_repository,
        args.helper_revision,
    )
    if args.record:
        require(
            not (args.baseline or args.scope or args.phase or any(p is not None for p in pins)),
            "Use --record independently",
        )
        document(root, args.record)
        return {"ok": True, "record": args.record}
    records = Records(root, args.phase, args.scope, args.baseline)
    records.validate()
    if any(p is not None for p in pins):
        verify_settings_pins(
            records.documents.get(SETTINGS),
            repository=args.repository,
            default_branch=args.default_branch,
            helper_repository=args.helper_repository,
            helper_revision=args.helper_revision,
        )
    return {
        "ok": True,
        "artifacts": sorted(records.documents),
        "items": sorted(records.items),
    }


if __name__ == "__main__":
    main(execute)
