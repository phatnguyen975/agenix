# Test Failures

## Identify What Failed

Verify that the intended tests ran against the expected version and locate the failure in discovery, setup, execution, assertion, or teardown. Group failures that share a diagnostic or dependency for investigation. Confirm that the same mechanism explains each case before treating them as one defect.

| Observation                          | What to Check                                                                                                                                                                                 |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A value or side effect differs       | Compare the assertion and actual behavior with the governing requirement, including edge conditions and allowed variation.                                                                    |
| Only a mock or fixture disagrees     | Verify the real collaborator's interface, data shape, lifecycle, and error behavior. Determine whether the substitute still represents them.                                                  |
| A snapshot changed                   | Inspect meaningful differences against intended output, platform assumptions, serialization, and unstable values.                                                                             |
| The result changes in a suite        | Compare selection, setup, worker count, seed, order, and shared resources. Investigate [test order](nondeterministic-failures.md#investigate-test-order) if the sequence predicts the result. |
| Execution stops before the assertion | Check discovery, imports, generated inputs, dependencies, and fixture initialization. Treat setup itself as the target only when it is the reported failure.                                  |

## Correct the Test

Use the applicable specification and approved changes to decide whether the test, implementation, or both are wrong. If the expected behavior is still ambiguous, present the conflicting evidence and obtain a decision before changing the test.

1. Compare the assertion and actual result with the requirement for the same inputs. Check whether the fixture, mock, or setup actually creates the intended conditions.
2. Correct only the faulty parts of the test within the authorized scope. If the implementation meets the requirement, verify that the revised test accepts the valid result and, where feasible, rejects a safe counterexample.
3. If the implementation also violates the requirement, confirm that the [revised test detects the implementation defect](regression-guards.md#demonstrate-sensitivity) before [applying the fix](../SKILL.md#6-apply-the-fix).
