---
name: incremental-implementation
description: Implement scoped changes in small, verifiable increments. Use when the work benefits from frequent feedback and verification of the combined result.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Incremental Implementation

## Purpose and Scope

Use this workflow to implement work with a defined outcome through short cycles of change and verification. An increment is a manageable unit of work with an observable result you can check once its prerequisites are met. The candidate is the revision or identifiable working state being evaluated.

## Inputs

- Use the request and project instructions to establish the expected outcome, acceptance criteria, and scope of work you own. Resolve uncertainties that would change what to build or what evidence is required.
- Use the current implementation and project instructions for technical constraints and permissions. Take any supplied plan, verification requirements, prior results, and reporting format as inputs.

## Workflow

### 1. Establish the Baseline

Inspect the starting state and preserve existing user changes, including any that overlap your work. On resume, reconcile the prior record with the current implementation and requirements before relying on earlier evidence.

Identify the project's verification commands or procedures and their prerequisites. Run relevant checks that apply to the starting state and record their results as the baseline. If a baseline failure or unavailable check prevents you from evaluating affected work reliably, pause that work. Keep checks intended for a later candidate or environment pending and follow the project rules for what can proceed meanwhile.

### 2. Break Down the Work

Before editing, identify the increments needed to cover the requested outcome. For each increment, state the expected result, its prerequisites, and the checks that can demonstrate its result. Use the dependencies to determine execution order and keep the work needed to verify an outcome together. One increment is enough when the work already fits a short, verifiable cycle.

When a plan is supplied, derive the execution breakdown from its agreed outcomes, dependencies, order, and verification requirements. You can implement an item in shorter passes and check each pass as you go. Verify the full planned outcome against its acceptance criteria before marking the item complete or starting work that requires that full outcome.

Resolve missing, conflicting, or cyclic dependencies before executing affected work. Seek a decision if new information requires changing the agreed scope or plan. Keep the breakdown in the working context and update existing project records where required.

### 3. Implement the Next Eligible Increment

Select an unfinished increment whose prerequisites are supported by current evidence. Follow any required order and choose among eligible increments using the breakdown. Confirm what must be demonstrated and how before editing.

Use the verification method set by the caller or project. Apply established precedence if their instructions conflict, and obtain a decision before editing affected work if the conflict remains. If no method is specified, prefer test-first for behavior changes suited to automation and choose a method that can meet the acceptance criteria for other work.

| Method     | What to Do                                                                                                                                                                                                                                                                                                                                                                     |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Test-first | Write and run one automated test for the next behavior. Observe it fail for the expected reason before changing the implementation. If it passes initially, move on if the behavior is already verified, or correct the test to expose the gap. Make the failing test pass with a focused implementation change, then refactor as needed with tests still passing, and repeat. |
| Test-after | Set the expected result before editing. Implement, then add or update checks as needed and run the required automated checks.                                                                                                                                                                                                                                                  |
| Manual     | Set the procedure, expected result, and verifier before editing. Run applicable automated checks and authorized manual checks. Keep required judgments pending until confirmed.                                                                                                                                                                                                |

Keep edits within the increment and include the tests, configuration, or documentation it needs. Preserve existing coverage and honor applicable compatibility, exposure, and recovery requirements. If a required method or check is unavailable, record the limitation and change the requirement only with the applicable authority.

### 4. Verify, Record, and Repeat

Review the increment's diff against its scope and acceptance criteria, including relevant failure paths and unintended effects. Run its required checks and record the result using [Verification](#verification). Address in-scope failures and rerun affected checks on the corrected candidate.

Return to [Implement the Next Eligible Increment](#3-implement-the-next-eligible-increment) while authorized work is eligible. If some work is blocked, continue independent increments only when their prerequisites still hold and their results can be verified alongside the unfinished changes. Once the requested work is implemented or no eligible increments remain, check the combined result.

### 5. Check the Combined Result

Review the full diff against the requested outcome and check how the increments interact. Run outstanding regression and combined checks on the current candidate. If a combined check exposes an in-scope issue, fix it and rerun the affected increment and combined checks. If some work is unfinished, verify what the current candidate can demonstrate and record any required checks or outcomes still pending.

## Outputs

Report the implementation's actual state using the caller's format when supplied. For a conversational handoff, use the outline below and replace each `<...>` with observed results or explicit gaps. Omit inapplicable sections or details.

When delivery is requested or required, use an authorized channel once the applicable approvals are in place. Follow the granted authority and cadence for any Git or external action. If required delivery is pending, report the outstanding approval or prerequisite.

```markdown
## Implementation Handoff

### Outcome

<What was implemented, overall completion status, candidate identity when
the recipient may see it, and any delivery actions actually taken>

### Increment Results

<For each implemented or attempted increment, give its identifier or outcome,
result, and evidence or the reason it could not be verified>

### Combined Verification

<Checks performed on the reported candidate, their results, and any required
checks or judgments still pending>

### Remaining Work

<Unfinished increments or decisions, their impact on dependent work, and
the next action or prerequisite for resuming>
```

## Verification

Record the tested revision or identifiable working state, the command or procedure, relevant conditions, and the observed result. Confirm which checks actually ran and distinguish passing results, new failures, baseline failures, and checks that were skipped, could not run, or still need confirmation. Use evidence only for the behavior and boundary it actually exercises, and run checks against real components when the required evidence depends on them.

Reuse earlier results only while the relevant candidate, scope, and conditions still support them. Mark an increment or combined outcome verified only when its required checks pass and required judgments are confirmed. Use interim results to unlock dependent work only if the applicable dependency rules permit it. Report acceptance and delivery separately from verification using the required approval or delivery evidence where applicable.
