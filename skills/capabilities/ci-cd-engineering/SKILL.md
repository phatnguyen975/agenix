---
name: ci-cd-engineering
description: Build and maintain reliable CI/CD pipelines for automated verification and safe software delivery. Use when deciding how checks should run and which results should block a merge or release.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# CI/CD Engineering

## Purpose and Scope

Ensure CI/CD pipelines run the checks each change requires and use the results to enforce merge and release policies. Focus on the stages relevant to the caller's objective and act only within the authorized scope.

## Inputs

- **Objective.** Identify the expected outcome, affected components, constraints, and authorized actions.
- **Requirements.** Establish the applicable checks and delivery conditions from the project's test strategy, release policy, and repository rules.
- **Evidence.** Inspect the effective pipeline configuration, invoked scripts, and available records for the revision or artifact in scope.

## Workflow

### 1. Establish Expected Behavior

Identify what must happen before the pipeline can report success or allow a downstream action. Trace each requirement to the [checks and jobs](references/pipeline-design.md#checks-and-jobs) that provide evidence for it. Distinguish intended behavior, configured behavior, and observed results.

Resolve gaps from project sources first. When a choice affects coverage, access, cost, or release policy and the evidence cannot settle it, explain the trade-off and ask for a decision. Continue work that does not depend on the answer.

### 2. Trace the Pipeline

Follow the relevant dependencies in execution order. Check that each stage receives the intended inputs, preserves failures, and produces evidence the next stage can use.

- **Selection.** Establish the [candidate and comparison](references/selection-and-gates.md#candidate-and-comparison). When narrowing coverage, account for [affected checks](references/selection-and-gates.md#affected-checks) across shared dependencies.
- **Execution.** Match commands to the [execution environment](references/pipeline-design.md#execution-environment). Review [trust boundaries](references/pipeline-security.md#trust-boundaries) and [access controls](references/pipeline-security.md#access-controls) before running code or granting privileges.
- **Enforcement.** Check how the [gate evaluates results](references/selection-and-gates.md#gate-evaluation) against the project's rules. Confirm provider behavior from the applicable documentation and settings. For GitHub Actions, use the [provider reference](references/github-actions.md).
- **Delivery.** Verify [artifact identity](references/delivery-and-recovery.md#artifact-identity) and [deployment controls](references/delivery-and-recovery.md#deployment-controls) before promotion. Establish the [actual target state](references/delivery-and-recovery.md#verification-and-recovery) before continuing or recovering an interrupted operation.

### 3. Evaluate the Outcome

Compare the expected outcome with the evidence. [Investigate discrepancies](references/pipeline-operations.md#diagnosis) from the first point where behavior diverges. When assessing [performance](references/pipeline-operations.md#performance), compare equivalent workloads. Qualify uncertain conclusions and identify what would confirm them.

Before acting, check what an edit, push, or rerun would trigger. For authorized changes, update the [source configuration](references/pipeline-design.md#implementation) and preserve unaffected callers and protections. Permission to configure a pipeline does not authorize changes to access rules, publication, deployment, or recovery.

## Outputs

Apply [Verification](#verification) before summarizing the work. Report what you examined or changed, the outcome, and the evidence supporting it. If a conclusion remains open, explain what is missing and how to resolve it. Match the caller's format and level of detail.

## Verification

Select the checks relevant to the caller's objective and authorized scope. Distinguish what the configuration specifies, what ran locally or on a hosted runner, and what the platform actually enforces.

- Validate the relevant configuration, expressions, dependencies, and commands with compatible tools. Exercise changed behavior in isolation where authorized.
- Check [selection and gate behavior](references/selection-and-gates.md#verification-cases) against the expected coverage. For a new or changed blocking check, [verify failure and restoration](references/pipeline-design.md#enforcement-probes).
- Confirm that the evidence applies to the intended revision, artifact, or target. Withhold conclusions that depend on missing or conflicting results.
