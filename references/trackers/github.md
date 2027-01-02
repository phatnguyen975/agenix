# GitHub Issues

Use an authenticated `gh` CLI session targeting the verified repository explicitly (`owner/repo` matching `origin`). Represent each ticket as an issue and each task as a [native sub-issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues), rendering descriptions from [native-ticket.md](../../templates/tracking/native-ticket.md) and [native-task.md](../../templates/tracking/native-task.md) under the [remote publication rules](../work-items.md#remote-publication). Workflows invoke `gh` directly for repository, PR, Actions and issue operations, while [verify-status.py](../../scripts/verify-status.py) handles repeatable read-only checks; store issue numbers as string keys and preserve numeric REST issue IDs for sub-issue attachment and dependency links.

## Status Mapping

During `setup configure`, confirm account permissions, sub-issue support, assignment (`assignees` supports one or more logins), limits, automation, blocking-link support and [issue status](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses) availability, including whether a sub-issue can close while its parent remains open. Save the verified tracking mode and link support in `docs/project/settings.yaml` without altering repository tracker configuration, reporting untested status or automation behavior until an authorized issue exists. During `setup join`, verify personal access against the merged settings.

| Agenix Status | GitHub Issue Status | Native State          |
| ------------- | ------------------- | --------------------- |
| `blocked`     | Backlog             | Open                  |
| `ready`       | Todo                | Open                  |
| `in-progress` | In progress         | Open                  |
| `in-review`   | In review           | Open                  |
| `done`        | Done                | Closed as completed   |
| `canceled`    | Not planned         | Closed as not planned |

- **With issue statuses.** [Update the issue](https://docs.github.com/en/rest/issues/issues#update-an-issue) via its `status` field so GitHub synchronizes `state` and `state_reason`, then read back all three fields to verify agreement. If an open issue has no mapped status, `verify-status.py` reports `declared: null`; inspect [issue dependencies](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies), approved IDs and recorded evidence, pausing if the stage remains unclear.
- **Without issue statuses.** Track nonterminal stages through open state, dependencies and discussion evidence, and close terminal issues with `state: closed` plus `state_reason: completed` (`done`) or `state_reason: not_planned` (`canceled`). Always verify `state_reason` before treating a closed issue as `done` or `canceled`.

## CLI Operations

Target the verified repository on every command and pass multiline issue bodies and comments from UTF-8 files under `.agenix/drafts/` via `--body-file`. Keep issue numbers, numeric REST IDs and GraphQL node IDs distinct.

| Operation               | Command                                                                                                                       |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Create, edit or comment | `gh issue create`, `gh issue edit` or `gh issue comment` with `--repo "<owner>/<repo>"` and `--body-file "<draft>"`           |
| Update issue status     | `gh api -X PATCH "repos/<owner>/<repo>/issues/<number>" -f status="<GitHub Issue Status>"`                                    |
| Attach sub-issue        | `gh api -X POST "repos/<owner>/<repo>/issues/<parent-number>/sub_issues" -F sub_issue_id=<child-rest-id>`                     |
| Add blocking dependency | `gh api -X POST "repos/<owner>/<repo>/issues/<dependent-number>/dependencies/blocked_by" -F issue_id=<blocker-rest-id>`       |
| Read issue or lists     | `gh api "repos/<owner>/<repo>/issues/<number>"` and `--paginate` on `/sub_issues`, `/dependencies/blocked_by` and `/comments` |

## Verifying Changes

- **Create and attach.** Verify the Agenix ID prefix and expected parent before any write. Before creating sub-issues, read the parent ticket's `assignees`, assign each child to those same logins, attach it as a sub-issue and read back all pages; if attachment fails, preserve the child number to reconcile before retrying.
- **Links and discussions.** Create blocking links in the verified direction when supported and read back all pages of sub-issues, blocking links and comments. Keep task plans, reviews, results and cancellation decisions in parent issue comments without duplicating existing entries.
- **Live transitions.** Apply [live status updates](../work-items.md#lifecycle-and-live-status) on active issues and sub-issues, including closing an automated sub-issue to `done` once all required checks pass locally, and read back the resulting status. Apply final status after assignment or PR updates so GitHub automation (such as moving `Backlog` to `Todo` on assignment) does not leave a blocked issue unblocked.
- **Closure and cancellation.** Keep tickets open in `in-review` through merge and post-merge checks using non-closing references in commits and PRs. Close sub-issues that awaited human or PR checks once those pass, and close a ticket (`done`) or cancel any item (`canceled`) only with explicit approval and [verified completion](../verification-and-evidence.md#completion-criteria) or approved cancellation, reading back `state`, `state_reason` and `status`.
