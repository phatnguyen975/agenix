# Isolation

## Locate the Divergence

Map the relevant sequence of operations across components, processes, or build stages. Compare a working and failing execution at matching boundaries, including inputs, configuration, prior state, outputs, and side effects. Check the middle of a long linear path first when a correct intermediate result genuinely excludes the earlier steps.

An unexpected output narrows the search to a boundary and its upstream influences. Check whether its inputs already violated the contract or another writer changed shared state. In asynchronous paths, correlate events by operation and causal order before interpreting log timestamps.

## Reduce the Scenario

Use [delta debugging](https://www.st.cs.uni-saarland.de/papers/tse2002/) to simplify a large input or setup while preserving the target symptom. Keep the original example for final verification and restore the same starting state before each trial.

1. Divide removable inputs, steps, or configuration differences into groups. Maintain required dependencies, ordering, and input validity.
2. Remove a group and rerun the probe. Keep the reduction only if the target symptom persists. Restore the group if the symptom disappears or the result is inconclusive.
3. Try smaller groups or individual elements when large removals fail. Recheck interactions after a successful reduction. State the reductions tried and any remaining uncertainty about minimality.

## Search History or Versions

Use bisection when a reliable probe passes at one endpoint, fails at the other, and a single transition is plausible. For intermittent failures, [establish a repeatable verdict](nondeterministic-failures.md#compare-results) before automating the search. With reversions or multiple transitions, verify adjacent states and limit the conclusion to the transition observed.

Run [Git bisection](https://git-scm.com/docs/git-bisect#_bisect_run) in an authorized isolated checkout with no active bisection. Record the starting revision and review code and commands before executing historical revisions. Start with `git bisect start <bad> <good>` and run `git bisect run <probe> [args...]`. End your session with `git bisect reset` even after interruption, then verify restoration.

- Have the probe return 0 for a verified good state, 1 for the target failure, and 125 for an untestable revision. Skip a broken build only when it prevents testing a different symptom.
- Git treats codes 1–124, 126, and 127 as bad. Translate runner errors before returning a verdict. For example, exit 2 from [repeat-run.py](../scripts/repeat-run.py) signals an invalid experiment and would mislabel the revision. Abort an invalid experiment with a code such as 128.
- Skipped revisions can leave several possible introductions. Inspect the changes and [test the mechanism](diagnosis.md#test-competing-explanations) before attributing the failure.
