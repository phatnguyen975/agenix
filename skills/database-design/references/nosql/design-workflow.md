# Document Design Workflow

Use this route for a physical model on a selected document store. Start with [the logical facts, relationships, and operations](../../SKILL.md#2-model-the-facts-and-operations), then confirm the engine, version, topology, and any feature settings the design depends on. Verify engine-specific behavior against the actual target when adapting examples, which primarily use MongoDB. For a focused decision, follow only the applicable steps and links.

## Choose Document Boundaries

Start from the operations that read and change the data and from the facts that must change atomically. Use [Relationships](relationships.md#choose-the-document-boundary) to choose embedding or references based on ownership, access, bounded growth, write contention, and lifecycle. For each embedded set, identify the maximum viable shape and what happens at that bound. If a set cannot be bounded from the requirements, consider independently stored members before choosing an embedded array.

Choose [tenant isolation](multi-tenancy.md) and [protection boundaries](security.md) early where co-location affects access or data ownership. Check [lifecycle requirements](data-lifecycle.md) when data, history, and copies need separate disposal or retention. If the design considers a [native time-series collection](time-series.md), check its supported operations before committing to that shape.

## Assign Enforcement and Write Behavior

Use [document conventions](conventions.md) to define physical identifiers, types, presence, and serialization. Apply [validation](validation.md) for shape and value rules on ordinary collections and specify a trusted write path where the engine or collection cannot enforce them. When data is referenced, trace existence, scope, lifecycle, and conflicting changes using [Reference Integrity](relationships.md#define-reference-integrity).

Use [Transactions](transactions.md) to choose conditional writes, an explicit cross-document conflict mechanism, or a read-consistency contract where applicable. Verify that every writer participates and that retry, replay, or deletion cannot break the rule. Revisit the model if the required atomic boundary is unavailable or the conflict mechanism creates material contention.

## Complete Access Paths

Follow each important read through filters, sorting, pagination, aggregation, and any lookup or copied value. Derive [indexes](indexing.md) from those paths and from uniqueness or retention requirements. Consult [Design Patterns](design-patterns.md) when ordinary documents leave a specific access, contention, or growth problem, or [Views](views.md) when a confirmed read interface or freshness trade-off warrants a projection.

For a sharded target, use [Sharding](sharding.md) to check targeting, distribution, and uniqueness together. If a shard key or index would change the scope of an invariant, return to the model before accepting it. Record the reason for optional mechanisms and keep workload benefits provisional until measured.

## Verify the Document Model

Apply the [shared scenario checks](../design-verification.md#walk-through-scenarios) and [record the evidence](../design-verification.md#describe-the-evidence). Use the applicable document checks below for the requested scope.

- Check serialized types, field presence, variants, array growth bounds, and worst-case document size and depth. Verify that representative examples match the stated contracts.
- Trace invalid shapes, duplicate keys, wrong-tenant access, and missing or concurrently deleted targets through their separate enforcement mechanisms. For any required atomic change, check the target collection type, actual conflict, outcome on failure, and handling of retries.
- Verify that index keys and scope match the predicates and sort order, including same-element matches, partial filters, and sharded uniqueness where relevant. Check serving paths with both common and skewed data when performance matters.
- Check the lifecycle of embedded, referenced, derived, and retained copies. Walk through expiration, restore, and replay where they affect the guarantees, including when an expired record must become invisible and when storage is actually removed.
