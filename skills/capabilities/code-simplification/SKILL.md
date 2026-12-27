---
name: code-simplification
description: Simplify code with passing tests for the affected behavior. Use for a focused refactor that makes code easier to understand while preserving observable behavior, or for a read-only assessment of such opportunities. Route bug fixes, feature changes, performance tuning, and architectural rewrites separately.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Code Simplification

## Purpose and Scope

Make a specific part of the code easier to understand and maintain while preserving its observable behavior. Use this method for a standalone request or a focused refactor within authorized implementation work. Keep the refactor distinguishable from behavior changes and follow the caller's batch and publication cadence.

For read-only work, assess opportunities, behavior risks, and prerequisites without editing. If the code is already clear or the proposed change adds more indirection or coupling than it removes, report a no-change result with the reason.

## Inputs

- The target files, functions, or change set, the clarity concern if known, and the permitted edit scope. Inspect dependent code as needed to understand the contract. Keep writes within the authorized scope and preserve existing work.
- The project conventions, supported consumers and environments, and relevant behavior or resource constraints. Identify check commands and their prerequisites from the caller, project documentation, or configuration.
- Any required output format or destination from the caller or project.

## Workflow

1. **Understand the code and record the starting state.** Inspect the existing changes, affected code, callers, and tests. Identify what users and downstream code rely on, including results, interfaces and data formats, errors and contractual messages, and when and how often effects occur. Include state or identity semantics and relevant lifecycle, timing, concurrency, or resource guarantees. Use history or contracts to resolve unclear intent.
2. **Choose the smallest worthwhile change.** Identify the readability problem, the proposed improvement, and the affected behavior. Use [Simplification Signals](references/simplification-signals.md) to find candidates or check risks. Judge the result by how easily a maintainer can follow the code and see where a future change belongs. Obtain authorization before widening the edit scope.
3. **Establish the baseline before editing.** Inspect what existing tests assert about the affected behavior, including relevant boundary and failure paths. Run those tests on the current candidate, including any authorized implementation changes already present. Repeat for newly affected behavior. Record applicable baseline build, lint, and type-check results. If coverage is missing, relevant tests fail, or verification prerequisites are unavailable, stop the affected edit and report the gap. Diagnose inconsistent results before relying on a pass. Adding characterization coverage or fixing failures needs separate authorization.
4. **Apply one coherent transformation at a time.** Record its starting state and keep coordinated edits together when needed for consistency, such as an internal rename and its dependent uses. Keep test assertions and expected behavior intact. Use a mechanical refactoring tool only if its effect is understood and its diff stays in scope. Inspect the diff and run the relevant checks before continuing.
5. **Recover from a failed check or a worse result.** Stop the sequence and inspect the cause. Reverse only the unsuccessful transformation after comparing the current contents with its recorded changes. Preserve earlier verified changes and pre-existing or concurrent work, including any staged edits. Re-run the relevant checks on the resulting state. If the change cannot be isolated or safely reversed, stop writes and report which changes remain and which checks are unresolved.

## Outputs

Summarize the changes or findings, verification evidence, and remaining gaps. For a full report, use the caller's format or the [Code Simplification Template](assets/code-simplification-template.md) and default to chat. Save a file only when requested or required, using the specified authorized path or, if none is specified, a unique OS temporary subdirectory that meets access and retention needs. Name the temporary report `code-simplification-<scope-slug>.md` using lowercase ASCII letters, digits, and hyphens for the slug. Resolve destination or overwrite conflicts with the caller before writing, then read the saved report back and share its path.

## Verification

- **Behavior:** Review the combined diff against the relevant observable contract. Use test results alongside semantic inspection, especially when evaluation order, side effects, failure paths, or resource handling could change.
- **Checks:** Run applicable final tests, build, lint, and type checks when earlier results no longer cover the final candidate. Identify the actual candidate, command or inspection, and outcome. Report failures and required checks that could not run. Apply the recovery step if a final check exposes a regression.
- **Scope and clarity:** Check that the final code is easier to follow, related uses are consistent, and the diff preserves unrelated work. Look for new unreachable branches, accidental dependencies, and lost error handling. A verified no-change result is valid when the assessment finds no worthwhile safe simplification.
