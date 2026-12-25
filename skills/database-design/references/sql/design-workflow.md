# SQL Design Workflow

Use this route for the physical model of a selected relational store. Start with the [logical model and access patterns](../../SKILL.md#2-model-the-domain-and-access-patterns) and the confirmed engine, version, and applicable deployment constraints. Verify any engine-specific behavior against that target when adapting examples, which primarily use PostgreSQL. For focused work, use the sections needed for the decision and follow the links for dependencies it can affect.

## Map Facts to Relations

Use [Normalization](normalization.md#analyze-relational-facts) to derive relations and candidate keys from confirmed facts and dependencies. Select the [identifiers, types, nullability, and defaults](conventions.md) that preserve the domain's meaning. Map both ends of each [relationship](relationships.md#map-cardinality-and-ownership), including mandatory participation that requires a separate rule.

If entity ownership is tenant-scoped, choose the [isolation model and key scope](multi-tenancy.md) before fixing keys or foreign keys. Consult [Data Lifecycle](data-lifecycle.md) when history, deletion, restoration, or retention changes the shape or ownership of a fact. Use [Modeling Patterns](modeling-patterns.md) for subtypes, valid-time facts, custom ordering, or semi-structured columns, and [Hierarchy Mapping](relationships.md#map-hierarchies) for trees or graphs stored in tables.

## Make Rules Enforceable

Map each material rule to an enforceable [constraint or authoritative write path](constraints.md). Prefer declarative enforcement where the target can express the rule. Identify the exact transaction boundary and [concurrency mechanism](transactions.md) when the outcome depends on multiple writes, an earlier read, or an explicit read-isolation guarantee. Include conflict and retry behavior and revisit the table shape if it cannot support the required invariant.

Use [SQL Security](security.md) where actors, roles or sensitive fields affect the design. When access depends on a policy such as row-level security, account for the privileges and trust boundary of the actual caller. Keep access checks and constraints on the data itself explicit.

## Design Access Paths

Trace each material operation through its tables, joins, filters, order and expected result. Evaluate [indexes](indexing.md) against those paths and the indexes that enforce constraints. Compare a simpler relational query with a [stored derivation](normalization.md#evaluate-stored-derivations-and-copies) or a [read model](views.md) when the workload or read contract warrants it.

Consider [partitioning](partitioning.md) when supported by access, growth or retention requirements. Recheck keys, referential integrity, transaction behavior and maintenance after adopting a partitioning scheme or read model. Keep workload-dependent benefits provisional until measured.

## Verify the SQL Model

Apply the [shared scenario checks](../design-verification.md#walk-through-scenarios) and [record the evidence](../design-verification.md#describe-the-evidence). Use the applicable relational checks below to decide whether the result is coherent at the requested scope.

- Each proposed table has a defined identity, business-key scopes and a reason for its shape. For a full design, document the material dependencies and any trade-off in normalization or enforcement.
- Keys, null semantics, mandatory relationships and update or deletion actions align with the rules. Trace applicable negative cases for duplicate keys, missing parents, foreign keys containing nulls, and cross-tenant references.
- Validate the commit-time behavior of cross-row invariants and temporal rules. Walk through competing writes and retries using the target engine's actual constraint, locking and visibility behavior.
- Check access under the stated runtime role and the visibility or deletion behavior of any maintained copy. For partitioned structures, check that key constraints and lifecycle rules still hold across partition boundaries.
- Account for existing and implicit index coverage, parent-side maintenance, and ordered or paginated reads where relevant. Distinguish candidate plans and documented behavior from measured results.
