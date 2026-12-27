---
name: spec-writing
description: Create or revise a specification for a feature. Use to clarify observable behavior and business rules, define applicable state transitions and quality criteria, and trace requirements to concrete acceptance scenarios.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Spec Writing

## Purpose and Scope

Define the observable behavior of a feature for implementation and acceptance. Specify who or what interacts with the feature, the conditions and events that matter, and the expected outcomes. Reference external API, data, UI, domain and architecture contracts at their source, including the consequences and constraints that apply to this feature.

## Inputs

Use the supplied feature description, decisions, relevant requirements or existing spec to establish the scope and intended change. Identify the relevant sources, the decision owner and any format, notation, language or destination supplied by the caller or project. Distinguish observed behavior from agreed intent.

## Workflow

1. **Select the Format and Map Coverage.** Use the caller's format when supplied. Otherwise, keep the existing format on revision or use the project template for a new spec, falling back to the [Spec Template](assets/spec-template.md#document-structure). Map the confirmed facts and obligations to the feature's applicable coverage, including details that the selected format leaves implicit. On revision, inspect affected content and dependents, and preserve unrelated content and decisions.
2. **Resolve Material Gaps.** Use the [Elicitation Flow](references/elicitation-flow.md) for missing, unclear or conflicting evidence or decisions. Continue work unaffected by the gap and apply the [output rules](#outputs) if it remains open.
3. **Draft or Revise.** Apply the [Writing Conventions](references/writing-conventions.md) for obligations, rule ownership, IDs and traceability. Use the selected acceptance notation or default to Gherkin. Consult the [Gherkin Guidelines](references/gherkin-guidelines.md) when using Gherkin.
4. **Verify and Deliver.** Apply [Verification](#verification). When a file is requested, save it within the agreed scope and read it back. Follow the caller's reporting format or summarize the spec or path, behavior defined or changed, checks performed, review state and any pending decisions or approval.

## Outputs

Return a feature spec in the response unless a file is requested. Use the agreed format and language, defaulting to the request's language when no documentation language is set. For a file, use the supplied path, the existing path on revision or the project convention for a new spec, falling back to `docs/features/<feature-slug>/spec.md` when the project root and slug are clear. Ask when the path is unclear or belongs to another artifact, and preserve that artifact unless replacement is authorized.

Cover applicable behavior and acceptance criteria, replacing instruction placeholders with feature content. Omit inapplicable sections or mark them inapplicable with a brief reason if the format requires them. Record accepted empirical assumptions with their basis, impact if false and validation plan.

Resolve missing policies, acceptance thresholds and required contracts before finalizing. If blocked, report the gap, its impact and who can resolve it if known. Deliver incomplete content only as a requested working draft with open questions and proposed decisions. Record the actual review state and applicable revision metadata, preserve approval history, and mark the current revision approved only with the responsible human's approval.

## Verification

- Check the spec against the agreed feature boundary, current sources and applicable external contracts. Review the normal path and relevant alternate, denial, failure and recovery outcomes.
- Check that obligations are observable, assessable and defined at their authoritative source. Verify that IDs and references resolve, including incoming links on revision.
- Check [acceptance coverage](references/writing-conventions.md#acceptance-coverage) in both directions. Check applicable quality criteria and assessment methods against their sources. Review the scenarios in the selected notation. For Gherkin, use the [Quick Checklist](references/gherkin-guidelines.md#quick-checklist).
- Check completion, assumptions and review state against [output rules](#outputs). Verify format, language and destination. On a saved revision, check that unrelated content and artifacts were preserved.
