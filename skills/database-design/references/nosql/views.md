# Document Views

## Choose a Read Model

Use a standard view for a stable projection over collection data, a shared pipeline, or a restricted read interface. MongoDB standard views are read-only, execute on read, and can use their sources' indexes. Search and vector index support for compatible views follows separate platform and pipeline rules. Verify who can query the view and whether they also have direct access to source data. [MongoDB Views](https://www.mongodb.com/docs/manual/core/views/)

Use a materialized read model if repeated work warrants storing derived results and the consumer allows delayed visibility. Define source of truth, projection, scope, permission boundary and serving access paths. For a costly join, re-evaluate the relationship or a [stored copy](design-patterns.md#maintain-derived-and-copied-values) if it could better serve the workload.

## Maintain Materialized Results

For MongoDB `$merge`, match the target identity fields with a unique, non-partial index using the pipeline's collation. Include all target shard-key fields in the match key for a sharded collection, and check the target version's rules for absent and null keys. `$out` replaces the target on a successful run and requires an unsharded output collection. Compare update or insert semantics, full replacement, and the target's collection limits before choosing. [MongoDB `$merge`](https://www.mongodb.com/docs/manual/reference/operator/aggregation/merge/) · [MongoDB `$out`](https://www.mongodb.com/docs/manual/reference/operator/aggregation/out/)

Define how result documents without a corresponding input are removed or hidden. Choose how to update matching documents, since MongoDB's `whenMatched: "merge"` retains target fields absent from the new result. `$merge` and `$out` run outside MongoDB transactions, and writes completed by `$merge` can survive a failed refresh. Specify refresh triggers, maximum staleness, and recovery or reconciliation after an incomplete refresh. [MongoDB `$merge`](https://www.mongodb.com/docs/manual/reference/operator/aggregation/merge/) · [Operations Allowed in Transactions](https://www.mongodb.com/docs/manual/core/transactions-operations/) · [On-Demand Materialized Views](https://www.mongodb.com/docs/manual/core/materialized-views/)

Index the materialized collection for its own access paths and verify that its privileges and field coverage preserve the source protection obligations. Use current source data or a transactionally maintained model when an operation needs visibility at source commit.
