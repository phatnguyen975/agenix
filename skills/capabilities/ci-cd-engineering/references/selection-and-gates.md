# Selection and Gates

## Candidate and Comparison

Identify the candidate the decision concerns and the revision actually tested. When a pipeline selects checks from a proposed change and tests a merged revision, record both revisions. Confirm that the selection covers the integrated result.

Use the full applicable suite unless selective execution offers a clear benefit. For change-based selection, verify the event revisions and obtain enough history to compare the entire update against the project's baseline.

| Event                               | Comparison                                                                                                                              |
| ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| Pull request                        | Compare the merge base of the event's base and head commits with the head. Account for interactions introduced by the merged candidate. |
| Merge queue                         | Compare the group's base with its combined head. Include dependencies across the group.                                                 |
| Branch update                       | Compare the revisions before and after the update, including all commits in the change.                                                 |
| Run without a reliable change range | Use the full applicable scope unless a verified baseline supports a narrower comparison.                                                |

## Affected Checks

1. Establish the complete set of checks and required variants for the event. Use the project's ownership map and dependency graph to relate independently deliverable components to their checks.
2. Collect additions, modifications, deletions, and both sides of renames. Use the old and new mappings to capture effects on consumers of removed or moved dependencies.
3. Follow reverse dependencies through all affected consumers. Include shared inputs such as build configuration, lockfiles, and contracts. Independently verify changes to the selection logic and its inputs.
4. Retain unconditional checks and justify each conditional exclusion with evidence. Consider the effect of a file on its consumers before relying on its location or label.

When history, file lists, or mappings are incomplete, expand coverage to all potentially affected checks. Run the full applicable set when the affected scope is unknown. A failed detector, invalid selection, or unknown check inventory must block the decision until a complete, trustworthy selection is available.

## Gate Evaluation

Require individual checks directly when they always run and the provider enforces their results correctly. When conditional jobs feed a single required gate, give it a stable identity and ensure it evaluates after failures and skips. Keep it independent of filters that could suppress the whole run.

Derive expected checks and variants independently of reported successes. Match each result to its candidate, source, and effective attempt under the provider's rerun rules. Confirm [actual execution](pipeline-design.md#implementation) and resolve conflicting results before accepting a pass.

| Evidence                                                          | Gate Behavior                                             |
| ----------------------------------------------------------------- | --------------------------------------------------------- |
| All required checks and applicable conditional checks passed      | Accept only the obligations covered by this gate.         |
| A conditional check was excluded                                  | Allow the skip only when the exclusion is proven.         |
| A required check failed, timed out, was cancelled, or was skipped | Block the decision and identify the unmet requirement.    |
| Work or approval is still pending                                 | Wait for the applicable result before proceeding.         |
| An informational check failed                                     | Report the failure under the project's escalation policy. |

An empty selection is valid only when a trusted evaluation accounts for every check and proves none apply. Block the decision if selection evidence or a required result is missing after the run finishes. Check independent protections separately before claiming readiness.

## Verification Cases

Derive expected outcomes from project requirements before exercising the actual selection and gate logic. Use isolated histories or fixtures and vary one condition at a time to expose the cause of an incorrect decision.

- **Coverage.** Test a change to one component, a shared dependency, and a change to the mapping. Include moves across ownership boundaries, deletions, and an unaffected component.
- **Uncertainty.** Exercise missing history, incomplete mappings, and invalid detector output. Check that uncertainty expands coverage and that detection failures block the decision.
- **Results.** Compare a valid pass and justified exclusion with missing variants, stale results, cancellations, failures, and unexpected skips. Verify that failed prerequisites cannot bypass the gate on any protected event in scope.
