# Relational Data Impact

## Data and Constraints

Compare affected tables, columns, and relationships with the required behavior. Inspect [queries and indexes](#queries-and-indexes) when a rule or access path changes.

- **Values.** Identify each changed field's meaning, type, precision, units, time basis, nullability, default or generation rule, and treatment of existing rows. Distinguish unknown, omitted, null, empty, and zero where they produce different outcomes.
- **Identity and relationships.** Check key stability, cardinality, optionality, and ownership. For many-to-many changes, check how the association and its uniqueness are represented. Verify referenced keys, foreign key null handling, and the effects of parent updates and deletes. Where a foreign key is infeasible, identify the alternative enforcement and repair mechanism.
- **Duplication.** Recheck functional dependencies and update anomalies when a change repeats facts. Justify storing derived values or snapshots by their access, history, or audit requirements. For mutable copies, specify the authoritative value, refresh cost, permitted lag, and repair path.
- **Uniqueness.** Define the business scope, key columns or expressions, predicate, collation, case sensitivity, and null semantics. Check for existing conflicts and trace competing inserts or updates to the same key.
- **Enforcement.** Distinguish row-local predicates from rules spanning rows or tables. Check whether the engine enforces the rule on every relevant write. For example, a [PostgreSQL check constraint](https://www.postgresql.org/docs/current/ddl-constraints.html) accepts a null result, so a positive-value check alone allows nulls.

For rules that depend on a prior read, trace how a concurrent write could invalidate that read. Prefer a declarative constraint when it enforces the full rule. Otherwise explain how isolation, locks, or conditional writes protect it, including inserts where no row yet exists. Specify the conflict outcome and retry boundary, such as retrying the entire transaction after a [PostgreSQL serialization failure](https://www.postgresql.org/docs/current/transaction-iso.html).

## Queries and Indexes

Compare existing and proposed predicates, joins, ordering, pagination, and projections. Base estimates of selectivity and read and write volume on workload evidence. Include integrity checks on updates and deletes, especially lookups of referencing rows.

- Match existing indexes to the operation by access method, ordered keys, expressions, collation, sort direction, predicate, and included columns. For example, leading equalities and the first range condition can narrow a [PostgreSQL multicolumn B-tree scan](https://www.postgresql.org/docs/current/indexes-multicolumn.html).
- Check whether an index is created automatically and whether a scan is acceptable. Before treating a shorter index as redundant because its keys match the start of another, compare uniqueness, predicates, ordering, coverage, size, and workload.
- Tie each proposed index to a query or invariant. Weigh expected benefit against write, storage, maintenance, and build costs. Check support and restrictions for partial, expression, covering, or specialized indexes.
- Distinguish a plausible access path from an inspected plan. Describe the query shape, parameter ranges, data distribution, and environment without exposing sensitive values. Require measurements for runtime claims.
