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

Establish the product requirements and feature baseline for one repository, reusing a current approved PRD for feature changes within its scope. Each invocation targets one repository and completes a single step in order.

## Invocation and Steps

Follow [Workflow Control](../../../references/workflow-control.md) to validate the request against the forms below, apply the shared rules throughout and load only the matching procedure. End every invocation with the [closing report](../../../references/workflow-control.md#interruption-and-completion).

| Invocation             | When to Use It                                                 | Procedure                                  |
| ---------------------- | -------------------------------------------------------------- | ------------------------------------------ |
| `product requirements` | Define or revise the product requirements document (PRD).      | [Requirements](references/requirements.md) |
| `product features`     | Map the approved PRD to features and verify the full baseline. | [Features](references/features.md)         |
