---
name: architecture
description: Design the shared architecture, engineering conventions and verification strategy for the approved product.
disable-model-invocation: true
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Agenix Architecture

## Purpose and Scope

Design the shared architecture, conventions and verification strategy in `docs/blueprint/` from the merged setup and product baseline. Each invocation completes one applicable step based on `project.types`, targets and actual ownership.

## Invocation and Steps

Follow [Workflow Control](../../../references/workflow-control.md) to validate the request against the forms below, apply the shared rules throughout and load only the matching procedure. End every invocation with the [closing report](../../../references/workflow-control.md#interruption-and-completion).

| Invocation                  | When to Use It                                                              | Procedure                                  |
| --------------------------- | --------------------------------------------------------------------------- | ------------------------------------------ |
| `architecture domain`       | Establish shared concepts, responsibilities and rules.                      | [Domain](references/domain.md)             |
| `architecture system`       | Design system boundaries, interactions and deployment where owned.          | [System](references/system.md)             |
| `architecture stack`        | Settle client design and choose supported tools and versions.               | [Stack](references/stack.md)               |
| `architecture data`         | Design shared persistence and migration policy for owned storage.           | [Data](references/data.md)                 |
| `architecture ui`           | Define shared web design and demonstrate it in real browsers.               | [UI](references/ui.md)                     |
| `architecture conventions`  | Turn approved decisions into enforceable engineering rules.                 | [Conventions](references/conventions.md)   |
| `architecture verification` | Define the test strategy and review the complete blueprint for publication. | [Verification](references/verification.md) |

## Shared Phase Rules

- **Step order and applicability.** Follow the table order; after `stack`, run `data` and `ui` in separate invocations (in either order when independent, completing any prerequisite first) and finish all applicable designs before `conventions`. If a requested step is premature or inapplicable, explain why, recommend the next eligible invocation and stop without writing.
- **Branch and baseline.** Verify the merged setup (`docs/project/settings.yaml`, root `AGENTS.md`), product baseline (`docs/PRD.md`, `docs/features/catalog.yaml`, feature records) and required checks before creating or switching to the [architecture branch](../../../references/git-publication.md#branches-and-pull-requests) or writing. Reuse the phase branch and any open PR across steps; for amendments, start at the earliest affected step and recheck downstream blueprint files.
- **Recording and validation.** Render blueprint documents in the repository language from root `AGENTS.md`, omitting inapplicable template sections and authoring prompts. Update the root `AGENTS.md` [documentation map](../../../references/project-content.md#instructions-and-settings) and validate each changed Markdown file (including `AGENTS.md`) individually with `validate-artifacts.py --record` under [artifact validation](../../../references/project-content.md#artifact-validation).
- **Approval and publication.** Present each step's draft with decisions, trade-offs, evidence, limitations and intended approval metadata. Update approval metadata only after human confirmation, revalidate changed files, checkpoint the approved step as a local atomic commit on the architecture branch while retaining [decision evidence](../../../references/verification-and-evidence.md#evidence-and-decisions), and keep intermediate commits local unless a draft PR is authorized; reserve `--phase architecture` and combined PR publication for `architecture verification`.
