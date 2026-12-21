---
name: tdd
description: Use Red–Green–Refactor for features, fixes, and other changes to executable behavior. Verify behavior-preserving refactors or derive behavior-focused test cases when only test design is requested.
metadata:
  author: phatnguyen975
  version: "1.0"
---

# Test-Driven Development

## Purpose and Scope

Use test-driven development for changes that introduce or alter executable behavior. The scope includes features, bug fixes, and behavior changes in configuration or generated artifacts. The skill also covers verification of behavior-preserving refactors and standalone design of behavior-focused test cases.

## Inputs

- **Change and behavior source.** Use the request, acceptance criteria, or governing contract to establish the intended outcome. For a bug fix, identify the reported symptom or reproduction conditions as well.
- **Project context.** Inspect the affected code or artifact and the applicable project rules. For execution, identify the available test tools, commands, and environments.
- **Existing material.** Reuse supplied test cases, verification plans, prior decisions, and records when applicable.

## Workflow

For test design alone, establish the verification context and build the test list, then apply [Verification](#verification) for design-only work. For implementation, complete the preparation and [choose the execution path](#3-execute-the-selected-path) for each part of the change. Honor the caller's verification constraints.

### 1. Establish the Verification Context

Inspect the current work and preserve existing changes. Identify the observable interface that exposes the behavior, including the relevant boundary when it depends on several components, a real dependency, or a generated result. Resolve material choices about a new public interface before making changes that commit its consumers to that interface.

Use [Test Levels](references/test-levels.md#select-the-test-scope) when scope or dependencies need a decision. Identify the relevant checks and their prerequisites. For execution, record the focused test command and any selector, related regression checks, required final checks, and their environments.

For implementation, run applicable baseline checks before editing and record the tested state, results, skips, and pre-existing failures. Record when there are no applicable baseline tests. Pause the affected work when a missing prerequisite or an existing failure prevents a trustworthy cycle. Keep checks that can only run later in the verification plan.

### 2. Build and Maintain the Test List

Identify the behaviors introduced, corrected, or at risk. Reuse supplied cases after checking them against the behavior source. Use [Test Design Techniques](references/test-design-techniques.md#choose-a-technique) to derive missing cases for boundaries, combinations of rules, state transitions, or dependency failures.

Give each case a stable ID, concrete scenario, test scope, and expected outcome with its source. Mark an unresolved expected outcome as `needs-confirmation`, state the focused question, and pause the dependent case while continuing independent authorized work.

Identify the existing behavior that must be preserved and the checks that will protect it. Add or reorder cases as evidence emerges, preserving IDs and required coverage. Obtain a decision before changing agreed behavior, expanding scope, or omitting required checks. On resume, check that recorded evidence still applies to the current candidate.

### 3. Execute the Selected Path

Use the path that matches each part of the change. If the work includes both a behavior change and a separate refactor, apply the paths in dependency order.

Establish passing checks for behavior that must be preserved before editing. Add characterization checks where coverage is insufficient and cite the observed behavior as their source.

**Behavior Change.** Work through the cases one at a time. Advance after the current case's checks and review are complete.

- **Red.** Write and run one test or parameterized case for the intended behavior using [Writing Good Tests](references/writing-good-tests.md#write-a-behavior-focused-test). Resolve compilation, discovery, and setup errors first, adding only enough scaffold to exercise a new interface. Confirm the expected assertion failure, which for a bug fix should reproduce the symptom or demonstrate its confirmed cause. If the test passes before implementation, [investigate what the pass verifies](references/writing-good-tests.md#when-a-test-passes-before-implementation).
- **Green.** After observing the expected failure, change only what the case requires. Rerun it with the same inputs and expected outcome, then run related regression checks. Correct a mistaken expectation using the behavior source and re-establish Red before implementation where possible. When comparing with a verified pre-change state after implementation, label it as a later replay.
- **Refactor.** With relevant checks passing, review the changed code and tests for clarity, duplication, and coupling. Make useful improvements in small steps and rerun affected checks after each step. If a check regresses, correct or revert the scoped edit while preserving prior work. Record the improvement or the review outcome.

**Behavior-Preserving Refactor.** Change the structure in small steps and rerun relevant checks after each step. Resolve any regression before continuing. Use the behavior-change path for a defect being fixed, with the intended behavior as the test expectation.

For either path, record observations as they occur with the case ID, tested state, and any command, selector, exit status, and relevant output. Finish with [Verification](#verification) against the resulting candidate.

## Outputs

Maintain one working test list for cases, decisions, and evidence. Reuse the caller's record or prepare the [Test List Template](assets/test-list-template.md#document-structure) when a default format is useful. For a small change the record can stay in the conversation. Create a separate file at an authorized destination when the task calls for one.

- **Test design.** Deliver ordered cases with expected outcomes, sources, appropriate scope, and unresolved questions or coverage gaps. Present decisions first when review is needed and make the full affected cases available. On revision, identify material changes and their effect on coverage.
- **Implementation.** Deliver the changed code or artifact, tests, and the actual verification results. Summarize the outcome, final commands and results, relevant baseline failures, approved exclusions, and outstanding checks. Point to per-case evidence in the test list.

## Verification

For design-only work, verify the case sources, scenarios, scope, and coverage, and identify any open decisions. Report what was designed and any checks still needed to establish executable evidence. For implementation, also apply the checks below.

- Confirm every required behavior has a meaningful check, or record the gap, its impact, and its disposition. Keep unmet required checks visible, including checks that run only in CI.
- Check the record against the actual runs. Confirm meaningful Red and Green for newly driven behavior, passing before-and-after evidence for refactoring, and truthful provenance for already-supported behavior or tests added after implementation.
- Review [Test Sensitivity](references/writing-good-tests.md#review-test-sensitivity) for the changed behavior and useful existing-behavior cases. Resolve material gaps within scope and label reasoned predictions and executed results distinctly.
- Run required final checks against the final candidate or reuse results that still apply to that state and satisfy freshness requirements. Confirm that the required tests ran, record skips, and compare with baseline. Report incomplete or blocked work when required evidence is missing or a required failure remains.
