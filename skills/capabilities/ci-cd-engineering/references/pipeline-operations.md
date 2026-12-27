# Pipeline Operations

## Diagnosis

Preserve the original evidence before retrying a run. Identify the event, revision, attempt, expected result, and effective configuration. Compare the failing path with a known working run where available, starting at the first point where observed behavior diverges from expectations.

- **Scheduling.** Confirm that the event should start the workflow. Check filters, permissions, concurrency, queue state, and the identity of any missing check.
- **Execution.** Compare the command, inputs, toolchain, runner, and services. Reproduce the failure in isolation where safe. For intermittent failures, vary timing, execution order, shared state, or resource pressure independently.
- **Reporting.** Trace the exit status and reports through dependent jobs to the [gate](selection-and-gates.md#gate-evaluation). Check for stale evidence, incomplete test discovery, and failures hidden by wrappers or cleanup.

Test the most plausible cause with the smallest observation that distinguishes it from alternatives. Verify a correction against the original failure and related behavior. When reproduction is unavailable, separate confirmed observations from hypotheses and identify the evidence needed to resolve them.

Retry only when the operation is safe to repeat and another attempt can test a hypothesis or correction. For interrupted deployments, [reconcile the target state](delivery-and-recovery.md#verification-and-recovery) first. Bound retries and stop on repeated failure or uncertain side effects. A passing retry alone cannot establish the cause.

## Performance

Choose a measure tied to the project's goal, such as time to actionable feedback, total duration, or runner cost. Separate queue time, setup, execution, and artifact transfer. Measure the longest chain of dependent jobs alongside total resource use to identify where a change could help.

| Bottleneck           | Change to Consider                                                                            | Evidence to Compare                                                                             |
| -------------------- | --------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Repeated setup       | Cache reproducible inputs using keys that reflect platform, toolchain, and dependency state.  | Cold and warm runs, invalidation after input changes, and a clean run without a cache.          |
| Serial execution     | Remove unnecessary dependencies and parallelize independent work.                             | Wall time, contention, queue delay, and total runner cost.                                      |
| Uneven test duration | Distribute tests using measured durations.                                                    | Expected and executed test identities across all shards, including retries and missing reports. |
| Unrelated work       | Select [affected checks](selection-and-gates.md#affected-checks) using verified dependencies. | Coverage of shared inputs, fallback behavior, and gate results.                                 |
| Large transfers      | Reduce duplicate uploads and unused artifact contents.                                        | Downstream inputs, transfer time, and retained diagnostic evidence.                             |

Vary one factor at a time across repeated runs. Keep other conditions comparable, including the workload, revision, runner capacity, and cache state. Account for sample size and variability. Confirm equivalent coverage, failure detection, and access controls before claiming an improvement. Label unmeasured benefits as estimates.
