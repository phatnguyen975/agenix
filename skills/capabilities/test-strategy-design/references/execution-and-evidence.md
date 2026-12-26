# Execution and Evidence

## Run Conditions

For each conditional check, define the condition that makes it required and how to verify that the condition applies. Work backward from the decision deadline, allowing time for setup, queues, execution, review, and human confirmation.

| Execution Point                 | Suitable Feedback                                                             | Feasibility Check                                                                         |
| ------------------------------- | ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| During development              | Focused checks for the change and nearby regressions.                         | Can contributors reproduce the result with available dependencies?                        |
| Review or integration candidate | Checks that inform acceptance of the proposed change.                         | Does the check run against the intended candidate, including relevant combined changes?   |
| Post-merge or scheduled         | Integrated regressions, broader target coverage, or expensive measurements.   | Will a result exist for the relevant revision before the decision that depends on it?     |
| Deployment or release           | Checks tied to a built artifact, deployed configuration, or external service. | Can the relevant environment be exercised with authorized access and controlled exposure? |

Use smoke checks for quick feedback on essential operations before a larger run. When selecting checks by change, account for shared dependencies and specify when uncertain impact requires a broader run.

For example, a service available only after merge cannot provide required pre-merge integration evidence. Propose an earlier environment or seek a decision on the requirement. Keep the affected decision blocked until the conflict is resolved.

## Results and Exceptions

Match the required check IDs and targets to what actually ran, including selected subsets of a suite. For each result, record the criteria, tested revision or artifact, environment, target, dependency modes, outcome, and evidence source. Include relevant tool or fixture versions and any human confirmation. Reuse a result only when policy allows and the candidate, check, and relevant conditions match.

| Observation                                            | Interpretation and Action                                                                                                                                                            |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Expected checks ran and met the criteria               | Report the supported outcome and any limits on the claim.                                                                                                                            |
| An assertion or threshold failed                       | Retain the expected and observed values and the affected context. Investigate the cause before attributing it to a product defect.                                                   |
| A check was skipped or excluded                        | Verify the condition for exclusion. A passing suite can still omit a required check or target.                                                                                       |
| The runner discovered no applicable tests              | Check selection and discovery against the intended scope. A successful process exit alone cannot establish coverage.                                                                 |
| Setup failed or a dependency was unavailable           | Identify the affected checks and prerequisite to restore. Record which assertions, if any, were reached before the interruption.                                                     |
| Results disagree or a retry passes                     | Retain all attempts and conditions. Apply the retry policy and flag unexplained differences for [flakiness investigation](https://docs.pytest.org/en/stable/explanation/flaky.html). |
| Evidence is incomplete or cannot establish the outcome | Mark the conclusion as inconclusive and identify the missing observation or confirmation.                                                                                            |

State which decisions lack required evidence, even if a narrower check passed. For an authorized exception, record its scope, reason, approving authority, remaining risk, and any expiry or review condition. Keep the actual outcome visible alongside the exception.

## Readiness Evidence

Specify what the implementer must demonstrate in a clean environment using isolated, reversible probes. Keep proof that a harness detects a problem separate from product verification.

| Method                              | Evidence to Request                                                                                                                                                                          |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Test runner                         | Verify discovery of the intended tests where applicable. Show a meaningful probe passing, an intentional assertion failure detected for the intended reason, and a pass after restoration.   |
| Schema or contract validator        | Accept a known valid fixture and reject a deliberately invalid one for the expected rule under the selected version.                                                                         |
| Static analysis or structural check | Confirm the relevant scope is included. Detect a controlled violation and verify that the corrected input clears it.                                                                         |
| Performance or fitness measurement  | Verify workload generation where applicable, metric collection, and aggregation. For an agreed threshold, use controlled values below, at, and above the limit to check the comparison rule. |
| Human evaluation                    | Confirm access to the scenario and a usable procedure, expected outcome, and responsible verifier. Require the verifier's actual judgment for an observed result.                            |
