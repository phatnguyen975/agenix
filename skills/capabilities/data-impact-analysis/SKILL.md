---
name: data-impact-analysis
description: Create, revise, or review a data impact analysis. Assess how changes to schemas, reads, writes, derived values, integrity rules, or retention affect stored data and its consumers.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Data Impact Analysis

## Purpose and Scope

Assess how a proposed change affects data the system manages, including client-side storage, even when the schema stays the same. Compare the change with the baseline to identify affected consumers, dependencies, compatibility and migration risks, and verification needs. For externally managed stores, assess the published contract, provider dependencies, and effects on locally managed data. Exclude initial database design and implementation, including writing or running migrations, and leave shared designs, schemas, and environments unchanged.

## Inputs

- **Request.** Identify the change, scope, and decision to support. For revision or review, locate the analysis and its original baseline.
- **Requirements.** Locate governing behavior, ownership, constraints, supported versions, and acceptance criteria.
- **Evidence.** Gather relevant model definitions, migration history, consumer behavior, prior decisions, and known parallel changes.

## Workflow

Use only the steps and references relevant to the requested decision and its dependencies. When revising, recheck affected assumptions and conclusions while preserving unrelated content, IDs, and links. When reviewing, assess claims and coverage against the evidence without editing the analysis.

### 1. Establish Scope and Resolve Ambiguities

Identify the affected stores and their owners from the requirements and approved decisions. At any step, if a material ambiguity remains after checking the evidence, pause the affected work and ask the user immediately. For a decision, explain the options and trade-offs and recommend one when justified. For a disputed or missing fact, request the evidence needed to establish it.

While awaiting clarification, preserve the existing report and withhold the final result. Follow up only on points the reply leaves unclear. Obtain the responsible owner's approval before relying on a change to a shared rule. Apply confirmed answers to all affected conclusions, recommendations, and checks.

### 2. Establish the Baseline

Pin the supplied baseline or the relevant integrated revision and inspect the affected definitions and history. Before implementation exists, use an approved design as the baseline. Check [baseline evidence](references/baseline-reconciliation.md#baseline-evidence) for drift, conflicting sources, or deployment claims. Verify technology-specific guarantees against documentation for the selected version and configuration.

### 3. Trace Requirements to Data and Consumers

Map each material requirement to its source, operations, data, and consumers. Reuse existing IDs and name exact objects or paths when known. Trace reads, writes, derivations, copies, and deletion across applications, jobs, reports, and integrations, distinguishing transient values from stored data. If the evidence rules out any impact on locally managed data, explain why, identify any provider dependency, and proceed to [Outputs](#outputs).

### 4. Assess Fit and Propose Changes

For each operation, explain whether the baseline suffices and justify the smallest necessary change. Check access patterns, supporting keys or indexes, tenant isolation, privacy, lifecycle, and integrity under concurrent writes. Identify where each material rule is enforced and what happens on failure. For operations spanning records or stores, define transaction boundaries and how to detect and repair partial failures within the required consistency window.

- For relational stores, check [data and constraints](references/relational-impact.md#data-and-constraints) and [queries and indexes](references/relational-impact.md#queries-and-indexes) as applicable.
- For other stores, select [document](references/nonrelational-impact.md#document-stores), [key-value or wide-column](references/nonrelational-impact.md#key-value-and-wide-column-stores), or [specialized store](references/nonrelational-impact.md#specialized-stores) guidance.
- For state stored directly or derived from persisted facts, trace [state and transition effects](references/state-transition-modeling.md#state-representation).

### 5. Assess Compatibility and Plan Verification

Check [parallel changes](references/baseline-reconciliation.md#parallel-changes) for overlap and prerequisites. Assess [compatibility](references/compatibility-and-rollout.md#compatibility) for existing data and supported versions. Determine whether migration is needed and plan [rollout and recovery](references/compatibility-and-rollout.md#rollout-and-recovery) for material risks, even when the change is compatible. Define checks and observable pass criteria for each risk, including [migration verification](references/baseline-reconciliation.md#migration-verification) when applicable.

## Outputs

Complete [Verification](#verification) before delivery. Respond in chat by default and answer focused questions directly.

- **Full analysis or revision.** Follow the caller's format, the existing report, or the [Data Impact Template](assets/data-impact-template.md), in that order. Record confirmed decisions where they affect the analysis and explain their basis.
- **Review.** State the scope and prioritize findings by impact. For each finding, identify the claim or omission, evidence, consequence, and recommended action. When reviewing evidence alone, report unsupported claims and what would substantiate them without waiting for new evidence. If no issues are found, state what was checked and the limits of that conclusion.

For a requested file, use the authorized destination or the project's documentation layout and naming convention, defaulting to `data-impact.md` for a new report. Verify the target and keep reviews separate. If the destination is unclear or occupied by unrelated work, confirm a safe location with the user before writing. Read back the saved file before returning its path.

## Verification

- Trace each in-scope requirement to a conclusion or review finding. Verify the supporting sources, IDs, and dependencies.
- Check conclusions against the examined baseline, consumers, and versions. Distinguish proposals, approved decisions, integrated changes, and observed environment state.
- Verify coverage of applicable integrity, concurrency, compatibility, and recovery risks. Distinguish planned checks from observed results and their limits.
- Check for conflicting owners, dependency cycles, and unmet prerequisites. Specify the order and evidence required before dependent work proceeds.
- Confirm that the result reflects every agreed decision, fits the requested format, and contains no unanswered questions or placeholders. If a decision is missing, [clarify it with the user](#1-establish-scope-and-resolve-ambiguities) and repeat affected checks.
