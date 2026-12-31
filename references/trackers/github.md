# GitHub Issues

Use an authenticated `gh` CLI session targeting the verified repository explicitly (`owner/repo` matching `origin`). Represent each ticket as an issue and each task as a [native sub-issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues), rendering descriptions from [native-ticket.md](../../templates/tracking/native-ticket.md) and [native-task.md](../../templates/tracking/native-task.md) under the [remote publication rules](../work-items.md#remote-publication). Workflows invoke `gh` directly for repository, PR, Actions and issue operations, while [verify-status.py](../../scripts/verify-status.py) handles repeatable read-only checks; store issue numbers as string keys and preserve numeric REST issue IDs for sub-issue attachment and dependency links.

## Status Mapping

During `setup configure`, confirm account permissions, sub-issue support, assignment (`assignees` supports one or more logins), limits, automation, blocking-link support and [issue status](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses) availability, including whether a sub-issue can close while its parent remains open. Save the verified tracking mode and link support in `docs/project/settings.yaml` without altering repository tracker configuration; during `setup join`, verify personal access against the merged settings.

| Agenix Status | GitHub Issue Status | Native State          |
| ------------- | ------------------- | --------------------- |
| `blocked`     | Backlog             | Open                  |
| `ready`       | Todo                | Open                  |
| `in-progress` | In progress         | Open                  |
| `in-review`   | In review           | Open                  |
| `done`        | Done                | Closed as completed   |
| `canceled`    | Not planned         | Closed as not planned |

- **With issue statuses.** [Update the issue](https://docs.github.com/en/rest/issues/issues#update-an-issue) via `status` alone so GitHub synchronizes `state` and `state_reason`, then read back all three fields to verify agreement. If an open issue has no mapped status, `verify-status.py` reports `declared: null`; inspect [issue dependencies](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies), approved IDs and recorded evidence, pausing if the stage remains unclear.
- **Without issue statuses.** Track nonterminal stages through open state, dependencies and discussion evidence, and close terminal issues with `state: closed` plus `state_reason: completed` (`done`) or `state_reason: not_planned` (`canceled`). Always verify `state_reason` before treating a closed issue as `done` or `canceled`.

## Operations and Verification

- **Identity and creation.** Target the verified repository and issue number, keeping issue numbers, numeric REST IDs and GraphQL node IDs distinct, and verify the Agenix ID prefix and expected parent before any write. Before creating sub-issues, read the parent ticket's `assignees`, assign each child to those same logins, attach it as a sub-issue and read back all pages; if attachment fails, preserve the child number to reconcile before retrying.
- **Links and discussions.** Create blocking dependencies (`blocked_by`) in the verified direction when supported, reading back all pages of sub-issues, blocking links and comments. Pass multiline issue bodies and comments from UTF-8 files under `.agenix/drafts/` via `--body-file`, and keep task plans, reviews, results and cancellation decisions in issue comments without duplicating existing entries.
- **Live progress.** Apply [live status updates](../work-items.md#lifecycle-and-live-status) on active issues and sub-issues, including closing an automated sub-issue to `done` once all required checks pass locally, and read back the resulting status. Because GitHub automation can move a blocked issue from `Backlog` to `Todo` on assignment or PR activity, recheck readiness and restore the verified status within authorized scope.
- **Closure and cancellation.** Keep tickets open in `in-review` through merge and post-merge checks using non-closing references in commits and PRs. Close sub-issues that awaited human or PR checks once those pass, and close a ticket (`done`) or cancel any item (`canceled`) only with explicit approval and [verified completion](../verification-and-evidence.md#completion-criteria) or approved cancellation, reading back `state`, `state_reason` and `status`.
