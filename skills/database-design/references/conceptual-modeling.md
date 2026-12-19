# Conceptual Modeling

## Define the Facts and Their Owners

Model the business facts in the scope of the request. Give each entity a purpose, stable identity where relevant, lifecycle, and authority to change it. Distinguish a value describing one entity, an independently meaningful entity, and an association with its own attributes or lifecycle. An enrollment with a grade and an enrollment date is an association that carries its own facts.

Separate current, historical, and derived facts. A price agreed at purchase is owned by that purchase even if the current catalog price later changes. For a copied or computed value, keep the authoritative source explicit and describe the update and freshness expectations where they affect the design.

### Identity and Scope

Identify a stable natural key where the domain supplies one. If it is mutable or impractical as a physical key, retain its business significance and choose the storage identifier in the selected paradigm. A stable composite key is suitable when its components jointly identify the fact. Record whether uniqueness is global, tenant-scoped, parent-scoped, time-scoped, or limited to a lifecycle state, and whether a key may be reused after deletion.

## Model Relationships

For each relationship, state its meaning in both directions, minimum and maximum participation, and lifecycle ownership. A required child-to-parent reference and a rule requiring at least one child per parent are separate obligations. Define whether reassignment is legal and what happens to a dependent when its owner is removed. Engineers can use these facts to choose the storage mapping and enforcement later.

For subtypes, establish whether membership is exclusive or overlapping and whether every base instance must belong to a subtype. For hierarchies, determine root, parent cardinality, maximum depth if bounded, and whether cycles are legal. Capture the operations that move, traverse, or delete parts of the hierarchy before choosing a physical representation.

## Capture Business Rules

Give each material rule its authoritative source and scope. Reuse identifiers already supplied, or assign a stable local identifier such as `BR-01` when the rule will be referenced. Describe the valid state or change, applicable conditions and exceptions, and the required outcome if a write would violate it. Sample records can illustrate a rule after its basis is established.

Distinguish required fields and valid values, scoped uniqueness, required relationships, legal transitions, time-window rules, and invariants spanning records. Identify when the rule must hold and which actors or writers can change the affected facts. Use the physical guidance to choose enforcement and concurrency behavior after the rule is clear.

## Capture Access Patterns

Capture one entry per operation or group with the same material access and consistency needs. Reuse a caller identifier or assign one such as `AP-01` when downstream decisions depend on it. Start with domain concepts and refine the physical destinations once they exist.

| Concern              | Evidence to Capture                                                                                      |
| -------------------- | -------------------------------------------------------------------------------------------------------- |
| Operation            | Domain action, actor, permission or tenant scope, and facts read or changed                              |
| Selection and Result | Filters, ordering, pagination and tie-breakers, projection, and expected result size when relevant       |
| Behavior             | Required freshness, consistency, and atomic effect, including externally visible failures where relevant |
| Workload             | Relative importance, frequency, data volume or skew, and latency expectations where known                |

Prioritize operations by business consequence and workload evidence. Where frequency, cardinality, or growth is unknown, describe its design impact. For pagination, establish whether pages reflect changing data or must belong to a consistent snapshot. Check whether inserts, deletions, or changes to a sort key affect that contract.

## Clarify Time and Lifecycle

Distinguish instants, calendar dates, and schedules defined in local wall-clock time. A recurring schedule may need an IANA timezone plus rules for skipped or repeated local times. For a period, identify the governing clock, inclusive and exclusive bounds, and whether gaps, overlap, or open-ended values are allowed.

Record important transitions and the applicable disposition, such as deletion, soft deletion, archival, or anonymization. Distinguish when a fact must stop being visible from when it must be removed from primary storage and any retained copies. Trace effects on dependents, history, restoration, and reserved keys. Use confirmed policy for duration and holds, and keep unresolved obligations visible.

## Identify Access and Protection Requirements

Identify the principals allowed to read and change each category of data, including tenant boundaries and privileged operations. Authorize record access from the authenticated principal and declared scope, including when a record uses an opaque identifier. Apply the project's classification and minimize sensitive data and copies. Confirm any unknown obligation that affects the design, and identify the trust boundary and layer responsible for each protection.

If credential storage is in scope, use an established adaptive password-hashing scheme in the authentication layer for password verifiers. Keep authentication secrets and data protection keys under the project's established custody controls. [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

## Represent the Model

Use the caller's notation, a relationship table, or an ER diagram for the logical view. Keep that view independent of physical field types and engine constraints. In Mermaid, the cardinality marker beside an entity counts its instances for one instance at the other end. Use an identifying edge (`--`) when the parent identifier participates in the child's identity. [Mermaid ER Diagrams](https://mermaid.js.org/syntax/entityRelationshipDiagram.html)

```mermaid
erDiagram
    CUSTOMER ||..o{ PURCHASE : places
    PURCHASE ||--|{ PURCHASE_LINE : contains
```

In this example, a customer may place zero or more purchases, and each purchase belongs to one customer. The example models an accepted purchase with at least one line, and each line is identified by purchase plus line number. Record other states separately when their participation rules differ.
