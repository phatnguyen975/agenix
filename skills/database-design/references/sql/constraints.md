# SQL Constraints

## Select Enforcement

Use target-engine constraints where they reliably express the business rule. Assign an authoritative write path and conflict strategy when enforcement requires multiple statements, rows, or services. Check validation and authorization independently. [PostgreSQL Constraints](https://www.postgresql.org/docs/18/ddl-constraints.html)

| Rule                            | Candidate Enforcement                                                                                                         |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Required fact or same-row value | `NOT NULL` and `CHECK` as applicable                                                                                          |
| Identity or scoped uniqueness   | Primary key, unique constraint, or a partial unique index for a qualifying subset                                             |
| Required reference              | Foreign key with applicable nullability and lifecycle actions                                                                 |
| State transition                | Conditional write or a trigger that validates old and new state                                                               |
| Cross-row invariant             | Declarative constraint when expressible, otherwise a [concurrency-safe protocol](transactions.md#choose-a-conflict-mechanism) |

## Primary Keys and Uniqueness

Declare the identifying key for each table and preserve alternate business keys that the domain requires. Choose key scope, collation, and null equality explicitly. PostgreSQL treats nulls as distinct by default and supports `NULLS NOT DISTINCT` from version 15 when they must compare equal for uniqueness. Verify that any reused constraint is enforced and covers the rows to which the rule applies. [PostgreSQL Unique Constraints](https://www.postgresql.org/docs/18/ddl-constraints.html#DDL-CONSTRAINTS-UNIQUE-CONSTRAINTS) · [PostgreSQL CREATE TABLE](https://www.postgresql.org/docs/18/sql-createtable.html)

## Foreign Keys

Reference a primary key or another eligible unique key. For an ordinary PostgreSQL foreign key, the referenced columns must match a non-deferrable primary or unique constraint or a qualifying non-partial unique index. Use a stable full-scope reference key when active-only uniqueness controls key reuse and references must survive deactivation. Choose deletion and update actions from the relationship lifecycle. [PostgreSQL CREATE TABLE](https://www.postgresql.org/docs/18/sql-createtable.html)

Check match semantics for composite keys. PostgreSQL `MATCH SIMPLE` skips the check when any component is null, while `MATCH FULL` requires every component to be non-null and matching or all components to be null. For an optional project reference `(tenant_id, project_id)` with a required `tenant_id`, `MATCH SIMPLE` can represent absence through a null `project_id`. Test both an absent reference and a present reference in the wrong tenant. [PostgreSQL CREATE TABLE](https://www.postgresql.org/docs/18/sql-createtable.html)

In PostgreSQL, `NO ACTION` permits checking at the deferred boundary for a deferrable foreign key, while `RESTRICT` prevents the action without that deferral. Confirm that `SET NULL` preserves required columns and `SET DEFAULT` leaves a valid reference or permitted absence. For example, on deletion a column list for `SET NULL` can leave `tenant_id` intact while setting the optional `project_id` to null where supported. [PostgreSQL Foreign Keys](https://www.postgresql.org/docs/18/ddl-constraints.html#DDL-CONSTRAINTS-FK)

## Row Checks and Deferral

Use `CHECK` for row-local rules such as `end_at > start_at`. A result of null satisfies a PostgreSQL check, so require the needed columns separately. PostgreSQL assumes the check remains valid for the same row values, which rules out using mutable external state as authoritative enforcement. A check of the resulting row cannot inspect the prior state of a transition.

Defer a constraint only when a valid atomic change needs transient intermediate states, such as a coordinated key swap. PostgreSQL supports deferrable primary key, unique, exclusion, and foreign key constraints, with `CHECK` and `NOT NULL` checked immediately. For an upsert, verify that the selected arbiter is eligible. PostgreSQL accepts only non-deferrable constraints and unique indexes as arbiters, and `ON CONFLICT DO UPDATE` requires a unique arbiter. [PostgreSQL CREATE TABLE](https://www.postgresql.org/docs/18/sql-createtable.html) · [PostgreSQL INSERT](https://www.postgresql.org/docs/18/sql-insert.html#SQL-ON-CONFLICT)

## Temporal and Exclusion Constraints

Use an exclusion constraint for a rule such as rejecting overlapping booking ranges for the same resource. In PostgreSQL, compare the resource key for equality and the range for overlap, and use a predicate if only active rows participate. A GiST operator class for the scalar equality column may require `btree_gist`. Select range bounds, nullability, and empty-range behavior explicitly. [PostgreSQL Range Constraints](https://www.postgresql.org/docs/18/rangetypes.html#RANGETYPES-CONSTRAINT) · [PostgreSQL CREATE TABLE](https://www.postgresql.org/docs/18/sql-createtable.html) · [PostgreSQL btree_gist](https://www.postgresql.org/docs/18/btree-gist.html)

PostgreSQL 18 also supports temporal keys using `WITHOUT OVERLAPS` and temporal references using `PERIOD`. The referenced key uses `WITHOUT OVERLAPS`, and matching parent periods must together cover the entire child period. `NO ACTION` is the supported referential action for temporal foreign keys in PostgreSQL 18. Check supported range types and partition constraints before selecting a temporal key. [PostgreSQL CREATE TABLE](https://www.postgresql.org/docs/18/sql-createtable.html)

## Triggers

Use a trigger for rules that need transition context or cannot be expressed declaratively, and define its timing, events and failure behavior. A trigger reading other rows needs the same concurrency analysis as an application write, even if checking can be deferred. Use a durable post-commit handoff for required external actions. See [Transactions](transactions.md).

## Generated Columns

Use a generated column for a supported deterministic row-local expression. PostgreSQL 18 supports stored and virtual generated columns and defaults to virtual. It restricts the expression to immutable functions and adds restrictions on types and functions for virtual columns. Check indexing and replication support for the selected form and engine. [PostgreSQL Generated Columns](https://www.postgresql.org/docs/18/ddl-generated-columns.html)
