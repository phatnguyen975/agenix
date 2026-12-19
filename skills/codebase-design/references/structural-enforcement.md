# Structural Enforcement

## Select an Enforcement Mechanism

Describe the observable behavior or edge that would violate the governing rule. Prefer a reliable language, package, or build boundary where it expresses the rule, and use analysis or review for coverage it cannot supply. Verify feasibility before naming a tool or claiming coverage in a particular stack.

| Needed Evidence                                                    | Candidate Mechanism                                                              |
| ------------------------------------------------------------------ | -------------------------------------------------------------------------------- |
| Private APIs or build targets reject unauthorized use              | Language, package, or target visibility, with a bypass check where relevant      |
| Source edges or build declarations obey an allowlist or cycle rule | Static analysis or an architecture test over the selected graph                  |
| Supported callers remain compatible                                | Public API verification, downstream builds, or consumer/provider contract checks |
| Generated files match their owning inputs                          | Regeneration and comparison with tracked artifacts                               |
| Responsibilities or names fit agreed conventions                   | Focused review with an accountable reviewer and an observable criterion          |

A CI job runs a mechanism and can enforce its result when configured to block. Ownership metadata can route reviewers, and required approval depends on the host's actual policy. Native visibility also has a defined scope. For example, Bazel target visibility governs target dependencies at analysis time. [GitHub Code Owners and Branch Protection](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners#codeowners-and-branch-protection) · [Bazel Target Visibility](https://bazel.build/concepts/visibility#target-visibility)

## Record the Control

Use the project's stable identifiers or `EN-xx` for a documented check, review criterion, or explicit gap. Link a documented rule to the controls that cover it. A control can cover several rules when its scope is explicit, and a rule can need multiple mechanisms.

Record the rule, paths or graph queried, responsible owner, run or review stage, and expected response to a violation. State whether the mechanism is active, planned, or unavailable, and whether active results are blocking or advisory where applicable. For a gap, record what is uncovered and the evidence or action needed to close it.

## Manage Existing Violations

When introducing enforcement into a codebase with violations, capture an exact baseline of existing cases with responsibility and resolution criteria. Identify each case at the granularity of the rule, such as a forbidden source-to-target import or module edge. Configure and verify rejection of new or expanded violations, including a new case in an already affected area. Review changes to the baseline and remove entries as cases are resolved.

For an import-level rule, for example, a check can baseline an existing import of `orders/internal` from `checkout/legacy` and reject an import from a different source path. For an approved exception, exercise a case within its permitted scope and a comparable case outside that scope.

## Verify Coverage and Results

For graph-based checks, use the [dependency model](dependency-rules.md#define-the-dependency-model) to confirm mapping, direction, direct or transitive reach, and artifact coverage. Account for relevant generated, dynamic, or cross-language edges that the checker cannot see. Report the affected path or edge and the governing rule when a check fails.

For a new or changed check, exercise both compliant and violating inputs where execution is available. For an existing check, run it within the authorized scope or cite applicable evidence for the examined revision.

Use `Passed` or `Failed` when execution established the outcome, `Not Run` when execution was omitted or deferred, and `Blocked` when a missing prerequisite prevented a needed check. Mark a reported past run as `Unverified` when its evidence is unavailable. Include scope and evidence or reason, and keep the execution result separate from the mechanism's implementation status.
