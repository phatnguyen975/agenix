# Reproduction

## Choose a Probe

Start with the reported operation and define the observable difference between success and the target failure. Verify that the right test, input, code path, and version were exercised. A skipped operation or unrelated setup failure leaves that comparison inconclusive.

| Available Evidence                                 | How to Exercise the Failure                                                                                                                            |
| -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| A failing automated check                          | Run the narrow target and inspect its assertion, setup, and actual failure.                                                                            |
| A command, request, or UI action                   | Preserve the relevant input and starting state. Assert the returned value, visible change, or side effect.                                             |
| A failing input family                             | Use a bounded generator or existing property test. Save the failing example and seed so individual cases can be replayed.                              |
| A trace or incident sample                         | Reconstruct the relevant event sequence with sanitized fixtures and isolated dependencies. Identify any behavior that the substitute cannot reproduce. |
| A path inaccessible through the normal entry point | Build a small temporary harness at the nearest reachable boundary. Verify that it still exercises the suspected interaction.                           |

Reset mutable state between trials unless accumulated state is part of the trigger. In that case, reproduce the sequence that builds it up. If repetitions disagree, [measure the variation](nondeterministic-failures.md#measure-the-failure) before comparing changes.

## When Reproduction Is Blocked

Identify the missing observation and look for it in existing records before requesting access or changing the system. Choose the least intrusive method that distinguishes the target symptom from unrelated failures and record what it cannot establish.

- **Different environment.** Compare the [effective conditions](build-and-environment-failures.md#compare-environments) before requesting an authorized equivalent environment.
- **Only the operator can observe the symptom.** Supply a short sequence of actions with expected observations. Request the first differing step, actual value or error, and relevant version or timestamp, with sensitive fields removed.
- **Historical incident.** Correlate events by request or operation, version, and time. Separate facts visible in the record from behavior that would require a replay.
- **A future occurrence is needed.** Agree on the observation point, allowed fields, collection window, and removal plan before leaving any instrumentation active. Use [targeted observation](diagnosis.md#observe-the-failing-path) to distinguish the remaining explanations.
