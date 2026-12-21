# Writing Good Tests

## Write a Behavior-Focused Test

Write each test around one observable behavior. Set up the conditions that matter, exercise the behavior through the selected interface, and assert its outcome and any related invariants. Name the test for the scenario in the project's vocabulary.

- Derive the expected value, property, error, or effect independently from the code under test. Use an explicit example, an independent calculation, or a separate reference model backed by the behavior source.
- Assert results that distinguish correct behavior from plausible failures. Check the relevant error and condition, and assert effect order or count when the contract requires it. Use numeric tolerances only where the behavior permits approximation.
- Keep relevant inputs and expected outcomes visible in or beside the test. Share routine setup and split cases when a helper would hide important differences. Use snapshots only when the output is part of the contract and reviewers can interpret the differences.
- Keep assertions stable across behavior-preserving changes. Check persisted state when persistence is the guarantee. For user flows, check the visible result and any additional state required by the behavior.
- Use [controlled test data](#control-test-data-and-execution) for inputs that affect reproducibility, [parameterized cases](#parameterized-cases) for shared assertion shapes, and [test doubles](#choose-and-verify-test-doubles) for specific isolation needs.

## Parameterized Cases

Group cases that share setup, action, and assertion shape. Keep concrete inputs and independently justified expected outcomes visible. Give each case a label that lets readers match runner output to the case in the test list. Use separate tests when the cases require different actions, checks, or prerequisites.

## When a Test Passes Before Implementation

Confirm the intended case ran and its assertion would detect a relevant defect. Strengthen a weak assertion and rerun the case, or record why a redundant case can be omitted. For a reported bug, check the reproduction conditions and keep any unresolved gap visible. When a passing case verifies behavior the implementation already supports, record it as existing-behavior coverage and continue with applicable checks and review for that case.

## Control Test Data and Execution

Give each case independent state and clean up resources it owns. Control inputs such as clocks, randomness, identifiers, ordering, and shared data when they affect the result. For asynchronous work, wait for an observable completion signal or poll a meaningful condition with a bounded timeout.

When a result varies across runs, capture the failing input, seed, timing, or order and investigate the uncontrolled condition. Treat a passing retry as another observation and record unresolved instability when it affects the evidence.

## Choose and Verify Test Doubles

Use real collaborators where their execution is deterministic, isolated, and appropriate for the scope. Use a double when the test must control an otherwise impractical condition or observe an outward effect. Keep the dependency that implements the guarantee real when the check is meant to establish the behavior of that dependency.

| Need                                                 | Double      | Example                                                                                                    |
| ---------------------------------------------------- | ----------- | ---------------------------------------------------------------------------------------------------------- |
| Supply a controlled result or error                  | Stub        | A clock returns a fixed time or a provider reports a decline                                               |
| Exercise interactions with state over multiple calls | Fake        | An in-memory repository supports a write followed by a read                                                |
| Observe an outward effect                            | Spy or Mock | Record a published message for later assertions, or set a specific expectation before invoking the subject |
| Satisfy an unused parameter                          | Dummy       | Pass a placeholder for an argument irrelevant to the current scenario                                      |

Base a double on a verified contract, real sample, or provider implementation. For consequential behavior, run applicable conformance checks against both the fake and the real implementation when available. Keep real-boundary checks where the required evidence depends on the integration. Limit assertions on outward calls and payloads to interactions the contract requires.

## Review Test Sensitivity

For each materially changed behavior and each existing-behavior case kept for coverage, identify a realistic production mistake and an assertion that would expose it. Consider decisions, thresholds, calculations, errors, and side effects. For example, asserting the specific result at a threshold can catch an inclusive bound implemented as exclusive.

Trace the value, state, or effect that would result from the mistake and compare it with the exact assertion. Record the predicted detection or gap. Strengthen or add a case for a gap within the agreed scope and repeat the assessment. Raise gaps that require a scope decision.

If the project has a suitable mutation-testing tool and execution is authorized, run it in isolation and record its observed results. Investigate surviving mutants for differences in behavior within scope, missing coverage, or tool limitations. Label equivalent mutations when behavior is demonstrably unchanged. Use reasoning for relevant cases beyond tool coverage and label those conclusions as predictions.
