# Pipeline Design

## Checks and Jobs

Start with the decision each check informs and when its result is needed. Identify the applicable components and targets, the command or manual procedure, the success criteria, and the evidence to retain. Reuse existing check identifiers so results can be traced to their requirements.

| Check         | Effect on the Decision                                                                            |
| ------------- | ------------------------------------------------------------------------------------------------- |
| Required      | Require a verified pass for every candidate in scope.                                             |
| Conditional   | Define when it applies and how to prove an exclusion. Enforce it as required whenever it applies. |
| Informational | Record the result for the intended audience. Keep it separate from the blocking criteria.         |

Group checks that share setup and permissions when they can report a combined result. Separate jobs that need different privileges, environments, or independent results. Run independent work in parallel where resources permit, and schedule slower checks early enough to meet the decision deadline.

## Execution Environment

Use project sources to establish the working directory, runtime, tool versions, dependency locks, and build settings. Confirm the commands work noninteractively from a clean checkout of the intended revision. If a required check lacks a working command or a responsible verifier, report the gap and its impact.

- **Targets.** Derive the execution matrix from supported environments and compatibility requirements. Preserve required combinations and justify exclusions.
- **Services.** Isolate workers and test data, apply the required setup, and bound readiness waits. Arrange cleanup of temporary resources even after a failure or cancellation.
- **Artifacts.** Identify each producer, consumer, and retention period. Transfer required outputs explicitly and reject missing, stale, or mismatched inputs.
- **Concurrency.** Set timeouts from expected workloads and service limits. Cancel superseded work only when doing so preserves required evidence and leaves shared state consistent.

## Implementation

Locate the source of the effective configuration, including generators, shared definitions, and their callers. Update generated files through the project's established process. Reuse verified project commands and keep shared logic in project scripts when local and hosted runs need the same behavior.

Trace the command through wrappers, log capture, cleanup, and result reporting. Preserve failures and isolate reports by run and attempt. For required test suites, compare the expected scope with collected, executed, and skipped tests. An empty or entirely skipped suite cannot prove required execution.

Check that existing callers still receive the expected outputs and that required check names match the enforcing rules. When replacing a gate, confirm the new result is produced and enforced before retiring the existing protection. Coordinate any rule changes with the authorized owner.

## Enforcement Probes

Use an isolated fixture or authorized candidate that exercises the real command, selection logic, and result handling. Begin with a passing case and introduce one reversible violation. Predict which assertion or rule should fail and which action it should block.

Confirm the intended check ran and its failure reached the gate. An unrelated setup error or empty test suite leaves enforcement unproven. Restore only the probe change, confirm the restored contents, and repeat the check to verify success.

For hosted evidence, record the event, revision, check identity, attempt, and outcome. Inspect the applicable protection rule and confirm that the failure blocks the action without performing it. Report enforcement as unverified if the rule or its effect cannot be observed.
