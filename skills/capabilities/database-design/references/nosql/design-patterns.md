# Document Design Patterns

## Maintain Derived and Copied Values

Use a computed value when frequent reads would otherwise repeatedly perform expensive work. Use an extended reference when a small set of stable fields from another document is frequently read with the reference. For either pattern, specify the authoritative source, affected writers, maintenance and reconciliation, and accepted staleness. When a maintained value must be current, verify that the update mechanism can provide that guarantee or derive it at read time.

## Bound Large Related Sets

Use a subset when most reads need a consistently selected small part of a set that is also queryable in full. Define which copy is canonical, how membership and ordering are maintained, and what readers see during updates. Use an outlier strategy when a small number of aggregates exceed the usual bounded size and need an overflow collection. Define how the normal and overflow paths remain consistent or use a child collection for all records when large sets are routine.

For append-heavy series scanned in groups, compare a bounded bucket pattern to ordinary documents and any supported [native time-series type](time-series.md). Define the grouping key, maximum count and size, closure, concurrent writes and late arrivals. If important operations individually modify measurements or require distinct access and retention, test whether the bucket arrangement still meets those needs.

## Model Variants and Attributes

For variants that share identity, ownership and access, consider a single collection with an explicit discriminator. Check variant validation and which paths and indexes each variant needs. When variable attributes must be searched across documents, a bounded array of structured name-value entries can support a consistent query shape, while stable facts can retain dedicated typed fields. Define the allowed value representation per attribute and use [Match Fields in Arrays](indexing.md#match-fields-in-arrays) to check same-element predicates and multikey behavior.

## Tree Modeling

Choose a parent reference for frequent direct parent or child operations. Consider a materialized path or an ancestor array for subtree or ancestor access, with a controlled update strategy for moves. Start with bounded embedding only when the tree is small and naturally updated as one document. Check depth, cycle prevention, concurrent moves, and consistency of any copied ancestry. [MongoDB Tree Structures](https://www.mongodb.com/docs/manual/applications/data-models-tree-structures/)
