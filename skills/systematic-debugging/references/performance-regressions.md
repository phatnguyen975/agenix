# Performance Regressions

## Define the Comparison

Define the affected operation, metric, units, and direction of improvement. Set the decision rule using an agreed threshold or a known-good baseline with a meaningful tolerance. A threshold violation establishes a missed target. To attribute a regression to a change, compare equivalent runs with and without it.

Match workload, data distribution and size, concurrency, hardware, resource limits, build mode, runtime, dependencies, and background load. Specify the measurement window and what setup it includes. Preserve cold-start conditions for startup measurements and allow representative warm-up for steady-state measurements.

## Measure and Locate the Cost

1. Repeat the workload on the affected version and a known-good version when available. Interleave comparable runs to reduce drift and reset state when carryover matters. Record sample counts, failures, the chosen statistic, and spread. Report percentiles only when the sample supports them.
2. Compare the difference with ordinary variation and the decision rule. When noise or unmatched conditions obscure the effect, improve the experiment or report uncertainty. Keep failed and timed-out operations visible so faster failures cannot look like an improvement.
3. Profile representative executions and compare where time or resources went. Investigate changes in work per request, allocations, I/O, lock contention, retries, query counts, or scheduling. Check whether instrumentation changes the result.
4. Test the suspected mechanism with a controlled change. A profile identifies where cost accumulates, which can be downstream from the defect causing extra work.

## Verify the Improvement

Repeat the original benchmark after cleanup, apply the decision rule, and confirm equivalent functional results. Report the before and after measurements, conditions, uncertainty, and material trade-offs in other metrics. The [Google Benchmark guide](https://google.github.io/benchmark/user_guide.html) illustrates repeated measurements and aggregate statistics.

Choose a regression check that reliably detects the measured problem. When timing is too variable for a stable check, a deterministic bound on work, such as a maximum query count, can detect the same inefficiency. Verify the effect on the original metric separately.
