# Document Database Design Template

## Coverage and Applicability

Use this outline for a full physical design for a document store. Cover the purpose and scope, target, model, collections and integrity rules, and material operations. Combine related sections and omit sections, fields, or rows that do not inform the design. If the caller requires an inapplicable section, state why it does not apply.

Use confirmed project metadata and omit optional fields without a value. Keep material unknowns visible with their impact and next action. Define each material rule or decision once and use shared identifiers to refer to it across sections. Cite existing requirements and decisions where they own a fact.

## Document Structure

Replace each angle-bracket prompt with project-grounded content and omit inapplicable sections or fields. End each metadata line except the last with two spaces. Use the [Document Design Workflow](../references/nosql/design-workflow.md) for relevant decisions and apply [Verification](../SKILL.md#verification) before delivery.

```markdown
# Database Design: <System or Feature Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this design>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

## Purpose and Scope

<Describe the persistence responsibilities, intended outcome, in-scope data, and
ownership boundaries. Link the governing requirements and decisions. Identify
the document engine, version, and applicable topology or compatibility
settings. List non-default capabilities only where required.>

## Logical Model

<Describe the material entities, identifying facts, key scope, and ownership.
Use a diagram or a relationship table where it helps. Express cardinality and
optionality at both ends. Link to the authoritative domain model when available
and include the facts readers need to understand the document mapping.>

## Business Rules

| ID        | Rule and Scope                                                    | Enforcement and Failure                                          | Source                    |
| --------- | ----------------------------------------------------------------- | ---------------------------------------------------------------- | ------------------------- |
| <Rule ID> | <Required fact or state change, scope, and applicable exceptions> | <Mechanism or authoritative write path and outcome on violation> | <Requirement or decision> |

## Access Patterns

| ID             | Operation                           | Data Path                                      | Predicate and Order                                           | Result or Effect                                            |
| -------------- | ----------------------------------- | ---------------------------------------------- | ------------------------------------------------------------- | ----------------------------------------------------------- |
| <Operation ID> | <Actor, action and read/write mode> | <Collections and embedded or referenced paths> | <Filters, tenant scope, sort and pagination where applicable> | <Result shape and freshness, or the required atomic change> |

<Include workload estimates, targets, or skew where they determine a choice.
Use the documented source and show any material uncertainty.>

## Collections

<Repeat the collection block for every in-scope collection. Identify reused
collection contracts by reference and expand the aspects needed for the design.>

### <Qualified Collection Name>

<State the collection's purpose, document boundary, identifier and generation
strategy. For variable-size documents, record expected and worst-case growth
against engine limits and how writers enforce or handle the bounds.>

| Field Path   | Type                     | Presence                                     | Meaning and Rule                                                      |
| ------------ | ------------------------ | -------------------------------------------- | --------------------------------------------------------------------- |
| <Field Path> | <Engine Type or Variant> | <Required, optional or conditional and when> | <Semantics, null or missing behavior, limits, and applicable rule ID> |

#### Representative Document

<Show a synthetic document using a labeled representation that preserves the
engine's types. For MongoDB, use labeled Extended JSON or shell notation and
make types such as ObjectId, dates, integers, and decimals unambiguous.
Include material variants when their behaviors or shapes differ.>

#### Validation

<Describe validation of field presence, types, variants, bounds and value rules.
Specify the effective mode and invalid-write outcome if the database validates
them. Identify the trusted writer or other mechanism for rules outside the
validator's scope and state which write paths it covers.>

## Relationships and Stored Copies

<Explain why related data is embedded or referenced and identify the field
paths, owning document, and reverse access where relevant. Record reference
integrity and lifecycle behavior, including deletion, reassignment and orphan
handling. For copied or computed data, identify the canonical source,
maintenance and repair, freshness, and affected reads and writes.>

## Transactions and Concurrency

<Describe each materially different write or explicit read guarantee using its
operation and rule IDs. Give the atomic boundary, conflict mechanism, required
visibility and durability, and the settings or paths that supply them. If
writers use a shared guard, identify the change that makes them contend.
Document rejection, retries, idempotency and external effects as needed for correctness.>

## Indexes

| Index        | Collection          | Keys and Options                                                                | Supports               | Rationale                                                     |
| ------------ | ------------------- | ------------------------------------------------------------------------------- | ---------------------- | ------------------------------------------------------------- |
| <Index Name> | <Target Collection> | <Ordered keys, directions or index type, plus applicable options and predicate> | <Operation or rule ID> | <Access, uniqueness or lifecycle benefit and known trade-off> |

<Include indexes with a design decision. Identify implicit indexes only where
they affect access or prevent redundant coverage.>

## Security and Tenant Isolation

<Describe the actors, runtime roles, privileges, trusted context, and authority
for document or tenant access. For tenant-owned data, identify the isolation
model and key and reference scope. Describe sensitive fields, required
protection, and any effect on queryability or lifecycle. Identify application
and deployment controls where the database guarantee depends on them.>

## Data Lifecycle

<Describe applicable history, audit, archive, retention, deletion, and restore
rules. Identify the policy source, enforcement or maintenance owner, dependent
records, and propagation to copies and backups. Include restore conflicts,
legal holds, or erasure timing where they shape the design.>

## Specialized Patterns and Collection Options

<Explain a specialized pattern or collection type where it solves an access,
growth, or lifecycle need. Record the affected objects and operations, viable
alternatives, options, and limits on validation, transactions, and indexes.
For native time series, include time and metadata fields, write restrictions,
and expiry behavior.>

## Sharding

<For a sharded target, record affected collections, why distribution is needed,
shard keys and strategies, viable alternatives, and expected targeting, skew
and hot spots. Explain compatibility with identity, uniqueness, collation and
any special collection type when applicable.>

## Views and Materialized Read Models

<Identify the sources, consuming operations, and projection. For materialized
results, describe refresh, target indexes, freshness, repair, and behavior
when source data is deleted. Record the authorization boundary.>

## Verification and Open Decisions

<Record the operations, guarantees and negative cases checked, with their
evidence and result. Attribute executed checks to the tested environment.
Describe material pending checks, decisions and their impact where applicable.>
```
