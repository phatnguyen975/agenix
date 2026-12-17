---
name: evolutionary-architecture-design
description: Design a new software architecture or evolve an existing one. Use for system blueprints or decisions about boundaries, interactions, deployment, or other choices that materially affect architectural drivers. Compare trade-offs, record significant decisions, and guide incremental change with architectural fitness functions.
metadata:
  author: phatnguyen975
  version: "1.0"
---

# Evolutionary Architecture Design

## Purpose and Scope

Design architecture around the requirements and constraints that shape it. Make the design feasible today and able to change incrementally as needs evolve. Use the same method at system, subsystem, or decision scope.

- **Design** establishes the initial architecture of a new system or subsystem and identifies how it can accommodate foreseeable changes.
- **Evolve** assesses the existing architecture against the affected drivers and, when a change is requested, designs the target and any states needed to reach it.

Keep the work at architecture level. Detailed API and database schemas, tactical domain models, UI design, implementation, and infrastructure provisioning belong to their respective disciplines. Consider a technology choice when it materially changes the design's feasibility, qualities, or cost of change.

## Inputs

Use the requested scope, relevant behavior and quality expectations, constraints, existing decisions, and the project's output conventions. For Evolve, inspect relevant architecture records, source, configuration, deployment evidence, or measurements. Check which revision and environment the evidence describes. Record discrepancies or missing evidence when they affect the decision.

Identify unresolved priorities, targets, constraints, or trade-offs that can change the outcome. Ask the accountable stakeholder when a dependent decision needs resolution and continue work that can proceed independently. Keep dependent choices provisional and label any informed, reversible assumptions used for minor gaps.

## Workflow

Apply the steps needed for the requested outcome. Open the linked guidance only for the decisions or outputs it supports.

### 1. Frame the Design

Identify the system boundary, affected people and external systems, owned responsibilities, and the specific decision or outcome. Select the functions, quality scenarios, constraints, and stakeholder concerns that can change the design. Prioritize these **architectural drivers** by impact, uncertainty, and timing, and reuse their source identifiers where available.

For Evolve, establish the observed baseline as far as the evidence allows and identify affected guarantees and prior decisions. If actual behavior diverges from an accepted design, record both and their sources. Keep current, transition, and target states identifiable. Trace consequential claims to their evidence and mark what remains assumed or unknown.

Use [Driver Prioritization](references/design-iteration.md#identify-and-prioritize-drivers) when drivers compete for attention. Use [Quality Scenarios](references/quality-attributes.md#write-a-quality-scenario) when quality expectations need observable criteria.

### 2. Compare and Refine the Design

For a material open choice, compare plausible candidates and assess retaining the current design on the same terms when one exists. Describe each candidate's relevant responsibilities, interfaces, dependencies, data authority, and release or operating boundaries. Compare candidates against the same drivers and record whether each binding constraint is met, violated, or unverified. Set aside candidates with known violations and keep feasibility provisional where a binding constraint remains unverified.

Walk the important success, failure, or change scenarios through the remaining candidates. Explain trade-offs and residual risks using the evidence available. When a high-impact claim needs measurement or an experiment, specify the check and keep the affected conclusion provisional.

Recommend a feasible direction supported by the priority drivers and evidence. When none is established, explain the blocking constraint, trade-off, or evidence gap. After a refinement, recheck the drivers it affects.

Read [Candidate Evaluation](references/design-iteration.md#compare-and-refine-candidates) for difficult comparisons and [Technology Choices](references/design-iteration.md#evaluate-architecture-level-technologies) for significant technology decisions. Use [Architecture Styles](references/architecture-styles.md) when choosing an internal dependency pattern, deployment topology, or interaction model. Use [Partitioning and Granularity](references/partitioning-and-granularity.md) when responsibilities, data, or release boundaries are open, and [Quality Tactics](references/quality-attributes.md#select-tactics-and-assess-side-effects) when choosing how to satisfy a quality scenario.

### 3. Plan for Change and Define Safeguards

Identify credible changes and the boundaries that make them easier to deliver. Decide what must be settled now and what can wait safely. For a deferred decision, record the viable interim approach, owner, revisit trigger, and latest safe decision point. Use [Decision Timing](references/design-iteration.md#time-decisions-and-manage-uncertainty) when postponement or reversal has material cost.

When an existing system must transition, use [Incremental Change Patterns](references/incremental-change-patterns.md) to sequence verifiable steps. Cover affected consumers and data, compatibility during coexistence, cutover evidence, recovery, and retirement of temporary paths. Revisit the proposed direction if no viable transition can preserve the required guarantees.

Bring material changes to approved commitments, breaking changes, irreversible steps, or risk exceptions to the accountable owner with their impacts and options. Identify which operational transition steps require separate execution authority.

For important properties that can regress as the system changes, define objective [Fitness Functions](references/fitness-functions.md) where feasible. Record the criterion, execution plan, ownership, and response to failure. Report operating state and actual results separately. Where an objective check is unavailable, record the evidence needed and how the property will be assessed.

### 4. Document the Outcome

Describe the design at the requested depth and link to owning requirements, decisions, and checks. Use [Views and Diagrams](references/views-and-diagrams.md) when selecting views or preparing a Mermaid diagram. Use [Crosscutting Concepts](references/crosscutting-concepts.md) to define material rules that span elements or views.

Record significant new or changed decisions with the [ADR Guide](references/adr-guide.md#decide-what-deserves-a-record). Use the [ADR lifecycle](references/adr-guide.md#status-and-supersession) when replacing a decision and preserve accepted decision history.

## Outputs

Use the requested format and destination for each artifact, followed by project conventions. For an artifact without a more specific location, put a full design at `system-design.md` in the project documentation directory and ADRs in its `decisions/` subdirectory. Use `docs/` if the documentation directory is unspecified. Follow the requested or project documentation language, with English as the fallback.

Use the [System Design Template](assets/system-design-template.md) and [ADR Template](assets/adr-template.md) when their formats fit the task and no specific format governs. Use only the sections needed to explain the architecture and address material gaps. Preserve unrelated content when updating an existing design. If the destination holds an unrelated artifact, choose another authorized path or confirm a new destination before writing.

For a focused decision, assessment, or amendment, return the findings, decision, or scoped update the caller needs. State the supporting evidence, unresolved decisions or risks, and next validation. For an assessment-only request, report the findings without editing artifacts.

## Verification

- Trace each relevant driver to a design response, evidence, and any remaining gap. Ensure a proposal, a design rationale, and a demonstrated result are identifiable as such. Keep unresolved hard constraints visible.
- Check responsibilities, interfaces, data authority, failure behavior, and applicable views against one another and against significant ADRs. Verify artifact links and render Mermaid diagrams where a compatible renderer is available.
- Check that planned fitness functions are distinguishable from operating checks and their outcomes. For migration, verify each affected compatibility interval, cutover criterion, recovery boundary, and retirement condition.
- State what you inspected, reasoned through, or actually ran, with environment or scope limits where relevant. Record the evidence or authorization still needed for any dependent decision.
