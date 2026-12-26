# Axis: Implementation

Review the candidate's behavior, fit with the codebase, and compliance with applicable project rules. Apply the relevant core groups below and read extra groups only when selected by [Conditional Checks](#conditional-checks).

## Correctness and Data

- Branches, loops, recursion, state transitions, termination, fall-through, and off-by-one boundaries.
- Absent, null, empty, zero, duplicate, malformed, out-of-range, and unexpected but representable inputs.
- Arithmetic overflow, rounding, units, conversions, precision, sign, and division by zero.
- Calendar boundaries, time zones, daylight-saving changes, locale, Unicode, normalization, parsing, and serialization round trips.
- Incorrect reliance on unspecified ordering, unstable identifiers, or implicit defaults.
- Caller-visible results, side effects, timing guarantees, exception types, and return values across intended changes and behavior-preserving refactors.
- Root-cause coverage in affected paths, including the same invariant in nearby callers, alternate paths, and older persisted data.

## Failures, State, and Concurrency

- Error propagation, result handling, fallback behavior, and false success after partial failure.
- External calls with bounded deadlines, cancellation, retry limits, backoff, and safe repeat execution.
- Invariants across multi-step writes, missing transactions, partial completion, retries, duplicate delivery, and compensation or restart.
- Cleanup on success, error, early return, and cancellation for transactions, locks, subscriptions, connections, and other handles.
- Shared state, stale reads, check-then-act races, late completion, concurrent ordering, deadlocks, and lock acquisition discipline.
- Persistence constraints at the authoritative boundary, including uniqueness, nullability, references, and domain checks when applicable.

## Design and Maintainability

- Proper ownership of behavior and data, cohesive responsibilities, correct dependency direction, clear contracts, and avoidance of cyclic or hidden coupling.
- Explicit type and state boundaries, meaningful failure semantics, restrained interfaces, and invariants that callers cannot accidentally bypass.
- Repeated implementation of the same rule, inconsistent duplicate state, and missed reuse of a canonical helper or service.
- Unnecessary indirection, speculative generalization, unused options, pass-through wrappers, repeated dispatch, and extensions with no present use.
- Hard-to-follow control flow, mixed responsibilities, unclear naming or units, and values whose meaning is hidden from callers.
- Comments that explain constraints and reasoning, and documentation or examples that match actual behavior and usage.
- Unreachable code, stale exports, old compatibility shims, dead configuration, obsolete generated artifacts, and dynamic or reflective references that complicate removal.

## Project Rules and Conventions

- Applicable documented rules and approved exceptions for changed files, with mandatory obligations distinguished from advisory guidance.
- Required layout, layering, typing, testing, documentation, migrations, and release artifacts.
- Tooling suppressions, exclusions, and changes that bypass meaningful enforcement.
- Local conventions when documentation is silent, with material effects on consistency or comprehension.
- Generated files, ignore rules, and local or build artifacts under the repository's policy.

## Conditional Checks

Select the groups that match the actual change. Record any material limitation in the axis result.

| Signal                                                                                       | Checklist                                         |
| -------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| Public APIs, messages, machine-consumed CLI output, formats, defaults, or supported versions | [Compatibility](#compatibility)                   |
| Stored data, schema changes, backfills, or destructive cleanup                               | [Data Migrations](#data-migrations)               |
| Deployment, flags, settings, jobs, observability, or recovery behavior                       | [Release and Operations](#release-and-operations) |
| Manifests, lockfiles, package tools, or vendored code                                        | [Dependency Changes](#dependency-changes)         |

### Compatibility

- Affected readers, writers, consumers, versions, generated clients, and their actual reliance on shape, semantics, defaults, order, limits, side effects, and errors.
- Compatibility of public APIs, events, persisted formats, CLI flags and machine-readable output, and configuration keys.
- Intentional breaks, versioning, deprecation, consumer migration, and old and new component coexistence.

### Data Migrations

- Actual baseline schema and existing values, including duplicates, gaps, invalid legacy values, new defaults, and constraints.
- Each intermediate state during rollout, including mixed-version readers and writers, concurrent writes, and a partially applied migration.
- Restartable, bounded, idempotent, observable backfills and staged cleanup after known consumers move off the old representation.
- Rollback or forward recovery, explicit treatment of irreversibility, and retention of needed data and checkpoints. Refer workload effects to [Performance Data Access](axis-performance.md#database-and-data-access).

### Release and Operations

- Valid runtime and deployment settings, safe defaults, provisioning order, and supported environments.
- Feature-flag defaults, ownership, enablement, disablement, removal, and state or dependencies that survive rollback.
- Operational outcomes for jobs, queues, and scheduled work, with relevant telemetry, health checks, alerts, and recovery runbooks.
- Detection and diagnosis of stuck migrations, growing backlogs, incomplete rollout, and degraded dependencies.

### Dependency Changes

- Owning workspace and dependency graph, with direct, transitive, optional, development, runtime, and build changes accounted for where material.
- Need for the added dependency, acceptable alternatives, maintenance burden, platform support, and applicable license and distribution obligations.
- Release notes, breaking changes, migration steps, and downstream behavior of upgrades or removals. Version labels alone are insufficient.
- Agreement among manifests, lockfiles, package-manager version, project documentation, and CI's declared reproducible installation policy.
- Obsolete code, settings, and transitive dependencies left on removal. Refer provenance, integrity, advisories, and package execution privileges to [Software Supply Chain Failures](axis-security.md#a03-software-supply-chain-failures).
