---
name: plan
description: Choose a feature delivery strategy and plan verifiable tickets with dependencies and integration coverage.
disable-model-invocation: true
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Agenix Plan

## Purpose and Scope

Turn a merged feature specification into a delivery strategy and independently verifiable tickets in one invocation, leaving task planning to `build`. Reuse the approved strategy when adding, amending, repairing or canceling tickets within an open feature unless its assumptions have changed.

## Invocation

Follow [Workflow Control](../../../references/workflow-control.md) to validate `plan <feature-id>` with one full feature ID and no step. End every invocation with the [closing report](../../../references/workflow-control.md#interruption-and-completion).

## Inputs and Applicability

Before creating or switching branches or writing anything, confirm the following prerequisites. If any check fails or remains unresolved, explain the blocker, recommend the next eligible action and stop.

1. **Feature and ownership.** Resolve the feature through `docs/features/catalog.yaml` on the current default branch and verify ownership of the plan, branch and ID allocation. Confirm `docs/features/<feature-id>/feature.yaml` is active (`in-progress`, `in-review` or unverified `done` needing a post-merge repair), stopping without writing if `ready`, `blocked`, `canceled` or already verified `done`. If a record declares `done` without [verified completion](../../../references/verification-and-evidence.md#completion-criteria), report the missing evidence or failed check and keep dependent work blocked.
2. **Merged specification.** Verify that the foundation and feature spec PR merged and required checks passed. Match `acceptance` in `feature.yaml` against the criteria and required integration checks in `docs/features/<feature-id>/spec.md`. Review applicable contracts, data impact and UI prototypes against `docs/project/settings.yaml`, `codebase-design.md`, `test-strategy.md` and verified operations in `docs/project/environment.yaml`.
3. **Dependencies.** Run [`verify-status.py`](../../../references/verification-and-evidence.md#read-only-status-assessment) for the feature. When `depends-on` is non-empty, pass `--repository <owner>/<repo> --evidence --input <path>` with verified UTF-8 JSON evidence. Require `ready: true` and [verified completion](../../../references/work-items.md#dependency-evaluation) of every prerequisite. Stop on any other blocker; allow only this feature's confirmed post-merge failure when planning a repair.
4. **Current plan.** Read `tracking` in `docs/project/settings.yaml` and load only the matching guide for [Local](../../../references/trackers/local.md), [GitHub Issues](../../../references/trackers/github.md) or [Jira Cloud](../../../references/trackers/jira.md). Reconcile existing mappings with the owning records, open PRs and in-flight allocations. For [changes to approved work](../../../references/work-items.md#changes-to-approved-work), confirm that the request belongs in `plan`.

## Method

Create or resume the feature's [plan branch](../../../references/git-publication.md#branches-and-pull-requests) from the merged baseline and identify any matching open PR. Use [Work Breakdown Planning](../../capabilities/work-breakdown-planning/SKILL.md) in `Flat` mode at ticket level.

### Choose or Reuse the Delivery Strategy

For additions and repairs, reuse the approved `delivery-strategy`. If its assumptions have changed, resolve the shared amendment before planning dependent work.

For a new plan, prefer one ticket when the outcome can merge safely and be verified as a unit. Otherwise split at observable outcomes, identifying owners, merge order, integration points and how to keep unfinished behavior unexposed. Allow consumers and providers to proceed in parallel against a shared contract only with independent checks and an explicit check of the real integration.

Use [Test Strategy Design](../../capabilities/test-strategy-design/SKILL.md) only for unresolved integration coverage. Route unresolved specification, contract, data or architecture conflicts to their owning workflow, and obtain human decisions on material scope, ownership or integration risks before defining affected tickets.

### Define or Revise Tickets

Apply [identity and coverage](../../../references/work-items.md#identity-and-coverage) to the full set. Define each ticket's outcome, exclusions, observable result, engineering `type`, lowercase `scope`, `priority` and source references. Map `covers` to exact acceptance and required integration check IDs, record known assignees, assign whole-feature acceptance to the ticket finishing the feature and use `depends-on` only for required ordering within the feature.

- **Additions.** Allocate new IDs, link each addition to its origin and preserve existing definitions and mappings. Reassess which ticket finishes the feature whenever the delivery set changes.
- **Post-merge repair.** Create a [linked repair ticket](../../../references/verification-and-evidence.md#post-merge-repairs) for the confirmed defect. Cover the failed checks and affected acceptance criteria within the original scope.
- **Cancellation.** Require explicit human approval to cancel an unfinished ticket. Document the reason and disposition of affected work in the local ticket or native discussion. Resolve dependency and coverage gaps with replacement work or route feature cancellation to `product features`.

### Prepare the Records

In [feature.yaml](../../../templates/feature.yaml), use `delivery-strategy` for the strategy and rationale and `tickets` for link-only mappings. Determine whether each new ticket is `ready` or `blocked` and reevaluate affected dependents.

- **Local.** Render [local-ticket.yaml](../../../templates/tracking/local-ticket.yaml) without tasks at `docs/features/<feature-id>/tickets/<ticket-id>.yaml`. Map each ticket by `id` and `path`.
- **GitHub or Jira.** Render [native-ticket.md](../../../templates/tracking/native-ticket.md) at `.agenix/drafts/issues/<ticket-id>.md` under the [private workspace rules](../../../references/project-content.md#private-workspace). Pin the parent link to the merged feature record and preflight the batch under [remote publication](../../../references/work-items.md#remote-publication). Resolve one eligible assignee account ID per Jira ticket. Keep ticket records in the tracker.

## Outputs and Checks

1. **Verify the plan.** Run the [breakdown checks](../../capabilities/work-breakdown-planning/SKILL.md#verification) across existing tickets and drafts. Trace every acceptance criterion and real integration check to non-canceled tickets and every ticket back to approved scope. Verify the dependency graph, safe merge boundaries and exposure controls against the current delivery order.
2. **Handle final cancellation.** When canceling the last open ticket, require at least one delivery, verified completion of every remaining ticket and full coverage before starting [whole-feature acceptance](../../../references/verification-and-evidence.md#completion-criteria) on this planning PR. Move the feature to `in-review` for acceptance and propose `done` (with its acceptance decision) on this PR only after local checks pass and a person accepts the integrated result.
3. **Validate the candidate.** Inspect the full diff. In local mode, run `validate-artifacts.py --phase plan --scope <feature-id> --baseline <full-sha>` against the current default branch and `--record` on any changed Markdown file under [artifact validation](../../../references/project-content.md#artifact-validation). In remote mode, verify private ticket drafts under `.agenix/drafts/issues/` against [native-ticket.md](../../../templates/tracking/native-ticket.md) without unfilled placeholders or author comments, deferring `--phase plan` to step 5.
4. **Request approval.** Recheck allocations and prerequisites. Present the strategy, tickets, coverage, evidence, limitations and proposed tracker writes, commits, push and PR for explicit approval.
5. **Publish remote tickets when applicable.** Publish authorized items in dependency order under [remote publication](../../../references/work-items.md#remote-publication) and the active tracker guide, passing UTF-8 files via `--body-file` for GitHub or UTF-8 JSON under `.agenix/scratch/` via `--input` for `jira.py`. Verify definitions, assignments, statuses and dependencies by read-back, resolve any discrepancies before inserting mappings with `id`, string `key` and `url` in `feature.yaml` and revalidate with `--phase plan` from step 3.
6. **Publish the plan.** Follow [candidate publication](../../../references/git-publication.md#candidate-publication) to commit, push and open or update the feature's single plan PR as authorized, passing the UTF-8 PR body at `.agenix/drafts/pull-requests/<feature-id>-plan.md` via `--body-file`. Record [decisions and evidence](../../../references/verification-and-evidence.md#evidence-and-decisions) on the PR, also using `--body-file` for multiline comments.
7. **Verify integration.** Confirm `Artifacts Gate` and all required PR and merge group checks pass. Follow [merge and delivery](../../../references/git-publication.md#merge-and-delivery), obtaining separate authorization for the exact PR head SHA before an agent merge. Verify the integrated plan, ticket mappings and required post-merge checks.

## Next Action

A `ready` ticket remains ineligible for `build` until its plan PR merges. After verified integration, recheck ticket dependencies and ownership and recommend `build <ticket-id> tasks` for eligible new work. If cancellation completed the feature, verify completion and report newly eligible dependents.
