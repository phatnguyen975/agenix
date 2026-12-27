---
name: evolutionary-architecture-design
description: Design a new software architecture or evolve an existing one. Use for system blueprints or decisions about boundaries, interactions, deployment, or other choices that materially affect architectural drivers. Compare trade-offs, record significant decisions, and guide incremental change with architectural fitness functions.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Evolutionary Architecture Design

## Purpose and Scope

Design architecture around the requirements and constraints that shape it. Make the design feasible today and able to change incrementally as needs evolve. Use the same method at system, subsystem, or decision scope.

- **Design** establishes the initial architecture of a new system or subsystem and identifies how it can accommodate foreseeable changes.
- **Evolve** assesses the existing architecture against the affected drivers and, when a change is requested, designs the target and any states needed to reach it.

Keep the work at architecture level. Detailed API and database schemas, tactical domain models, UI design, implementation, and infrastructure provisioning belong to their respective disciplines. Consider a technology choice when it materially changes the design's feasibility, qualities, or cost of change.

## Inputs

Use the requested scope, relevant behavior and quality expectations, constraints, existing decisions, and the project's output conventions. For Evolve, inspect relevant architecture records, source, configuration, deployment evidence, or measurements. Check which revision and environment the evidence describes. Record discrepancies or missing evidence when they affect the decision.

When evidence leaves a material choice unclear, pause dependent work and ask the user. Explain the trade-offs and recommend an option when justified. Apply confirmed answers before finalizing the design or ADR.

## Workflow

Apply the steps needed for the requested outcome. Open the linked guidance only for the decisions or outputs it supports.

### 1. Frame the Design

State the intended outcome or decision, define the system boundary and responsibilities, and identify affected stakeholders and external systems. For Evolve, compare observed behavior with the accepted design and cite evidence for material differences. Identify affected decisions and guarantees, noting any limits of the evidence. For requested changes, distinguish the baseline, any transition, and the target.

Identify which functions, quality requirements, constraints, and stakeholder concerns shape the design. Link these **architectural drivers** to their sources and reuse existing identifiers. Express quality requirements as [observable scenarios](references/quality-attributes.md#write-a-quality-scenario). Treat binding constraints as feasibility conditions and [prioritize drivers](references/design-iteration.md#identify-and-prioritize-drivers) by impact, uncertainty, timing, and dependencies.

### 2. Compare and Refine the Design

For assessments, evaluate the current design against the relevant drivers. When choosing a direction, [compare options](references/design-iteration.md#compare-and-refine-candidates) against the same drivers. Include the current design when retaining it is viable.

Use [architecture styles](references/architecture-styles.md) to explore dependencies, interactions, and deployment. For each option, define [responsibilities and boundaries](references/partitioning-and-granularity.md), including interfaces, data authority, operations, and releases. Assess [quality tactics](references/quality-attributes.md#select-tactics-and-assess-side-effects) against the relevant scenarios and [evaluate technology choices](references/design-iteration.md#evaluate-architecture-level-technologies) under representative conditions.

Mark each binding constraint as met, violated, or unverified for each option. Exclude options with known violations and identify the evidence needed to resolve any uncertainty about feasibility. If an experiment is necessary, specify what to measure and the acceptance criterion.

Trace success, failure, and change scenarios for each remaining option and explain the trade-offs and residual risks. Recommend the feasible option that best addresses the priority drivers. If no option is demonstrably feasible, explain the blocker and seek the evidence or decision needed to proceed. Recheck affected drivers after refinement.

### 3. Plan for Change and Define Safeguards

Identify credible changes and the boundaries that make them easier to deliver. For an agreed deferral, use [Decision Timing](references/design-iteration.md#time-decisions-and-manage-uncertainty) to document a safe interim design and when to revisit it.

When an existing system must transition, use [Incremental Change Patterns](references/incremental-change-patterns.md) to sequence verifiable steps. Cover affected consumers and data, compatibility during coexistence, cutover evidence, recovery, and retirement of temporary paths. Revisit the proposed direction if no viable transition can preserve the required guarantees.

Bring material changes to approved commitments, breaking changes, irreversible steps, or risk exceptions to the accountable owner with their impacts and options. Identify which operational transition steps require separate execution authority.

For important properties that can regress as the system changes, define objective [Fitness Functions](references/fitness-functions.md) where feasible. Record the criterion, execution plan, ownership, and response to failure. Report operating state and actual results separately. Where an objective check is unavailable, record the evidence needed and how the property will be assessed.

### 4. Document the Outcome

Describe the design at the requested depth and link to owning requirements, decisions, and checks. Use [Views and Diagrams](references/views-and-diagrams.md) when selecting views or preparing a Mermaid diagram. Use [Crosscutting Concepts](references/crosscutting-concepts.md) to define material rules that span elements or views.

Record significant new or changed decisions with the [ADR Guide](references/adr-guide.md#decide-what-deserves-a-record). Use the [ADR lifecycle](references/adr-guide.md#status-and-supersession) when replacing a decision and preserve accepted decision history.

## Outputs

For focused requests, return the decision, scoped amendment, or findings with supporting evidence, residual risks, and relevant checks. For assessment alone, report findings without creating or editing artifacts.

Follow the caller's instructions for format, language, and destination, then project conventions. If no format is specified, use the [System Design Template](assets/system-design-template.md) or [ADR Template](assets/adr-template.md) as appropriate. Default to English if no documentation language is specified.

When no destination is specified, place `system-design.md` in the project documentation directory and ADRs in its `decisions/` subdirectory. Use `docs/` if that directory is unspecified. Preserve unrelated content during revisions. If a destination holds an unrelated artifact, use another authorized path or confirm one before writing.

## Verification

- Trace drivers to design responses and evidence. Verify that material choices are settled for the requested scope and distinguish a proposal from an authorized decision.
- Check responsibilities, interfaces, data authority, failure behavior, and applicable views against one another and against significant ADRs. Verify artifact links and render Mermaid diagrams where a compatible renderer is available.
- Check that planned fitness functions are distinguishable from operating checks and their outcomes. For migration, verify each affected compatibility interval, cutover criterion, recovery boundary, and retirement condition.
- State what you inspected, reasoned through, or ran and the limits of that evidence.
