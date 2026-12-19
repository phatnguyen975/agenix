# Design Verification

## Walk Through Scenarios

Use representative operations and known edge cases to verify the guarantees at the requested scope. Start with valid inputs and known state, trace each rule and data owner through the operation, and state the expected state and result. Include relevant failure cases such as invalid input, a missing dependent, a duplicate key, forbidden access, or deletion and restoration.

For operations with a concurrency guarantee, trace at least one conflicting interleaving and one retry when applicable. Identify the actual constraint, atomic predicate, lock, conflict anchor, or other mechanism that stops an invalid outcome. Check that every relevant writer participates and that failure leaves consistent state, including any copies or external effects. Exercise applicable read correctness, tenant isolation, orphan handling, retention, and degradation of derived or materialized data.

For asynchronously maintained data, trace an unavailable consumer, a duplicate or reordered change, and a rebuild or restore where they affect correctness. Verify that identity, time precision, and comparisons agree across representations where consumers depend on them. If deletion or changed visibility is involved, check when access must stop, when copies are removed, and what prevents stale processing or a restore from making the data visible again. Keep requirements such as permissible retained identifiers and replay windows unresolved until the governing policy is known.

Check recovery of the authoritative store and rebuild of any derived store separately. Where correctness depends on an acknowledged decision such as deletion, access revocation or replay protection, verify that it survives recovery and identify the point at which affected reads or writes may safely resume.

## Check Readiness

Confirm that the artifact matches its requested scope and cites the source of material rules and decisions. Check that logical entities have defined identity, lifecycle, and ownership, relationships state both ends, and examples match their definitions. A logical result can be complete while physical decisions remain open outside its scope.

For a physical result, check the store, version and applicable deployment limitations, object and field definitions, enforcement, security and lifecycle boundaries, and the traced access paths. Check that identifiers and references resolve and that indexes or special mechanisms have a workload or integrity reason. Apply both branch checks when a combined design uses both models.

- Relational SQL uses the [SQL readiness checks](sql/design-workflow.md#verify-the-sql-model).
- Document NoSQL uses the [document readiness checks](nosql/design-workflow.md#verify-the-document-model).

If a project format requires information still unresolved, state who can resolve it and which decision depends on it. Remove template prompts from the delivered artifact and keep an open material decision visible in a provisional design. Use stable names and references across diagrams, rules, object definitions and checks.

## Describe the Evidence

Separate design walkthroughs from conclusions checked against engine documentation and checks actually executed. When a runtime check is called for and an isolated store is available, use synthetic or approved data and record the engine, version, relevant topology or test role, input, and result. For performance claims, use representative data and actual plans or measurements, and keep untested indexes and capacity assumptions provisional.

For a saved document, read it back to confirm the expected structure, links, and decision or review status. After a correction, repeat the affected scenarios and report material limitations and pending checks so the implementer can reproduce or finish verification.
