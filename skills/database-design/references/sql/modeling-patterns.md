# SQL Modeling Patterns

## Subtype Mapping

Establish subtype membership and participation in the logical model first. Choose a representation whose constraints preserve those rules and whose common queries remain straightforward.

| Mapping                  | Use When                                                            | Integrity and Cost                                                                                                                                    |
| ------------------------ | ------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Single Table             | Subtypes share most attributes and are often read together          | Use a discriminator for mutually exclusive variants. Represent overlapping membership explicitly and constrain required and forbidden subtype fields. |
| Base and Subtype Tables  | Subtypes have distinct attributes or constraints and share identity | Use the base identifier as the subtype key. Enforce coverage for total membership and exclusivity for disjoint membership as separate rules.          |
| Separate Concrete Tables | Subtypes have independent uses and seldom need shared references    | Account for repeated definitions, any cross-type lookup, and any uniqueness spanning the tables.                                                      |

## Valid-Time Facts

Define the validity interval and how it differs from the time at which the system recorded it. Use separate endpoints or a suitable range type. When the domain forbids overlap or requires coverage, design the corresponding [Temporal and Exclusion Constraints](constraints.md#temporal-and-exclusion-constraints) and check concurrent inserts and corrections.

## Custom Ordering

Introduce a position when the domain allows users to choose order independently of existing attributes. Define a stable order, scope position uniqueness to the parent when applicable, and handle reorder conflicts. A deferred unique constraint or a coordinated two-phase update can handle transient collisions where supported. Consider concurrency when two operations reorder or insert into the same list.

## Semi-Structured Columns

Use a semi-structured type such as PostgreSQL `jsonb` for fields whose shape is legitimately variable. Promote a fact to a typed column or relation when its keys, integrity, lifecycle, or critical access require relational controls. Define shape and versioning for nested values and choose operator-specific indexes for known operations. Keep arrays bounded and use related rows for independently governed, addressable, or arbitrarily growing members. [PostgreSQL JSON Types](https://www.postgresql.org/docs/18/datatype-json.html) · [PostgreSQL Arrays](https://www.postgresql.org/docs/18/arrays.html)
