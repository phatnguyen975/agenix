---
name: build
description: Plan verifiable tasks for a ticket and implement approved changes with verification evidence.
disable-model-invocation: true
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Agenix Build

## Purpose and Scope

Define verifiable tasks for one ticket from the merged feature plan, then implement the approved work and prepare the combined result for review. Each invocation completes one step.

## Invocation and Steps

Follow [Workflow Control](../../../references/workflow-control.md) to validate the request against the forms below, apply the shared rules throughout and load only the matching procedure. End every invocation with the [closing report](../../../references/workflow-control.md#interruption-and-completion).

| Invocation                    | When to Use It                                                     | Procedure                            |
| ----------------------------- | ------------------------------------------------------------------ | ------------------------------------ |
| `build <ticket-id> tasks`     | Define or revise the ticket's tasks and verification commitments.  | [Tasks](references/tasks.md)         |
| `build <ticket-id> implement` | Implement a current, approved task plan or resume unfinished work. | [Implement](references/implement.md) |

## Shared Phase Rules

Before creating or switching branches or writing anything, verify the merged plan, ticket eligibility, ownership and requested step's inputs. If a prerequisite fails or remains unresolved, explain the blocker, recommend the next eligible action and stop.

- **Merged plan.** Resolve the feature through `docs/features/catalog.yaml` on the refreshed default branch. Confirm the plan PR merged, required checks passed and the full ticket ID appears in `docs/features/<feature-id>/feature.yaml`. Require an active feature, including an unverified `done` feature only for an approved post-merge repair.
- **Tracking.** Read `tracking` in `docs/project/settings.yaml` and load only the matching guide for [Local](../../../references/trackers/local.md), [GitHub Issues](../../../references/trackers/github.md) or [Jira Cloud](../../../references/trackers/jira.md). Match the ticket to its merged mapping and approved definition. Reconcile current progress on the owned ticket branch or in the tracker, including any existing PR and review findings.
- **Eligibility.** Run [`verify-status.py`](../../../references/verification-and-evidence.md#read-only-status-assessment) for the ticket, passing `--repository <owner>/<repo>` for remote tracking or any dependencies. When `depends-on` is non-empty, also pass verified UTF-8 JSON evidence via `--evidence --input <path>`. Require `ready: true`, no blockers and [verified completion](../../../references/work-items.md#dependency-evaluation) of every prerequisite. Stop without writing if the ticket is `canceled` or already verified `done`, and reconcile stale readiness before starting a `ready` ticket or resuming open, unmerged work in `in-progress` or `in-review`.
- **Branch and publication.** Confirm ownership of the ticket, branch and worktree, then create or resume the [ticket branch](../../../references/git-publication.md#branches-and-pull-requests). Keep `build`, `review` and `ship` on that branch, opening the implementation PR only in `ship`. Follow [candidate publication](../../../references/git-publication.md#candidate-publication) for each approved step and preserve any existing PR when correcting findings.
- **Records and evidence.** Follow the [project instructions](../../../references/project-content.md#instructions-and-settings) and [live status rules](../../../references/work-items.md#lifecycle-and-live-status). Keep [results and decisions](../../../references/verification-and-evidence.md#evidence-and-decisions) in the local ticket YAML or native parent discussion. Pass UTF-8 GitHub bodies and comments via `--body-file` or UTF-8 JSON under `.agenix/scratch/` to `jira.py` via `--input`. Confirm remote writes by read-back.
