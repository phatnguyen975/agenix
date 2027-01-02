---
name: ship
description: Deliver a reviewed ticket through its implementation PR and verify ticket and feature completion.
disable-model-invocation: true
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Agenix Ship

## Purpose and Scope

Deliver one reviewed ticket through its implementation PR, including whole-feature acceptance when it finishes the feature, and verify post-merge ticket and feature completion. Only `ship` opens the implementation PR; route material fixes through `review` and require separate authorization for production exposure.

## Invocation

Follow [Workflow Control](../../../references/workflow-control.md) to validate `ship <ticket-id>` with one full ticket ID and no step. End every invocation with the [closing report](../../../references/workflow-control.md#interruption-and-completion).

## Inputs and Applicability

1. **Ticket and tracker.** Refresh the default branch and resolve the ticket through `docs/features/catalog.yaml` and the merged plan in `docs/features/<feature-id>/feature.yaml`. Load only the guide selected by `tracking` in `docs/project/settings.yaml` for [Local](../../../references/trackers/local.md), [GitHub Issues](../../../references/trackers/github.md) or [Jira Cloud](../../../references/trackers/jira.md). Confirm the ticket mapping, approved tasks and applicable project instructions.
2. **Delivery state.** Inspect the PR, CI and tracker history before writing or retrying any action. Stop without writing if the ticket is `canceled` or delivery is already verified complete, including feature completion when this ticket finishes the feature. For a merged PR with pending verification, skip PR publication and resume [delivery verification](#outputs-and-checks) at the last confirmed result. Otherwise verify ownership of the existing [ticket branch and worktree](../../../references/git-publication.md#branches-and-pull-requests).
3. **Review approval.** Before merge, require an `in-review` ticket with current human approval of the implementation, resolved blocking findings and passing local and manual checks. Compare the full diff with the reviewed revision, accounting for authorized evidence updates. When resuming a local `done` proposal, verify the review and ticket state immediately before the proposal, even if the PR has yet to open. Stop for a partial handoff or stale approval and route material changes to `review <ticket-id>`.
4. **Dependencies.** Run [`verify-status.py`](../../../references/verification-and-evidence.md#read-only-status-assessment) for the ticket against the merged plan on the refreshed default branch, passing `--repository <owner>/<repo>` for remote tracking or any dependencies. When `depends-on` is non-empty, also supply verified UTF-8 JSON evidence via `--evidence --input <path>`. Require `ready: true` and [verified completion](../../../references/work-items.md#dependency-evaluation) of each prerequisite; before merge, stop on any other blocker.

## Method

### Identify the Last Ticket

Refresh the plan, delivery evidence, open PRs and merge queue, excluding approved cancellations with resolved coverage and counting a repair with its original ticket as one delivery only when the repair alone prevents closure. When multiple tickets could finish the feature, reserve one for acceptance while other complete tickets merge with unfinished behavior isolated.

Complete [Whole-Feature Acceptance](references/whole-feature-acceptance.md) before publication only for the final ticket, and hold its merge until every earlier delivery is verified. Recheck merge order before merge; if it changes which ticket finishes the feature, obtain approval to withdraw the earlier feature `done` proposal and repeat acceptance on the new candidate.

### Publish the Implementation PR

1. **Prepare the records.** Verify the approved scope is covered and the exposure boundary keeps unfinished behavior inaccessible. In local mode, propose `done` in the ticket YAML for the ticket and tasks awaiting PR checks. In remote modes, keep the ticket open in `in-review` through merge. Run [artifact validation](../../../references/project-content.md#artifact-validation) with `validate-artifacts.py --phase ship --scope <ticket-id> --baseline <full-sha>` against the current default branch.
2. **Prepare the PR.** Draft the UTF-8 body at `.agenix/drafts/pull-requests/<ticket-id>.md` under the [private workspace rules](../../../references/project-content.md#private-workspace). Link the reviewed revision, scope, decisions, verification evidence, residual risks and applicable feature acceptance. Use non-closing issue references and list each pending job by its earliest stage (PR, merge group or post-merge).
3. **Publish when authorized.** Present the exact base, candidate, results and proposed Git, PR and tracker writes for explicit approval. Follow [candidate publication](../../../references/git-publication.md#candidate-publication) to commit and push any approved changes and open or update the same PR using `--body-file`. Verify the published head, base, body and issue links.

### Verify and Merge

Follow [merge and delivery](../../../references/git-publication.md#merge-and-delivery) using the configured merge method and queue policy. Require valid platform reviews and passing results for `Artifacts Gate` and all other required jobs on the current PR head. Use [CI/CD Engineering](../../capabilities/ci-cd-engineering/SKILL.md) only to resolve pipeline questions.

Verify the implementation commits, checks and human acceptance for every non-canceled task before merge. Collect [decision evidence](../../../references/verification-and-evidence.md#read-only-status-assessment) on the PR for the exact head and applicable item IDs. Close authorized eligible remote tasks, read back their transitions and confirm each required task is `done` in its owning record. Recheck the base, prerequisites and isolation before proceeding.

A person may merge directly. Obtain separate authorization for the exact PR head SHA before agent merge, queue submission or auto-merge and renew it whenever the head changes. Verify required merge group checks on the queued result. If the base or queue changes the integration, repeat affected checks and renew any affected approvals before proceeding.

## Outputs and Checks

1. **Verify integration.** Refresh the default branch and compare the merged content with the tested integration, accounting for squash or rebase and revalidating affected behavior if the integrated content differs. Verify required post-merge checks on the merged revision. When resuming a failed delivery, preserve the original failure and verify the required checks and affected acceptance scenarios on the [linked repair](../../../references/verification-and-evidence.md#post-merge-repairs).
2. **Confirm the ticket.** Verify the merged local `done` record or obtain explicit approval to close the remote ticket after delivery checks pass and read back its status. Run `verify-status.py` with `--repository <owner>/<repo> --evidence --input <path>` using [UTF-8 JSON evidence](../../../references/verification-and-evidence.md#read-only-status-assessment) for the ticket, tasks and prerequisites. Require `verified: true` for each delivery.
3. **Confirm the feature.** After all required tickets are verified, confirm the merged feature `done` record and acceptance of the integrated result. Run the same assessment for the feature using the final accepted revision and require `verified: true`.
4. **Reassess dependents.** Record [completion evidence](../../../references/verification-and-evidence.md#completion-criteria) on the PR and reevaluate direct dependents after each verified completion. Apply authorized readiness updates and obsolete branch cleanup, and report newly eligible work without starting it. Keep affected dependents and exposure blocked while evidence or tracker updates remain unconfirmed.

## Next Action

- **Before merge.** Resume `ship <ticket-id>` on the existing PR once pending reviews, checks or merge authorization complete. Route new findings to `review <ticket-id>`; for an identified fix, follow the [review decision](../review/SKILL.md#next-action) to update the same branch, repeat `review` and resume the PR.
- **After merge.** Resume `ship <ticket-id>` for incomplete verification without repeating delivery. For a confirmed defect, preserve evidence at the failed revision and recommend `plan <feature-id>`. Once the repair ticket is verified, recommend `ship <original-ticket-id>` to verify the original delivery, reconcile both PRs and tracker records and confirm the feature when all required tickets are verified.
- **After verified delivery.** Recommend newly eligible tickets or features without starting them, and route new obligations through [changes to approved work](../../../references/work-items.md#changes-to-approved-work). Require verified feature completion and separate explicit authorization for the exact target and revision or artifact before release, deployment, activation or infrastructure operations, recording the outcome and inspecting actual effects before any retry.
