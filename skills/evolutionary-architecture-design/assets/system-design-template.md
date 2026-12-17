# System Design Template

## Coverage and Applicability

Use for a system or subsystem design that needs a durable architecture description. Cover the purpose and boundary, architectural drivers, important structure, design rationale, and verification approach within the agreed scope. Keep other sections only when they explain a material requirement, decision, dependency, or risk. Merge related sections when it improves readability and link to records that already own the details.

For topics that apply, identify consequential gaps and their next action. Use the actual state of the design revision and the people or roles established by the project. Omit metadata fields that the project's conventions do not use. Leave material ownership or approval gaps explicit.

## Document Structure

Replace each angle-bracket prompt with project-grounded content and omit inapplicable sections or fields. End each metadata line except the last with two spaces. Preserve identifiers and link to their owning requirements and decision records. When a diagram helps answer a stakeholder question, use [Views and Diagrams](../references/views-and-diagrams.md#choose-the-view) to select a view and represent it in Mermaid.

```markdown
# System Design: <System or Subsystem Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this design>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

## Purpose and Scope

<Explain what the system does, who depends on it, and which responsibilities
this design covers. Define meaningful exclusions and the design state covered.>

## Context and External Interfaces

<Identify relevant actors, clients, and external systems. Describe the direction,
purpose, and obligations of significant exchanges, including trust or ownership
boundaries where they affect the design.>

## Architectural Drivers

<Identify architecturally significant functions, quality requirements, binding
constraints, and material stakeholder concerns, with sources and priorities.
Show which constraints are met, violated, or unverified for the design under
discussion.>

<Reference owned criteria or use a scenario entry when a quality requirement
needs its own description.>

### <Quality Scenario Identifier and Name>

- **Source of Requirement:** <Stakeholder or owning requirement>
- **Stimulus Source:** <Who or what initiates the stimulus>
- **Stimulus:** <Event, fault, request, or change>
- **Environment:** <Relevant conditions or workload>
- **Artifact:** <System, interface, or element affected>
- **Response:** <Required observable behavior>
- **Response Measure:** <Agreed criterion under these conditions, or how it will be confirmed>

## Solution Strategy and Trade-Offs

<Summarize how the proposed or accepted direction addresses the key drivers,
including the material trade-offs, consequences, and limits of the evidence.
Link to ADRs that own detailed comparisons and rationale. If the direction
remains open, state the blocker and what is needed to decide. Identify relevant
technology mandates, retained choices, and open or proposed decisions.>

## Structure and Data Ownership

<Show significant parts, their responsibilities, and allowed dependencies.
Describe data authority, invariants, and consistency across boundaries where
they affect the design. Describe the appropriate levels of decomposition.>

## Runtime Behavior

<Describe scenarios whose interactions, state changes, failure handling, or recovery
explain a material decision. Identify the participating elements, external result,
and relevant guarantees.>

## Deployment and Operations

<Map logical elements to runtime environments or devices where relevant. Explain
release boundaries, scaling and fault isolation, operational responsibilities,
and dependencies that affect running or recovering the system.>

## Crosscutting Concepts

<Explain shared norms such as authorization across boundaries, retry semantics,
or telemetry. Name the affected elements, obligations, ownership, and how
exceptions or failures are handled.>

## Evolution and Transition

<Describe foreseeable changes and how the design accommodates them. For an
existing system with a transition, show the observed baseline, the transition
steps, and the target, including affected contracts, data authority,
compatibility, cutover evidence, recovery, and retirement. For each deferred
decision, record the safe interim approach, revisit condition, latest safe
decision point, owner, and next action.>

## Verification and Fitness Functions

<Trace applicable drivers to design responses and the appropriate evidence or
verification plan. State what was inspected, analyzed, or executed and under
what conditions. Identify material gaps and next validation. Use a fitness
function entry for each justified recurring check.>

### <Fitness Function Identifier and Name>

- **Property:** <Architectural property and affected driver or decision>
- **Method and Data:** <Evidence source, scope, environment, and sample as applicable>
- **Criterion:** <Objective condition or proposed criterion awaiting confirmation>
- **Execution:** <Owner, trigger or cadence, and actual execution state>
- **Response:** <Action and responsible role if the criterion fails>
- **Result:** <Latest supported outcome and evidence, or whether the check remains unrun or unknown>

## Risks and Open Decisions

<Describe material residual risks, assumptions, technical or transition debt,
and unresolved decisions. Include impact, accountable owner or decision
needed, and mitigation or revisit conditions. Link any authorized exception.>

## Related Records and Terms

<Link relevant decisions, requirements, and supporting evidence. Define terms
here only where local meaning would otherwise be ambiguous.>
```
