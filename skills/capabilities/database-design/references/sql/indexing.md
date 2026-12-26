# SQL Indexing

## Evaluate Candidates

Start with actual predicates, joins, ordering, pagination, supported uniqueness, and lifecycle queries. Consider result size, selectivity, growth and write-maintenance cost. A scan can be suitable for a small table or a query returning a large proportion of rows. PostgreSQL creates indexes for primary and unique constraints, so include implicit as well as explicit coverage when comparing candidates. [PostgreSQL Constraints](https://www.postgresql.org/docs/18/ddl-constraints.html)

Evaluate referencing-side foreign-key indexes for join and child lookup paths and for parent key changes or deletion. Check engine behavior because PostgreSQL leaves this index to the design, while MySQL InnoDB creates one when a suitable index is absent. A compatible leading prefix may already serve that purpose. Check both parent-to-child and child-to-parent access for association tables where they matter. [PostgreSQL Foreign Keys](https://www.postgresql.org/docs/18/ddl-constraints.html#DDL-CONSTRAINTS-FK) · [MySQL 8.4 Foreign Keys](https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html)

## Design Keys for the Operation

For a PostgreSQL B-tree, leading equality predicates and an inequality on the first key without equality bound the portion normally scanned. Consider how the index supports sorting, including mixed directions and null placement, and verify the stable tie-breaker for keyset pagination. For a tenant-scoped order list filtered by status, `(tenant_id, status, created_at DESC, id DESC)` can match the filter and sort with `id` as the tie-breaker. PostgreSQL 18 can sometimes use a skip scan for non-leading predicates, depending on the data distribution. [PostgreSQL Multicolumn Indexes](https://www.postgresql.org/docs/18/indexes-multicolumn.html) · [Indexes and ORDER BY](https://www.postgresql.org/docs/18/indexes-ordering.html)

Compare overlapping indexes by key order, width, predicate, collation, and enforcement scope. A composite index can serve a leading-prefix lookup, while a narrower index can still be useful when its size or measured behavior justifies maintenance cost. For a partial index, check that the actual query implies the predicate at planning time, including the application's parameterized execution path. [PostgreSQL Partial Indexes](https://www.postgresql.org/docs/18/indexes-partial.html)

| Candidate             | Decision                                                                                                                                                             |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| B-tree or Hash        | Use B-tree for equality, range or ordered retrieval. Evaluate hash indexes for supported equality operations only.                                                   |
| GiST or SP-GiST       | Check operator class support for the needed range, spatial, exclusion, or specialized pattern.                                                                       |
| GIN or BRIN           | Use GIN for supported composite-value or text operators. Consider BRIN when indexed values correlate with physical block location in a large relation.               |
| Expression or Partial | Match the actual expression, collation, or predicate implication required by the planner. Put lifecycle state in a stable predicate when using an active-only index. |
| Covering              | Use included columns when a recurring projection warrants the extra size and an index-only scan is plausible for the workload.                                       |

Index methods and operator classes depend on the engine. Check restrictions, especially for specialized predicates and sorting. [PostgreSQL Index Types](https://www.postgresql.org/docs/18/indexes-types.html) · [Partial Indexes](https://www.postgresql.org/docs/18/indexes-partial.html) · [Index-Only Scans](https://www.postgresql.org/docs/18/indexes-index-only-scans.html)

## Validate the Expected Benefit

Record key order, relevant options, the associated access pattern or rule, and trade-offs. For a performance claim, compare plans and measured behavior using representative data and review whether another index covers the same work. Report unmeasured benefits as expectations. [PostgreSQL EXPLAIN](https://www.postgresql.org/docs/18/using-explain.html)
