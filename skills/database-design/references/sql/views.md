# SQL Views

## Choose a Read Model

Use a regular view for a stable query contract or a restricted projection, with query work performed on read. Use a materialized view for a repeated expensive read when storage and refresh cost are justified and the consumer can tolerate staleness. Use a maintained summary or base-table query where the required freshness, maintenance or write semantics call for it. Identify the actual consumers, predicates, sources and freshness target before choosing. [PostgreSQL CREATE VIEW](https://www.postgresql.org/docs/18/sql-createview.html)

## Specify Projection and Authorization

Define columns and types, plus any row filters, joins or grouping that affect the contract. If the view is exposed to a role, verify direct source access, view grants and applicable row policies together. PostgreSQL normally checks underlying relation permissions and row policies as the view owner, while `security_invoker` views, available from version 15, use the invoking user's permissions and policies. Define write-through behavior only when the caller needs it and the selected engine supports the view definition. [PostgreSQL CREATE VIEW](https://www.postgresql.org/docs/18/sql-createview.html)

## Plan Materialized Refresh

Identify refresh triggers, acceptable staleness, failure recovery and what readers see during refresh. Index the result for its own access paths, and account for storage, full recomputation and refresh contention. In PostgreSQL, concurrent refresh requires a populated materialized view and a qualifying unique index on plain columns covering all rows. Only one refresh of a given materialized view can run at once. [PostgreSQL REFRESH MATERIALIZED VIEW](https://www.postgresql.org/docs/18/sql-refreshmaterializedview.html)
