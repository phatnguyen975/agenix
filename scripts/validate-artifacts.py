"""Validate project records offline, optionally at a phase boundary."""

from helpers.cli import main, parser
from helpers.core import Record, project, require
from helpers.records import PHASES, Records, document


def execute() -> Record:
    arg = parser(__doc__ or "Validate artifacts")
    arg.add_argument("--baseline", help="Full Git commit SHA to compare")
    arg.add_argument("--phase", choices=PHASES)
    arg.add_argument("--scope", help="Full feature or ticket ID")
    arg.add_argument(
        "--record",
        help="One rendered YAML or Markdown file, relative to the project root",
    )
    args = arg.parse_args()
    root = project(args.project)
    if args.record:
        require(
            not (args.baseline or args.scope or args.phase),
            "Use --record independently",
        )
        document(root, args.record)
        return {"ok": True, "record": args.record}
    records = Records(root, args.phase, args.scope, args.baseline)
    records.validate()
    return {
        "ok": True,
        "artifacts": sorted(records.documents),
        "items": sorted(records.items),
    }


if __name__ == "__main__":
    main(execute)
