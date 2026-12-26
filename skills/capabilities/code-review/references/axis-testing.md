# Axis: Testing

Review whether checks exercise changed behavior and fail when a meaningful regression is present. Use available test code, configuration, and observed results to establish what the checks cover. Use [Finding Ownership](findings.md#finding-ownership) for independently actionable test gaps. Link related production defects to their owning findings when both fixes are needed.

## Coverage and Test Level

- Material behaviors, outcomes, side effects, state transitions, and integration contracts mapped to effective checks.
- Relevant boundaries, invalid inputs, permission cases, retries, duplicate events, partial failures, cancellation, and concurrency.
- Regression coverage for the original failure and its root cause.
- Check level suited to the claim, including unit, contract, integration, end-to-end, property-based, or manual verification where appropriate.
- Effective test discovery and CI selection, including removed, weakened, skipped, filtered, or quarantined coverage.
- Affected upgrades, migrations, and older persisted data tested at representative starting states when relevant.

## Regression Sensitivity

- Specific assertions on externally meaningful outcomes, both successful and negative.
- Realistic wrong outcomes the test must reject, such as an inverted guard, missing write, duplicate side effect, incorrect ordering, or false success after failure.
- Assertion coupling to implementation details, overbroad snapshots, permissive matchers, swallowed exceptions, and missing assertions.
- Realistic fixture states and test doubles, including boundaries bypassed by mocks.
- Awaited asynchronous assertions and explicit verification of expected failures before a test reports success.

## Reliability and Evidence

- Deterministic handling of time, randomness, test order, network, parallel workers, and mutable shared state.
- Fixture isolation and cleanup, including file, in-memory, database, and dependency state.
- Proportionate setup, understandable names, and actionable failures that distinguish setup errors from product defects.
- Verification provenance, exercised cases, and gaps hidden by aggregate coverage or configured checks. Distinguish gaps in inspected checks from coverage that could not be assessed.
- Appropriate runtime or manual evidence for browser behavior, device behavior, real integration, and performance claims that source inspection cannot establish.
