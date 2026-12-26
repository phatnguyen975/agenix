# Regression Guards

## Choose the Check

A regression guard is a repeatable check that detects a return of the defect. Choose the narrowest boundary that still includes the conditions responsible for the failure. Move outward when a mock, simplified fixture, or isolated call would remove the faulty interaction.

| Failure Mechanism                                      | Suitable Check                                                                                                                                                                         |
| ------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Incorrect behavior for a specific input or state       | An automated test through the relevant public behavior, with the triggering input and an assertion on the expected result or effect.                                                   |
| Incorrect collaboration, persistence, or configuration | A focused integration or contract test with representative collaborators, data, permissions, and configuration.                                                                        |
| Packaging, deployment input, or tool invocation        | A repeatable build or executable probe that checks the affected artifact or operation.                                                                                                 |
| Timing or shared state                                 | A controlled schedule or ordered sequence that forces the conflict. Use [matched repeated trials](nondeterministic-failures.md#compare-results) when the trigger cannot be controlled. |
| Resource or performance regression                     | A representative [benchmark](performance-regressions.md#verify-the-improvement) or a validated bound on the work responsible for the regression.                                       |
| Only a person or special device can observe the result | A repeatable manual procedure with captured before and after evidence. Record the missing automation and the conditions needed to repeat it.                                           |

## Demonstrate Sensitivity

Follow project conventions and name the behavior the check protects. Isolate its state and cleanup so the check can run independently, even when it must reproduce a particular sequence. Control incidental variation while preserving the trigger.

- Confirm that the assertion detects the reported discrepancy. A setup error, swallowed failure, or empty selection can prevent the relevant path from running. Check what actually executed.
- Compare the same assertion, inputs, and relevant conditions across the unfixed and fixed states. If the check changes materially, demonstrate sensitivity again on a safe isolated copy of the unfixed state.
- For a supplied fix, compare against an identified unfixed state in isolation when available. Otherwise, report what the current checks demonstrate and leave their ability to detect the original defect unverified.
- Keep the assertion tied to the intended contract. Relaxing thresholds, removing coverage, retrying until green, or accepting new snapshots without an independent basis can conceal the original failure.
