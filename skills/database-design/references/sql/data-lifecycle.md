# SQL Data Lifecycle

## Record Audit and History

Store creation, modification and actor metadata when a requirement needs them. Identify the clock, actor attribution, and maintaining writer or trigger. A creation timestamp default does not maintain an update timestamp on later writes.

| Need                              | Candidate Representation                                                                                                             |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| Current reads plus an audit trail | Append changes to a history relation, with relevant before/after data, action, time and actor.                                       |
| Business-effective history        | Store versioned facts and validity ranges. Define corrections, overlap rules and the relevant clocks.                                |
| Replay or integration             | Store immutable domain events with stable identity, time and ordering where required.                                                |
| Uniform change monitoring         | Record common audit facts with controlled payloads. Use typed history fields when they need selective queries, joins or constraints. |

Identify whether readers require snapshots or deltas, current and historical state, and valid versus recorded time. Restrict update and delete privileges when append-only behavior is a requirement. Apply the protection and retention policy to historical values too.

## Choose Removal and Retention Behavior

Trace a lifecycle change through the affected rows, dependent keys and intended visibility. For hard deletes, choose [referential actions](constraints.md#foreign-keys) or an explicit cleanup protocol. When archiving or purging data, preserve the cross-row guarantees during transfer or removal and confirm how restore would reattach the facts.

A soft-delete flag leaves the row and its existing references in storage. When uniqueness applies only to active records, a partial unique index can encode that scope, for example on `(tenant_id, normalized_email) WHERE deleted_at IS NULL`. Define which operation has priority when restoration would collide with a reused key. [PostgreSQL Partial Indexes](https://www.postgresql.org/docs/18/indexes-partial.html)

Align scheduled removal with the confirmed retention boundary and check behavior when legal holds or dependencies prevent removing some rows. Consider [Partitioning](partitioning.md) for bulk expiry where entire partitions share the same disposition.
