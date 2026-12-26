# SQL Relationships

## Map Cardinality and Ownership

Use keys and referencing columns to represent the logical relationships. For each foreign key, identify the eligible target key and check compatible types, appropriate nullability, and referential actions derived from lifecycle. Evaluate referencing-side index coverage using [Indexing](indexing.md#evaluate-candidates).

| Relationship       | Mapping and Enforcement                                                                                                                                                                                                                    |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| One-to-Many        | Put the foreign key on the many side. Use a required reference when every child must have a parent. Enforce a minimum number of children separately when the parent must have dependents.                                                  |
| One-to-One         | Use a unique foreign key, or a shared primary key when the dependent shares identity. If both ends require participation, consider one table for a shared lifecycle or enforce completeness through a concurrency-safe lifecycle protocol. |
| Many-to-Many       | Use an association table with one foreign key per side. A unique pair fits when each association can occur once. When recurrence is meaningful, use a discriminator or separate identity and enforce the actual business key.              |
| Several Roles      | Use separate keys with role names, such as billing and shipping address, when the same table participates in several relationships.                                                                                                        |
| Polymorphic Target | Prefer a common referent with a genuine shared identity, or explicit foreign keys with a rule governing which may be set. If the target is selected by a type and ID pair, assign an enforceable integrity and deletion protocol.          |

An owned child can use its own key or the parent's key plus a local discriminator. Choose a cascading delete only for dependents whose lifecycle and retention allow removal with the parent. Choose restriction, archival, reassignment, or an optional-reference action when the facts require continued existence. See [Foreign Keys](constraints.md#foreign-keys) for engine details.

## Map Hierarchies

Use the adjacency list as a candidate when writes or moves are frequent and recursive traversals are acceptable. Consider a materialized path for prefix or subtree queries, or a closure table when frequent variable-depth traversals justify storing ancestor-descendant rows. Include the work of moving an entire subtree, potential concurrent moves, and the integrity of maintained paths when comparing layouts.

A node with several parents can use an edge table with one foreign key per endpoint and a uniqueness rule for the intended edge identity. Foreign keys enforce endpoint existence, while acyclicity needs a separate rule that covers competing changes to the graph. Use [Transactions](transactions.md#choose-a-conflict-mechanism) to check what prevents a cycle under concurrent moves.
