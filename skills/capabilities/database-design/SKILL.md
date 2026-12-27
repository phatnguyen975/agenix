---
name: database-design
description: Design an initial relational or document database model for a system or feature. Use for logical data models and for physical table or collection design driven by business rules and access patterns.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Database Design

## Purpose and Scope

Design data ownership, identity, relationships, integrity, and access for a new system or feature. Deliver a logical model, a physical design for a selected store, or the requested subset of either. Use the relational SQL route for tables and the document NoSQL route for collections. The design describes structures and behavior for later implementation.

Use approved database choices as inputs. Describe schema structures, rules, and behavior in the design. Executable DDL, queries, and migrations belong to implementation. Database selection and existing-schema audits are separate tasks.

## Inputs

Gather the requested scope and deliverable, domain terms, requirements and decisions, principal actors and operations, and any applicable project conventions. For a new feature in an existing system, read the relevant schema and integration contracts to identify shared objects, compatibility constraints, and current behavior. Resolve conflicts about intended behavior using the owning requirement or decision.

For physical decisions, confirm the store, database engine, and target version. Identify the topology, compatibility settings, managed-service tier, or driver when a required feature depends on them. Capture relevant data growth, skew, contention, latency, consistency, durability, tenancy, and lifecycle needs where evidence exists.

## Workflow

### 1. Establish the Design Boundary

Model shared facts once, identifying their owners and authorized writers. Distinguish owned data from external facts the system references or copies. For rules spanning owners, specify who enforces them and what must hold even on failure.

If evidence cannot settle a choice affecting identity, cardinality, ownership, retention, or correctness, pause dependent work and ask the user. Explain the impact and recommend an option when supported. Request missing workload estimates only when the design depends on them.

### 2. Model the Domain and Access Patterns

Use [Conceptual Modeling](references/conceptual-modeling.md) to define entities, their identities and lifecycles, relationship cardinalities, and business rules. For each key operation, record the actor, scope, data read or changed, expected outcome, and relevant requirements for ordering, freshness, consistency, atomicity, and failure handling. Walk through normal and conflicting operations to uncover missing rules before mapping fields.

If only a logical model is requested, go directly to [Step 4](#4-verify-and-deliver). For physical design, confirm each store, its engine, and the target version before [Step 3](#3-design-and-reconcile-the-physical-model). If required details are missing, ask the user and pause only the work that depends on them.

### 3. Design and Reconcile the Physical Model

Map each owned fact to its authoritative store. For cross-store invariants, define the mappings, enforcement owner, and coordination protocol. Revisit ownership or write boundaries if the protocol cannot meet consistency or failure guarantees.

Follow each store's workflow below and load only relevant references. Choose the simplest model that supports the access patterns and enforces the invariants, including applicable authorization, tenancy, deletion, retention, and atomicity requirements.

Map each material operation to its read or write path and each rule to its authoritative enforcement. Check which writers participate, what concurrent changes can conflict, and what must happen on rejection, retry, or partial failure. Change the structure if the required identity, integrity, isolation, or lifecycle cannot be enforced reliably. Evaluate indexes and specialized storage against these paths and revisit earlier choices if they expose a material trade-off.

For requests requiring deduplication, record the request identity and outcome atomically with the effect and retain them for the agreed replay window. When another system must receive a change, record a durable handoff atomically with the source write, as in a [transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html). Define how consumers prevent duplicate effects on redelivery and what they observe during delays, failures, and recovery.

For a relational store, follow the [SQL Design Workflow](references/sql/design-workflow.md). It sequences table design, enforcement, access paths, and relational verification.

For a document store, follow the [Document Design Workflow](references/nosql/design-workflow.md). It sequences document boundaries, enforcement, access paths, and document verification.

### 4. Verify and Deliver

Select the format and destination under [Outputs](#outputs). Finalize only when all material decisions in scope are settled and [Verification](#verification) passes. Recheck affected rules, access paths, and guarantees after corrections.

## Outputs

Use the caller's format, language, and destination. For a full physical design without a caller or project outline, adapt the [SQL template](assets/database-design-sql.md#document-structure) or the [Document template](assets/database-design-nosql.md#document-structure) for the store being documented. For a combined design, present shared context and rules once and group physical details by store, using stable identifiers across sections. For logical or focused work, present the applicable model or decision in the requested medium.

Default to English when no documentation language is established. Save a requested file at the caller's destination, the project location, or `docs/database-design.md` under the project root, in that order. Confirm authority before replacing an existing file. Summarize the design and verification results.

## Verification

[Walk through scenarios and check readiness](references/design-verification.md) at the requested scope. Verify engine-specific features against the target version and deployment, and record the evidence for each material guarantee.
