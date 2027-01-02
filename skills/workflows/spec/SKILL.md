---
name: spec
description: Specify a feature's behavior, acceptance criteria and applicable interfaces, data impact and web prototype.
disable-model-invocation: true
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Agenix Spec

## Purpose and Scope

Define one shared specification for all release units participating in a feature from the merged foundation and feature record. Use the same scenarios and acceptance criteria to guide applicable public interfaces, data impact and web prototypes; each invocation completes one applicable step in order.

## Invocation and Steps

Follow [Workflow Control](../../../references/workflow-control.md) to validate the request against the forms below, apply the shared rules throughout and load only the matching procedure. End every invocation with the [closing report](../../../references/workflow-control.md#interruption-and-completion).

| Invocation                     | When to Use It                                                           | Procedure                              |
| ------------------------------ | ------------------------------------------------------------------------ | -------------------------------------- |
| `spec <feature-id> behavior`   | Define observable behavior, acceptance criteria and exposure boundary.   | [Behavior](references/behavior.md)     |
| `spec <feature-id> interfaces` | Define or verify public interfaces the feature changes or consumes.      | [Interfaces](references/interfaces.md) |
| `spec <feature-id> data`       | Assess data impact, compatibility and migration needs for owned storage. | [Data](references/data.md)             |
| `spec <feature-id> ui`         | Prototype and verify feature web flows and states in real browsers.      | [UI](references/ui.md)                 |

## Shared Phase Rules

- **Readiness.** Before creating or switching branches or writing anything, verify the merged setup, product, architecture and scaffold baselines and required checks. Resolve `<feature-id>` through `docs/features/catalog.yaml` and confirm ownership and active lifecycle (neither `done` nor `canceled`) in `docs/features/<feature-id>/feature.yaml`. Run [`verify-status.py`](../../../references/verification-and-evidence.md#read-only-status-assessment) for the feature (passing `--repository` and `--evidence` via `--input` whenever `depends-on` is non-empty) and require `ready: true`, no blockers and [verified completion](../../../references/work-items.md#dependency-evaluation) for every prerequisite even when its recorded status is `done`.
- **Step order.** Determine applicability from the feature's scope, starting with `behavior`, then completing `interfaces` when applicable, and invoking `data` and `ui` separately in either order when independent (resolving any prerequisite between them first). Confirm current approval of each prerequisite from the spec branch checkpoint or merged baseline before advancing. For blocked, premature or inapplicable requests, explain why, recommend the next eligible action and stop without writing or changing branches.
- **Branch and records.** Prepare or resume one [spec branch](../../../references/git-publication.md#branches-and-pull-requests) per feature using its full ID and reuse any open spec PR. Follow the [project instructions](../../../references/project-content.md#instructions-and-settings), render feature documents under `docs/features/<feature-id>/` without authoring prompts or inapplicable sections and record approved feature deliverables in `references` of `feature.yaml`. For [amendments](../../../references/work-items.md#changes-to-approved-work), start at the earliest affected step and recheck dependent decisions.
- **Step approval.** Validate changed Markdown and `feature.yaml` files with [`validate-artifacts.py --record`](../../../references/project-content.md#artifact-validation) and present the draft, proposed record updates, decisions, evidence and limitations for human approval. Apply approval metadata and `feature.yaml` updates only after confirmation, revalidate changed files and checkpoint each approved intermediate step as a local atomic commit on the feature branch while retaining [decision evidence](../../../references/verification-and-evidence.md#evidence-and-decisions). Keep intermediate commits local unless draft publication is explicitly authorized.

### Final Applicable Step

Complete these checks in the invocation that finishes the last applicable step, even when only `behavior` applies.

1. **Validate the combined specification.** Confirm every applicable deliverable exists, verify any `ui-prototype/data/` JSON files are valid, trace requirements through scenarios and `AC-*` IDs across contracts, data impact and UI states and confirm `acceptance` in `feature.yaml` matches `spec.md`. Inspect the full diff including new files, run `validate-artifacts.py --phase spec --scope <feature-id> --baseline <full-sha>` against the current default-branch commit (after applying approved `feature.yaml` updates when only `behavior` applies) and run `--record` separately on every changed Markdown file (including root `AGENTS.md` if updated).
2. **Publish when authorized.** Recheck dependencies and present the combined candidate, verification results, limitations and proposed [publication actions](../../../references/git-publication.md#candidate-publication) for explicit approval. After confirmation (revalidating after any approved metadata or `feature.yaml` updates), commit, push and open or update the single spec PR for this feature using `.agenix/drafts/pull-requests/<feature-id>-spec.md` with `--body-file`, then post the combined [decision evidence](../../../references/verification-and-evidence.md#evidence-and-decisions) comment on that PR via `--body-file`.
3. **Verify integration.** Confirm `Artifacts Gate` and all required checks pass on the PR and any merge group. Merge under [merge and delivery](../../../references/git-publication.md#merge-and-delivery) with separate authorization for the exact PR head SHA before an agent merge, then verify the integrated files and required post-merge checks before recommending `plan <feature-id>`.
