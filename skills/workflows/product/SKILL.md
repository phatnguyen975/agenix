---
name: product
description: Define product requirements and map approved requirements, journeys and quality goals to demonstrable features.
disable-model-invocation: true
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Agenix Product

## Purpose and Scope

Establish the product requirements and feature baseline from the merged setup, reusing a current approved PRD for feature changes within its scope. Each invocation completes one step in order.

## Invocation and Steps

Follow [Workflow Control](../../../references/workflow-control.md) to validate the request against the forms below, apply the shared rules throughout and load only the matching procedure. End every invocation with the [closing report](../../../references/workflow-control.md#interruption-and-completion).

| Invocation             | When to Use It                                                 | Procedure                                  |
| ---------------------- | -------------------------------------------------------------- | ------------------------------------------ |
| `product requirements` | Define or revise the product requirements document (PRD).      | [Requirements](references/requirements.md) |
| `product features`     | Map the approved PRD to features and verify the full baseline. | [Features](references/features.md)         |

## Shared Phase Rules

- **Baseline and branch.** Verify the merged setup (`docs/project/settings.yaml`, root `AGENTS.md`) and required checks before writing, routing repository-scope or product-boundary changes back to `setup configure`. Prepare or resume one [product branch](../../../references/git-publication.md#branches-and-pull-requests) for the phase and reuse any open product PR.
- **Amendments and recording.** Write product artifacts in the repository language from root `AGENTS.md`, updating its documentation map and validating changed Markdown files individually with `--record` under [artifact validation](../../../references/project-content.md#artifact-validation). For additions, amendments or cancellations, follow [changes to approved work](../../../references/work-items.md#changes-to-approved-work) and preserve unaffected IDs, definitions and history.
- **Approval and publication.** Keep an approved PRD local on the product branch while retaining [decision evidence](../../../references/verification-and-evidence.md#evidence-and-decisions) unless a draft PR is authorized; reserve `--phase product` and combined PR publication for `product features`.
