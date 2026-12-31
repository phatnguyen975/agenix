---
name: setup
description: Configure shared project settings, root instructions and artifact CI, or verify contributor readiness against the merged setup.
disable-model-invocation: true
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Agenix Setup

## Purpose and Scope

Configure a project's shared baseline in one GitHub repository, or verify contributor readiness against the merged setup. Each invocation targets one repository and completes a single step.

## Invocation and Steps

Follow [Workflow Control](../../../references/workflow-control.md) to validate the request against the forms below, apply the shared rules throughout and load only the matching procedure. End every invocation with the [closing report](../../../references/workflow-control.md#interruption-and-completion).

| Invocation        | When to Use It                                                | Procedure                            |
| ----------------- | ------------------------------------------------------------- | ------------------------------------ |
| `setup configure` | Configure shared settings, root instructions and artifact CI. | [Configure](references/configure.md) |
| `setup join`      | Verify personal tools and access against the merged setup.    | [Join](references/join.md)           |
