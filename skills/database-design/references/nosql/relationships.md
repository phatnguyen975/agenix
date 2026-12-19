# Document Relationships

## Choose the Document Boundary

Evaluate which facts are read and written together, owned by the same entity, and governed by the same access and lifecycle rules. Embed values when the resulting document remains bounded and co-access or single-document atomicity justifies the grouping. Prefer references for independently accessed, shared, independently governed, or unbounded entities. Check that an important secondary operation still has a viable data path. [MongoDB Embedding](https://www.mongodb.com/docs/manual/data-modeling/embedding/) · [MongoDB References](https://www.mongodb.com/docs/manual/data-modeling/referencing/)

Estimate the worst-case encoded size from field values, keys, and embedded counts, and check the engine's size and nesting limits. Ordinary MongoDB BSON documents have a 16 MiB limit and allow at most 100 levels of nesting. Set an enforceable bound with headroom and define what writers do when they reach it. Use a child collection for members that can grow without a defensible bound, or a bounded [Subset or Outlier Pattern](design-patterns.md#bound-large-related-sets) when a split is justified by the workload. [MongoDB BSON Document Limits](https://www.mongodb.com/docs/manual/reference/limits/#bson-documents)

| Relationship       | Candidate Mapping                                                                                                                                                                                                                       |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| One-to-One         | Embed a small owned value or use a separate document with a unique owner key when access, retention or protection differs. The unique owner key enforces at most one dependent, so give any required participation its own enforcement. |
| One-to-Many        | Embed bounded co-accessed children. For an independently growing or paginated set, store children with a parent reference and evaluate the access path and any supporting index.                                                        |
| Many-to-Many       | Use an association document when membership has attributes or both sides need independent access. Use bounded ID arrays only when clear directionality and a controlled update path justify the consistency and lookup cost.            |
| Hierarchy          | Use bounded embedding for small aggregates, or [Tree Modeling](design-patterns.md#tree-modeling) for traversal and moves across documents.                                                                                              |
| Polymorphic Target | Use a common collection if targets share identity and lifecycle. Where targets vary, use an explicit type discriminator and identifier with trusted type resolution and referential checks.                                             |

## Define Reference Integrity

Specify the target, identifier type, optionality, ownership, deletion or reassignment behavior, and recovery from orphaned data. Determine whether target existence and scope are hard guarantees or whether the application tolerates and repairs dangling references.

When dangling references are forbidden, coordinate reference creation, reassignment, and removal of the target through an atomic model or a [shared conflict protocol](transactions.md#choose-a-conflict-protocol). Reading a target and inserting a child in one transaction can race with deletion when the two writes affect distinct documents. For example, an add operation can conditionally update the in-scope target before inserting a reference, while a delete operation must contend on the same target and check dependents before committing. On conflict or missing target, abort or retry according to the contract. [MongoDB Transaction Production Considerations](https://www.mongodb.com/docs/manual/core/transactions-production-consideration/)
