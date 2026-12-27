---
name: prd-writing
description: Create or revise a Product Requirements Document (PRD) for a product or significant feature. Use to clarify product decisions and connect user needs, outcomes, scope, traceable product requirements and success criteria.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# PRD Writing

## Purpose and Scope

For a whole product or a significant feature, define whose problem is being solved, why it matters, what the product must deliver and how success will be judged. For a feature, identify the parent product, describe the proposed change and cite any inherited requirements. Write at the depth needed for product decisions and verification, leaving detailed feature behavior, design and implementation planning to their own artifacts.

## Inputs

Use the supplied idea, notes, evidence, proposal or existing PRD to establish the scope, relevant sources, decision owner and any applicable template, language or destination. Reuse confirmed decisions and project conventions. For a revision, work within the authorized scope and review the affected PRD content and any artifacts that depend on it.

## Workflow

1. **Map Coverage and Evidence.** Check the known information against [Coverage and Applicability](assets/prd-template.md#coverage-and-applicability). Limit a revision to affected coverage. Identify the evidence behind material claims and distinguish confirmed decisions, observations and hypotheses.
2. **Resolve Material Gaps.** Use the [Elicitation Flow](references/elicitation-flow.md) when material evidence or decisions are missing, unclear or in conflict. Continue work that the gap does not affect. Apply the [output rules](#outputs) if the gap remains unresolved.
3. **Draft or Revise.** Use the supplied format when provided. Otherwise, retain the existing format on revision or use the project template for a new PRD, falling back to the [PRD Template](assets/prd-template.md#document-structure). Apply the [Writing Conventions](references/writing-conventions.md) for requirements, success measures and references. On revision, preserve unrelated wording and approval history.
4. **Verify and Deliver.** Apply [Verification](#verification). Save only within the requested write scope and read back the saved file. Use the caller's reporting format if supplied. Otherwise report the document or path, scope, checks performed, actual review state and any pending decision or approval.

## Outputs

Provide one PRD in the agreed format and language, using the request's language as the fallback, and return it in the response unless a file is requested. For a file, use the supplied path, the existing PRD path on revision or the project convention for new files. If none applies and the project root is clear, use `docs/PRD.md` for a product or `docs/features/<feature-slug>/PRD.md` for a feature with a clear slug. Resolve an unclear destination with the caller and preserve any other artifact there until the caller chooses another path or authorizes replacement.

A complete PRD resolves open questions, states verifiable obligations and success criteria, and omits placeholders and unused headings. Record accepted empirical assumptions with their impact and validation plan, and use an agreed collection plan in place of a missing measurement baseline only when the success criterion and any mandatory acceptance thresholds are settled. If blocked, report the gap, its impact and who can resolve it if known, and deliver incomplete content only as a requested working draft that identifies open questions and proposed decisions. Record the actual review state and applicable revision metadata, marking the PRD approved only when the responsible human approves that revision.

## Verification

- Check consistency across the problem, affected users or systems, goals, scope, requirements and success criteria. Confirm that requirements fit the known constraints and account for dependency readiness. Check applicable coverage even if the document uses fewer headings.
- Apply the [Writing Conventions](references/writing-conventions.md) to requirements and success criteria. Verify that references resolve and revised identifiers and anchors remain usable. Check that material claims have a source or a clearly stated basis.
- The document satisfies the completion state reported in [Outputs](#outputs). Check the affected context for contradictions, unresolved decisions, vague obligations and copied instructions. Confirm review metadata and approval history reflect the actual revision.
- Confirm the agreed format, language and destination. If saved, verify the written content and check that unrelated artifacts and content were preserved.
