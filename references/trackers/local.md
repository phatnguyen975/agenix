# Local Tracking

Store one YAML record per ticket under `docs/features/<feature-id>/tickets/<ticket-id>.yaml` using [local-ticket.yaml](../../templates/tracking/local-ticket.yaml), with tasks embedded inside the ticket record and sharing the ticket's `assignees`. The ticket branch carries progress until merge; use GitHub for PR and CI evidence without creating remote tracker issues.

## Record Selection

Resolve the feature through `docs/features/catalog.yaml` and link-only ticket mappings (`id`, `path`) in `feature.yaml`. Verify the full ID, parent, outcome, scope, dependencies and references against the authoritative sources for each stage:

| Stage              | Authoritative Sources                                                                                                                    |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Start a ticket     | Refreshed default branch, merged feature plan, matching ticket YAML and [verified prerequisites](../work-items.md#dependency-evaluation) |
| Select a task      | Approved task plan on the owned ticket branch, embedded `tasks[]` definitions and current task results                                   |
| Review a candidate | Ticket branch, implementation commits, local/manual `results` and `decisions` bound to that candidate                                    |
| Confirm delivery   | Implementation PR, tested integration tree, merged default-branch record, Git history and required CI runs                               |

Use [read-only status assessment](../verification-and-evidence.md#read-only-status-assessment) with `--repository` for PR and CI delivery evidence, reporting missing proof separately from recorded statuses. Because Git files cannot enforce a distributed lock, preserve overlapping concurrent edits and agree on one owner for reconciliation before publishing.

## Progress and Delivery

1. **Plan and record evidence.** Omit `assignees` until assigned, `tasks` until `build tasks`, `results` until checks run, `decisions` until confirmed and `cancellation` unless `status` is `canceled`. Preserve approved definitions and append new `results` and `decisions` entries without editing history.
2. **Maintain live worktree status.** Follow [live status synchronization](../work-items.md#lifecycle-and-live-status) by writing status updates directly to the owned ticket YAML in the worktree as tasks start, complete or enter `in-review` and when the ticket enters `in-review`. Never create a status-only commit or PR; commit status changes together with the next authorized update.
3. **Validate and propose completion.** Run [artifact validation](../project-content.md#artifact-validation) against the baseline before publishing any plan or ticket branch. In the implementation PR, propose `done` for the ticket and any tasks awaiting PR checks while listing all pending pre-merge and post-merge jobs.
4. **Verify after merge.** Confirm the expected ticket YAML (`status: done`) reached the default branch and satisfies all [completion criteria](../verification-and-evidence.md#completion-criteria) before unlocking dependents; report newly eligible local items immediately and persist their `ready` status with the next authorized update. On interruption, reconcile the branch, PR and merged record before repeating any update.
