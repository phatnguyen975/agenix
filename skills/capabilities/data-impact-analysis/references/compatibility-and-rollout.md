# Compatibility and Rollout

## Compatibility

Assess each affected operation and supported version, including mixed versions during rollout and recovery. Check whether new readers can interpret old data and older readers can interpret new writes. Verify that supported writers can create and update records without losing fields or violating constraints at each stage.

| Assessment | Basis                                                                                                                       |
| ---------- | --------------------------------------------------------------------------------------------------------------------------- |
| Compatible | Existing valid data remains usable and supported operations preserve their required meaning throughout the assessed change. |
| Breaking   | Previously valid data becomes unusable or a supported operation can fail or change meaning without coordination.            |
| Unverified | Available evidence cannot establish compatibility for a particular version, population, or stage.                           |

Identify where each incompatibility arises and what coordination would address it. When proof depends on implementation, specify the check, pass criteria, and rollout step that requires it. If the assessment itself depends on a missing fact or rule, [clarify it with the user](../SKILL.md#1-establish-scope-and-resolve-ambiguities). Assess operational risk separately, since even a compatible addition can cause blocking, capacity pressure, or replication lag.

## Rollout and Recovery

Determine whether the change requires a schema migration, a [data conversion](#data-conversion), coordinated deployment, or a combination. Choose stages according to the deployment model and acceptable disruption. For each stage, identify active versions, the source of truth, permitted lag, entry and exit checks, and failure response. Mark any point where reversal becomes unsafe.

When versions must coexist, consider [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html). Adapt the sequence to the store's guarantees and explain how it addresses the identified incompatibility.

1. **Expand.** Introduce the new representation while retaining the old access paths. Establish how to capture writes and deletions from every active writer before copying data. Account for ordering, partial failure, and how to detect and repair divergence.
2. **Migrate.** Convert existing data as needed and reconcile concurrent writes. Switch consumers only when validation shows the target can serve them. Specify how to detect failures after cutover.
3. **Contract.** Retire the old representation only after verifying that supported consumers and recovery paths no longer rely on it.

Check operation duration, locking, rewrites, resource limits, and the state left by a failure on the selected engine and version. For example, a failed [PostgreSQL concurrent index build](https://www.postgresql.org/docs/current/sql-createindex.html) can leave an invalid index. Before proposing reversal, account for later dependencies and writes made since cutover. If reversal risks data loss or breaks consumers, specify a forward correction or another recovery path and how to verify it.

## Data Conversion

Establish which records need conversion and why the others remain valid. Distinguish the value returned for existing records, defaults for future writes, and physical rewrites. For example, [PostgreSQL](https://www.postgresql.org/docs/current/ddl-alter.html) distinguishes adding a column with a default from changing an existing column's default.

- **Eligibility.** Check for missing, null, invalid, duplicate, or unrepresentable values before tightening rules or changing types. Use the confirmed policy for collisions, exclusions, and rejected records to determine which values to retain.
- **Mapping.** Specify a deterministic transformation and its precision or encoding limits. For key or partition changes, preserve identity and references and explain how lookups work during the transition.
- **Backfill.** Define batching, checkpoints, and safe retries where needed. Prevent stale copies and retries from overwriting newer values, restoring deleted data, or duplicating effects.
- **Acceptance.** Compare source and target at a consistent point or reconcile intervening writes. Check identities, transformed values, and invariants, since matching counts can hide errors. Account for rejected records and discrepancies before enforcing constraints, switching reads, or retiring data.
