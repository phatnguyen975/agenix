---
name: database-design
description: Design an initial relational or document database model for a system or feature. Use for logical data models and for physical table or collection design driven by business rules and access patterns.
metadata:
  author: phatnguyen975
  version: "1.0"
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

Identify the data this design owns, who can change it, and which external facts it references or copies. For multiple stores, model the shared domain once and assign the authoritative store for each shared fact. For each invariant spanning stores, specify the enforcement owner, how facts map between stores, and which consistency and failure guarantees the coordination must provide. If the required guarantee has no supported coordination mechanism, keep it pending and revisit the ownership or write boundary.

Clarify missing decisions that can change identity, cardinality, ownership, authority, retention, or correctness. If the target engine or version is missing, continue the supported logical design and keep dependent physical choices open. A missing workload estimate can remain unknown unless it determines a required design choice. Record each material unknown with its impact and distinguish provisional proposals from confirmed requirements.

### 2. Model the Facts and Operations

Derive entities, identity, relationships, and rules from the domain, then trace the operations that read or change them. Record the actor and scope, required result or effect, and any ordering, freshness, atomicity, or failure requirement that can influence storage. Walk through normal and conflicting operations to discover missing rules before mapping fields. See [Conceptual Modeling](references/conceptual-modeling.md).

If the request is logical-only or no store has an established physical target, continue to [Verify and Deliver](#4-verify-and-deliver) with the supported model in domain terms. Enter the physical route only for stores and decisions with sufficient inputs. Keep any blocked physical guarantee provisional and carry its impact into verification.

### 3. Design and Reconcile the Physical Model

Use the access patterns and invariants to choose an initial structure. Treat authorization, tenancy, deletion, retention, and the required atomic boundary as design inputs wherever they apply. For each store, follow its route below and load the references needed for the decisions in scope. Choose the smallest model and enforcement mechanism that satisfy those requirements.

Map each material operation to its read or write path and each rule to its authoritative enforcement. Check which writers participate, what concurrent changes can conflict, and what must happen on rejection, retry, or partial failure. Change the structure if the required identity, integrity, isolation, or lifecycle cannot be enforced reliably. Evaluate indexes and specialized storage against these paths and revisit earlier choices if they expose a material trade-off.

When a non-idempotent effect must be deduplicated, record the request and outcome atomically with that effect and retain the record for the agreed replay window. For a committed change that must reach another system, choose a durable handoff recorded with the source write and define idempotent delivery. State what consumers observe during delay, failure, and recovery. [Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

For a relational store, follow the [SQL Design Workflow](references/sql/design-workflow.md). It sequences table design, enforcement, access paths, and relational verification.

For a document store, follow the [Document Design Workflow](references/nosql/design-workflow.md). It sequences document boundaries, enforcement, access paths, and document verification.

### 4. Verify and Deliver

Use [Outputs](#outputs) to select the format and destination, then apply [Verification](#verification) to the assembled design. If a material blocker remains, deliver the supported design as provisional and state what is needed to finish. Before finalizing, correct inconsistencies and recheck any dependent rules, access paths, and guarantees.

## Outputs

Use the caller's format, language, and destination. For a full physical design without a caller or project outline, adapt the [SQL template](assets/database-design-sql.md#document-structure) or the [Document template](assets/database-design-nosql.md#document-structure) for the store being documented. For a combined design, present shared context and rules once and group physical details by store, using stable identifiers across sections. For logical or focused work, present the applicable model or decision in the requested medium.

Use English if no documentation language is established. When delivering a new design file, use the caller's destination, the project location, or `docs/database-design.md` relative to the project root, in that order. Check the destination before writing and confirm replacement is within scope if occupied. Summarize the result, verification, and remaining decisions in the handoff.

## Verification

[Walk through scenarios and check readiness](references/design-verification.md) at the requested scope. Verify engine-specific features against the target version and deployment, and record the evidence for each material guarantee.
