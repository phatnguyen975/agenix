---
name: test-strategy-design
description: Design, revise, or assess a risk-based test strategy. Use when deciding what to verify, where and when checks should run, or whether planned or existing checks provide the evidence a decision requires.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Test Strategy Design

## Purpose and Scope

Plan verification for a product, service, library, or feature. Cover the units in scope and their interactions in one strategy. Detailed test cases, implementation, environment setup, CI configuration, test execution, and release approval are outside this task.

## Inputs

- **Request.** Identify the scope, decision to support, constraints, and requested format or destination.
- **Test basis.** Use applicable requirements, acceptance criteria, contracts, quality targets, and known failure modes.
- **System context.** Identify owned units, public interfaces, dependencies, supported targets, and operational limits.
- **Existing work.** Inspect relevant strategy revisions, checks, tooling, results, and policies when available.

## Workflow

Base design and revision decisions on the governing requirements and available evidence. When a material choice remains unclear, ask the user, explain its impact, and recommend an option with its trade-offs. Continue independent work while waiting. Apply the answer across the strategy before resuming dependent work.

### 1. Establish Scope and Existing Coverage

Choose the task that matches the request and read linked sections only as needed. For a focused question, follow only the relevant steps and return the recommendation, rationale, and limits directly.

- **Design.** Identify the outcomes and boundaries to cover, meaningful exclusions, and existing checks worth reusing.
- **Revise.** Establish the baseline and [trace the impact of the change](references/risk-and-coverage.md#revisions-and-regression). Preserve unaffected decisions, IDs, and links.
- **Assess.** Use steps 2–5 to evaluate the existing strategy or practices. [Report findings](#outputs) without changing the strategy or filling gaps with assumed coverage.

Distinguish planned coverage from checks that exist and results actually observed. Inspect assertions or manual procedures, configuration, and available evidence before crediting coverage. If a necessary baseline is missing, request it and limit conclusions to what can be assessed.

### 2. Prioritize Risks and Define Coverage

Link each material failure to a requirement, contract, or scenario and identify who would be affected. Prioritize by impact and likelihood, using [risk assessment](references/risk-and-coverage.md#risk-assessment) when priorities compete or evidence is weak. Retain mandatory checks regardless of estimated risk. Use [coverage decisions](references/risk-and-coverage.md#coverage-decisions) to choose depth, resolve overlap, or explain residual risk.

### 3. Select Checks and Verification Boundaries

Choose the smallest boundary that exposes the failure. Add broader checks when the outcome depends on a handoff, deployment, or complete journey. Derive observable pass criteria from agreed behavior or quality targets. For informational measurements, define what to collect and how to interpret it.

Give each distinct check or suite a stable, unique ID and link it to the risks or requirements it covers. Specify the unit, boundary, scope, purpose, and method. For manual work, include the procedure, expected result, and responsible verifier.

- Use [check scope](references/test-selection.md#check-scope) to select test levels and distinguish acceptance from end-to-end coverage.
- Match [interface evidence](references/test-selection.md#interface-evidence) to the interaction or compatibility claim.
- Consult [quality concerns](references/test-selection.md#quality-concerns) for specialized checks or ambiguous outcomes.

### 4. Select Tools, Targets, and Test Environments

Map each check to its environment, supported targets, dependencies, and data needs. Prefer compatible tools already in use and record their roles, version constraints, and test locations. Distinguish tool selection from verified availability.

- [Compare tools](references/test-environments.md#tool-selection) when a choice is open or current tooling falls short.
- [Select targets and dependencies](references/test-environments.md#targets-and-dependencies) when combinations, substitutions, or access limits affect coverage.
- [Plan data and isolation](references/test-environments.md#data-and-isolation) for sensitive, shared, stateful, or timing-dependent checks.

### 5. Define Execution, Evidence, and Handoff

Classify each check as required, conditional, or informational. Specify its trigger, execution point, and evidence to retain. Identify the decision it informs and when the result is needed. Use [run conditions](references/execution-and-evidence.md#run-conditions) to clarify applicability or resolve scheduling conflicts.

Label future runs as planned. Use [results and exceptions](references/execution-and-evidence.md#results-and-exceptions) to interpret prior results, retries, skips, or missing evidence. List outstanding setup by check ID and [define readiness](references/execution-and-evidence.md#readiness-evidence) for new or changed harnesses and manual procedures.

## Outputs

For a design or revision, use the caller's format, the project's established format, or the [Test Strategy Template](assets/test-strategy-template.md), in that order. Save or present the final strategy only after all material decisions are resolved and [Verification](#verification) passes. Until then, preserve the existing strategy and provide a clearly labeled draft only if requested.

For an assessment, state the scope and sources reviewed. Prioritize findings by impact and tie each to a risk or requirement, supporting evidence, and a recommended action. Distinguish confirmed gaps from areas you could not assess.

Save only to an authorized destination and keep assessments separate from the strategy. Verify the intended document before updating it and read it back after saving. If no destination is supplied or established, return the result in the response and flag any unresolved save request.

## Verification

- Check that the final strategy consistently reflects the agreed decisions and contains no provisional choices, unanswered questions, or placeholders.
- Trace each obligation and material risk to appropriate checks or a documented, authorized exception. Identify redundant or unrelated checks.
- Follow each required check from trigger through setup, target, and boundary to observable criteria, evidence, and decision. Confirm that planned setup and manual responsibilities are explicit.
- Trace required outcomes and thresholds to their sources. Limit conclusions to the evidence for the relevant revision and environment.
- Verify that IDs are unique, references resolve, and revisions preserve unaffected coverage. Check the requested scope and format.
