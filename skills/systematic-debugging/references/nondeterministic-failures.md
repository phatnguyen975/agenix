# Nondeterministic Failures

## Measure the Failure

Define the target symptom and what makes a trial valid. Specify the workload, starting state, observation window, trial count, and timeout before collecting results. Record the version, conditions, seed, test order, and actual trial counts.

### Helper Prerequisites

Both optional helpers require Python 3.11 or later and the bundled [process module](../scripts/_process.py). Replace `<skill-dir>` with the directory containing `SKILL.md` and substitute trusted project commands in the examples. Work in an authorized, isolated directory and use absolute executable paths when command resolution is uncertain. If Python is unavailable, use project tools to collect equivalent evidence.

### Repeat a Command

```text
python "<skill-dir>/scripts/repeat-run.py" --runs 30 --timeout 20 --json -- python probe.py
```

[repeat-run.py](../scripts/repeat-run.py) sets a zero-based `REPEAT_RUN_INDEX` for each invocation. Its `failure_rate` counts nonzero exits and timeouts over the runs actually executed. Report confirmed occurrences of the target symptom over valid trials separately, with reasons for exclusions. If output samples cannot distinguish causes, collect per-run verdicts before estimating a rate.

- Use `--stop-on-fail` for discovery and a fixed trial count for comparisons. In-flight runs finish after the first failure.
- Use `--parallel K` only when the load is intentional and resources are isolated or deliberately shared. Record the concurrency and compare like conditions.
- Keep sensitive data out of arguments and captured output. JSON includes the command even with `--show-failures 0`. Allow temporary disk space for captured logs.
- Set a timeout appropriate to the command and avoid runners that detach background work. After a timeout or interruption, check for leftover processes and restore clean state before trusting further trials.

## Identify the Trigger

Compare successful and failing trials under the same workload. Vary one plausible factor and record whether it changes the symptom. The [pytest discussion of flaky tests](https://docs.pytest.org/en/stable/explanation/flaky.html) gives examples of uncontrolled state and concurrency.

- **Timing and concurrency.** Trace ordering, synchronization, cancellation, and resource contention. Use a controlled schedule, event barrier, or race detector when available. Check whether parallelism or instrumentation introduces a different failure.
- **Time and randomness.** Replay the failing seed and inputs under the same clock and time zone settings. Vary them separately to identify what the regression check must preserve.
- **Shared state.** Compare isolated and reused files, ports, caches, databases, and process globals. Check setup and teardown even after a failed test.
- **Asynchronous work.** Observe the actual completion condition with a bounded wait and fresh state on each check. Use elapsed time as the assertion only for a timing requirement. Extra delays and retries can mask a race.

## Investigate Test Order

Reproduce the affected test alone and after the recorded sequence with the same runner settings. For process-local state, use the runner's ordering controls in one process. Reduce the preceding sequence while preserving order and replay the affected test after each reduction.

For state visible across processes, check the [helper prerequisites](#helper-prerequisites) and select a clean target specific to the suspected leak. [find-polluter.py](../scripts/find-polluter.py) runs candidates separately, substituting each ID for `{test}` in the runner arguments. It checks the target after each invocation and stops at the first observed change, leaving the state available for inspection.

```text
python "<skill-dir>/scripts/find-polluter.py" --tests-file order.txt --pollution-path leftover.tmp --timeout 30 -- python run_case.py "{test}"
```

- Preserve the observed order with `--tests-file` or repeated `--test` arguments. The UTF-8 list takes one ID per line, ignores blank lines and `#` comments, and preserves duplicates. Sorted matches for each `--glob` precede file entries and explicit IDs.
- Resolve the list file from the invocation directory. `--cwd` controls the runner, checker, glob base, and relative state path.
- For other state, replace the path option with a read-only checker such as `--check-command "python check_state.py" --polluted-exit-code 1`. Require 0 for clean, 1 for changed, and another code for a checker error in this example. Without the explicit code, every ordinary nonzero checker exit means changed.
- The runner's exit alone does not establish a state change. Verify the intended candidate actually ran, especially after a runner failure. A timeout or failed launch leaves the experiment inconclusive.

Confirm the candidate by replaying the sequence from clean state with and without it. Check whether the observed state causes the affected test to fail and whether earlier candidates contributed. After an authorized fix, rerun the original sequence.

## Compare Results

Prefer a controlled reproduction that forces the triggering condition. Otherwise agree on a decision rule and run budget, then match workload, environment, concurrency, and timeout across versions. Report the counts and uncertainty for each version. Treat timeouts as occurrences only when they match the target symptom.

For independent trials with a constant failure probability `p`, the probability of observing no failures in `N` trials is `(1 - p)^N`. At `p = 0.1`, this is about 4.7% over 29 trials. Shared state or correlated trials can invalidate this estimate. A clean sample alone cannot establish that the defect is gone.
