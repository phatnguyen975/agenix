# Define Product Requirements

## Inputs and Applicability

Use `product requirements` to create or amend `docs/PRD.md` from agreed product goals and [project instructions and settings](../../../../references/project-content.md#instructions-and-settings). Verify the merged setup and required checks before writing; if the request exceeds the repository's approved scope or product boundaries, resolve `setup configure` first.

## Method

### Establish the Product Scope

Compare the request with merged `docs/project/settings.yaml`, root `AGENTS.md` and existing product evidence, resolving factual gaps directly from available sources. For a revision, trace affected obligations, journeys, feature records and downstream decisions before editing, preserving unaffected IDs, references and history under [changes to approved work](../../../../references/work-items.md#changes-to-approved-work). Use [Ideation](../../../capabilities/ideation/SKILL.md) only when materially different product directions remain viable, and [Grilling](../../../capabilities/grilling/SKILL.md) for a requested interview or several consequential choices.

### Prepare the PRD

1. **Establish coverage.** Apply [PRD Writing](../../../capabilities/prd-writing/SKILL.md) at product scope, walking each user or consuming system from starting conditions to observable outcome. Surface missing prerequisites, handoffs, failure recovery and quality constraints required for a usable product.
2. **Resolve obligations.** Make required behavior explicit and separate repository responsibilities from external dependencies and non-goals. When a choice changes scope, policy or a measurable threshold, resolve it through the [elicitation flow](../../../capabilities/prd-writing/references/elicitation-flow.md) before seeking approval.
3. **Write the document.** Prepare or resume the [product branch](../../../../references/git-publication.md#branches-and-pull-requests) before writing. Render `docs/PRD.md` in the repository language using the [PRD template](../../../capabilities/prd-writing/assets/prd-template.md#document-structure) with [stable IDs and traceability](../../../capabilities/prd-writing/references/writing-conventions.md#ids-and-traceability) for journeys, functional requirements and quality goals, and add or update the `docs/PRD.md` entry in root `AGENTS.md`.

## Outputs and Checks

1. **Verify the PRD.** Apply [PRD verification](../../../capabilities/prd-writing/SKILL.md#verification), checking every obligation against merged settings, targets and external boundaries. Note any affected feature coverage to revisit in `product features`.
2. **Validate the files.** Run [artifact validation](../../../../references/project-content.md#artifact-validation) with `--record` separately on `docs/PRD.md` and updated `AGENTS.md`, and inspect the full diff. Reserve `--phase product` for the combined baseline in `product features`.
3. **Obtain approval.** Present the draft PRD with key decisions, evidence, limitations and the intended approval metadata. After human confirmation, update the document's approval metadata, revalidate `docs/PRD.md` with `--record` and keep changes local on the product branch while retaining [decision evidence](../../../../references/verification-and-evidence.md#evidence-and-decisions) for the product PR.

## Next Action

Recommend `product features` once the PRD is approved and current. If blocked, identify the unresolved decision or prerequisite and recommend resuming `product requirements`.
