# SQL Normalization

## Analyze Relational Facts

Identify candidate keys and derive functional dependencies from requirements and domain semantics. A candidate key is a minimal set of attributes that identifies the relation's facts. A functional dependency `X → Y` means that equal values of `X` determine identical values of `Y` in every valid state. Inspect all candidate keys and mark prime attributes, which belong to at least one candidate key.

Use the relevant conditions below and check that joining the resulting relations reconstructs exactly the original facts. Check multivalued dependencies for independently varying sets and join dependencies for multiway associations whose projections might create spurious combinations. Prefer structures that preserve dependencies locally, especially rules the database should enforce declaratively. If a dependency spans the resulting relations, establish how it remains enforceable under concurrent writes. [Database System Concepts, Chapter 7](https://www.db-book.com/slides-dir/)

| Normal Form | Criterion and Signal                                                                                                                                                                                |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1NF         | Values are atomic for their domain. Repeating columns or delimited stores of independently meaningful facts signal a missing relation.                                                              |
| 2NF         | In 1NF, every non-prime attribute fully depends on every candidate key. A current product name depends on product identity alone when an order line is identified by order and product together.    |
| 3NF         | For every nontrivial functional dependency `X → A`, either `X` is a superkey or `A` is prime. Recording the current department name on each employee can introduce an unintended update dependency. |
| BCNF        | For every nontrivial functional dependency, the determinant is a superkey. A lossless BCNF decomposition may give up dependency preservation, so evaluate the enforceability trade-off.             |
| 4NF         | For every nontrivial multivalued dependency, the determinant is a superkey. Represent independent facts such as languages and skills separately when their combinations cause redundant tuples.     |

Apply normalization to prevent concrete insertion, update, and deletion anomalies. Third normal form is a practical baseline for ordinary relations with known dependencies, and stronger forms are useful where the actual dependencies justify them. When a lossless BCNF decomposition gives up local enforcement of an important dependency, compare it with a dependency-preserving 3NF design. State which facts support the assessment and which decisions depend on unconfirmed rules.

## Evaluate Stored Derivations and Copies

Start with the normalized model, suitable access paths, and an ordinary read. Consider a stored copy when a documented requirement warrants the extra writes, storage, and consistency work. Use [Generated Columns](constraints.md#generated-columns) for supported row-local computation and [Views](views.md) to assess derived read models. A historical fact such as the agreed purchase price has its own source and lifecycle.

For every duplicated or derived value that is stored, record the canonical source, serving operations, update and repair paths, and what consumers may observe between changes. Cover correction, deletion, replay, and other write paths that can affect the stored value. The write or refresh mechanism must satisfy the confirmed visibility and freshness contract.
