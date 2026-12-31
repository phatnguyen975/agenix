---
name: scaffold
description: Turn the approved architecture into a runnable foundation with verified checks and contributor instructions.
disable-model-invocation: true
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Agenix Scaffold

## Purpose and Scope

Turn the merged architecture and verification strategy into a runnable foundation with verified operations, application CI and contributor guidance, leaving feature behavior to delivery. Each invocation completes one applicable step in order.

## Invocation and Steps

Follow [Workflow Control](../../../references/workflow-control.md) to validate the request against the forms below, apply the shared rules throughout and load only the matching procedure. End every invocation with the [closing report](../../../references/workflow-control.md#interruption-and-completion).

| Invocation              | When to Use It                                                           | Procedure                                  |
| ----------------------- | ------------------------------------------------------------------------ | ------------------------------------------ |
| `scaffold structure`    | Define release units, module boundaries, code and test locations.        | [Structure](references/structure.md)       |
| `scaffold runtime`      | Build, package and run the project skeleton.                             | [Runtime](references/runtime.md)           |
| `scaffold services`     | Provision and verify required disposable dependencies.                   | [Services](references/services.md)         |
| `scaffold tests`        | Prove test discovery, failure detection and recovery.                    | [Tests](references/tests.md)               |
| `scaffold ci`           | Connect verified checks to CI and exercise them on the draft PR.         | [CI](references/ci.md)                     |
| `scaffold instructions` | Finalize guidance, verify clean-checkout setup and publish the scaffold. | [Instructions](references/instructions.md) |

## Shared Phase Rules

- **Order and prerequisites.** Follow the table order, skipping `services` only when neither startup nor verification requires disposable dependencies. Before writing, confirm the merged setup, product and architecture baselines, required checks and approval of applicable earlier steps. For premature or inapplicable requests, explain the reason and recommend the next eligible invocation without writing.
- **Branch and scope.** After confirming prerequisites, prepare or resume one [scaffold branch](../../../references/git-publication.md#branches-and-pull-requests) for the phase. Follow the [project instructions](../../../references/project-content.md#instructions-and-settings), `docs/project/settings.yaml` and applicable files in `docs/blueprint/`. For amendments, start at the earliest affected step and recheck dependent work.
- **Implementation.** For `runtime`, `services` and `tests`, follow [Incremental Implementation](../../capabilities/incremental-implementation/SKILL.md) and its [verification checks](../../capabilities/incremental-implementation/SKILL.md#verification). Apply [TDD](../../capabilities/tdd/SKILL.md) by default to behavior and executable configuration under the approved [verification method](../../../references/verification-and-evidence.md#verification-methods). Isolate runs from production, shared resources and each other.
- **Verified operations.** Create `docs/project/environment.yaml` from the [environment template](assets/environment.yaml) in `runtime`, update it incrementally through `services`, `tests` and `ci`, and finalize it in `instructions`, validating with `validate-artifacts.py --phase scaffold` after each update. Keep secrets and machine-specific paths out of the record, and keep observed [results and decisions](../../../references/verification-and-evidence.md#evidence-and-decisions) separate from it.
- **Approval and publication.** Present the base revision, exact changes including new files, decisions, checks and limitations for human approval. Advance only when the checks required at that step pass and approval covers the current candidate, checkpointing each approved step as a local atomic commit on the scaffold branch. Keep intermediate commits local unless draft publication is authorized; reuse the draft PR from `ci` for final publication in `instructions`.
