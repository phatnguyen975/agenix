# Nonrelational Data Impact

## Document Stores

Trace the changed field paths through reads, projections, partial updates, and whole-document replacements. Check scalar, object, and array shapes, cardinality, optionality, and the meanings of missing, null, empty, and default values. Verify how validators and supported clients handle existing documents and unknown fields. If shape versions must coexist, define how each is recognized, read, and updated.

- **Placement.** Consider [embedding](https://www.mongodb.com/docs/manual/data-modeling/embedding/) bounded data that is read and updated with its parent. Consider [references](https://www.mongodb.com/docs/manual/data-modeling/referencing/) for independent access, ownership, or retention. Compare contention, document size, array growth, rewrite costs, and additional lookups.
- **Integrity.** Verify which operations the selected store makes atomic, as illustrated by [MongoDB atomicity guarantees](https://www.mongodb.com/docs/manual/core/write-operations-atomicity/). For example, a target can disappear between a reference check and the write. Identify the guard, transaction, or repair needed if operations can interleave.
- **Indexes.** Check which documents and array elements contribute keys, including missing and null values. Verify how unique, sparse, partial, and multikey options interact on the selected engine. Account for key growth and write amplification.

For copies and expiring documents, check [propagation and retention](#propagation-and-retention). Follow references through deletion to identify any surviving links and the required behavior when a target disappears.

## Key-Value and Wide-Column Stores

Identify the complete key for each affected record, including partition and sort or clustering components where applicable. Check types, encoding, delimiters, ordering, uniqueness scope, and whether existing keys remain addressable. For each access path, distinguish required key components from optional conditions, such as [DynamoDB sort key conditions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.KeyConditionExpressions.html). Verify support for prefix and range queries on the selected store.

- **Access.** Identify key conditions, post-read filters, ordering, pagination, projections, and scan or fan-out requirements. For example, [DynamoDB query filters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.FilterExpression.html) do not reduce the read capacity consumed by the query.
- **Distribution.** Use workload evidence to estimate traffic per key and partition, including bursts and large values. Check for skew, hot partitions, throttling, and capacity limits even with many distinct keys.
- **Secondary indexes.** Check index keys, membership, projected values, cost, and backfill requirements. Verify read consistency for each index type, as illustrated by [DynamoDB read consistency](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html). With asynchronous updates, assess stale results and missing entries. Rechecking returned items alone cannot detect omitted records.
- **Writes.** Establish the scope of atomicity and uniqueness for items, partitions, batches, and transactions. Check how conditional writes or version checks handle competing updates. Specify how retries, resubmissions, and replay avoid duplicate effects.

Use [propagation and retention](#propagation-and-retention) for materialized views or expiry. For key changes, check [data conversion](compatibility-and-rollout.md#data-conversion) across old and new access paths.

## Propagation and Retention

Distinguish a historical snapshot from a copy that must stay current. For live copies, identify the authoritative source, propagation mechanism, permitted lag, and how to detect and repair missed, repeated, or out-of-order updates. Check the effect of deletion, archival, and replay on each retained representation.

For time to live (TTL), identify the time basis, units, expiry field, and behavior if the field is missing or invalid. Distinguish the deadline for denying access from the deadline for physical removal. Check whether records remain accessible through any read path or cache during cleanup delays. For examples of asynchronous deletion, see [MongoDB TTL](https://www.mongodb.com/docs/manual/core/index-ttl/) and [DynamoDB TTL](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html).

## Specialized Stores

For graph, time-series, vector, search, object, or event stores, identify the native unit of identity, access, and change. Consult project evidence and the product's documentation for the relevant query, consistency, partitioning, and lifecycle semantics. Determine which data is authoritative and what can be rebuilt, replayed, or reindexed. Check the effect on availability, ordering, and completeness while the change propagates.
