# Relational Database Design Template

## Coverage and Applicability

Use this outline for a full physical design for a relational store. Cover the purpose and scope, target, model, tables and integrity rules, and material operations. Combine related sections and omit sections, fields, or rows that do not inform the design. If the caller requires an inapplicable section, state why it does not apply.

Use confirmed project metadata and omit optional fields without a value. Keep material unknowns visible with their impact and next action. Define each material rule or decision once and use shared identifiers to refer to it across sections. Cite existing requirements and decisions where they own a fact.

## Document Structure

Replace each angle-bracket prompt with project-grounded content and omit inapplicable sections or fields. End each metadata line except the last with two spaces. Use the [SQL Design Workflow](../references/sql/design-workflow.md) for relevant decisions and apply [Verification](../SKILL.md#verification) before delivery.

```markdown
# Database Design: <System or Feature Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this design>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

## Purpose and Scope

<Describe the persistence responsibilities, intended outcome, in-scope data, and
ownership boundaries. Link the governing requirements and decisions. Identify
the relational engine, version, and deployment constraints that affect the
design. List extensions or non-default capabilities only where required.>

## Logical Model

<Describe the material entities, identifying facts, key scope, and ownership.
Use a diagram or a relationship table where it helps. Express cardinality and
optionality at both ends. Link to the authoritative domain model when available
and include the facts readers need to understand the physical mapping.>

## Business Rules

| ID        | Rule and Scope                                                    | Enforcement and Failure                                          | Source                    |
| --------- | ----------------------------------------------------------------- | ---------------------------------------------------------------- | ------------------------- |
| <Rule ID> | <Required fact or state change, scope, and applicable exceptions> | <Mechanism or authoritative write path and outcome on violation> | <Requirement or decision> |

## Access Patterns

| ID             | Operation                           | Data Path                                       | Predicate and Order                                           | Result or Effect                                            |
| -------------- | ----------------------------------- | ----------------------------------------------- | ------------------------------------------------------------- | ----------------------------------------------------------- |
| <Operation ID> | <Actor, action and read/write mode> | <Tables read or written and relevant join path> | <Filters, tenant scope, sort and pagination where applicable> | <Result shape and freshness, or the required atomic change> |

<Include workload estimates, targets, or skew where they determine a choice.
Use the documented source and show any material uncertainty.>

## Tables

<Repeat the table block for every in-scope table. Identify reused table
contracts by reference and expand the aspects needed for the design.>

### <Qualified Table Name>

<Describe purpose, source logical facts, and identity.>

| Column        | Type          | Nullability                                       | Default or Generation                        | Meaning and Rule                                          |
| ------------- | ------------- | ------------------------------------------------- | -------------------------------------------- | --------------------------------------------------------- |
| <Column Name> | <Engine Type> | <Required or nullable and the meaning of absence> | <Applicable default, identity or generation> | <Business meaning, units, and any column rule or rule ID> |

<Identify the primary key and any alternate business keys. Use the optional
table below for named constraints whose definitions need more detail than the
column rows.>

#### Table-Level Constraints

| Name              | Kind                                                                                  | Definition                                                                                      | Rule                              |
| ----------------- | ------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | --------------------------------- |
| <Constraint Name> | <Primary, unique, foreign, check, temporal, exclusion, or other supported constraint> | <Ordered columns, exact scope or expression, and any material deferral or enforcement settings> | <Business rule ID or key purpose> |

<For each foreign key, include the referenced table and columns in order,
relationship meaning, deletion action, and update or null matching semantics
when material. If enforcement depends on an index predicate or an authorized
write protocol, reference its definition.>

## Normalization and Stored Derivations

<Explain material dependencies and how the table shape avoids update anomalies.
Support any stated normal form. For intentional duplication or stored
derivations, record the rationale, source of truth, maintenance and repair
paths, visibility contract, and affected reads and writes.>

## Transactions and Concurrency

<Describe each materially different write or explicit read guarantee using its
operation and rule IDs. Give the atomic boundary, conflict mechanism, required
isolation and applicable durability or replica-read behavior. Document
rejection, retries, idempotency and external effects as needed for correctness.>

## Indexes

| Index        | Table          | Keys and Options                                                                             | Supports               | Rationale                                                                     |
| ------------ | -------------- | -------------------------------------------------------------------------------------------- | ---------------------- | ----------------------------------------------------------------------------- |
| <Index Name> | <Target Table> | <Ordered columns or expressions, method, sort, predicate or included columns where relevant> | <Operation or rule ID> | <Access, integrity, FK maintenance, or lifecycle benefit and known trade-off> |

<Include indexes with a design decision. Identify implicit key indexes only
where they affect access or prevent redundant coverage.>

## Security and Tenant Isolation

<Describe the actors, runtime roles, privileges, trusted context, and authority
for row or tenant access. For tenant-owned data, identify the isolation model
and the key and relationship scope. Describe sensitive fields, required
protection, and any effect on queryability or lifecycle. Identify application
and deployment controls where the database guarantee depends on them.>

## Data Lifecycle

<Describe applicable history, audit, archive, retention, deletion, and restore
rules. Identify the policy source, enforcement or maintenance owner, dependent
records, and propagation to copies and backups. Include restore conflicts,
legal holds, or erasure timing where they shape the design.>

## Specialized Structures and Projections

<Describe any partitioning, projection, view, or specialized mapping that has
a material role. Specify its requirement, affected objects, operating
constraints, and trade-offs. For partitioning, capture key compatibility and
pruning or lifecycle expectations. For a maintained projection, record the
source, consumers, authorization, freshness, refresh and recovery.>

## Verification and Open Decisions

<Record the operations, guarantees and negative cases checked, with their
evidence and result. Attribute executed checks to the tested environment.
Describe material pending checks, decisions and their impact where applicable.>
```
