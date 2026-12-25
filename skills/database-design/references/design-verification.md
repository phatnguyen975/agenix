# Design Verification

## Walk Through Scenarios

Use representative operations and known edge cases to verify the guarantees at the requested scope. Start with valid inputs and known state, trace each rule and data owner through the operation, and state the expected state and result. Include relevant failure cases such as invalid input, a missing dependent, a duplicate key, forbidden access, or deletion and restoration.

For concurrency guarantees, trace at least one conflicting interleaving and a retry where applicable. Check the allowed outcomes against the business rules. For physical designs, also verify the constraint, atomic predicate, lock, or other mechanism that prevents invalid outcomes across all relevant writers.

Check applicable read guarantees, tenant isolation, orphan handling, retention, and behavior with stale or unavailable derived data. Verify identity, time precision, and comparisons across representations. Check that failures preserve the required guarantees for copies and external effects.

For asynchronous updates, trace consumer outages, reordered changes, and recovery. If a consumer fails after applying a change but before acknowledging delivery, verify that replay preserves the result without duplicating side effects.

For deletion or visibility changes, check access cutoffs, copy removal, and protection against stale processing or restores exposing data again. Verify retained identifiers and replay windows against confirmed policy.

For physical designs, check recovery of the authoritative store separately from rebuilding derived stores. Verify that required guarantees for deletions, access revocations, and replay protection survive recovery. Identify when reads and writes may safely resume.

## Check Readiness

Verify the requested scope and sources of material rules and decisions. Check entity identity, lifecycle, ownership, authorized writers, both ends of relationships, and consistency of examples. Logical design alone requires no physical target.

For a physical result, check the store, version and applicable deployment limitations, object and field definitions, enforcement, security and lifecycle boundaries, and the traced access paths. Check that identifiers and references resolve and that indexes or special mechanisms have a workload or integrity reason. Apply both branch checks when a combined design uses both models.

- Relational SQL uses the [SQL readiness checks](sql/design-workflow.md#verify-the-sql-model).
- Document NoSQL uses the [document readiness checks](nosql/design-workflow.md#verify-the-document-model).

Check that required fields and material decisions are complete and template prompts are removed. Use consistent identifiers across diagrams, rules, object definitions, and checks.

## Describe the Evidence

Separate design walkthroughs from conclusions checked against engine documentation and checks actually executed. When a runtime check is called for and an isolated store is available, use synthetic or approved data and record the engine, version, relevant topology or test role, input, and result. For performance claims, use representative data and actual plans or measurements, and keep untested indexes and capacity assumptions provisional.

For a saved document, read it back to confirm the expected structure, links, and decision or review status. After a correction, repeat the affected scenarios and report material limitations and pending checks so the implementer can reproduce or finish verification.
