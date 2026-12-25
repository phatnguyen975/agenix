# System Design Template

## Coverage and Applicability

Use this template to document the architecture of a system or subsystem when no other format is specified. Define its purpose and boundaries, explain how architectural drivers shape the structure and key decisions, and describe how to verify the design against those drivers. Combine related sections and include additional detail only when it clarifies a requirement, trade-off, dependency, or risk. Use confirmed revision details and project roles, and omit optional metadata without a value.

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
- **Response Measure:** <Agreed criterion under these conditions>

## Solution Strategy and Trade-Offs

<Explain how the chosen direction addresses the drivers and technology
constraints. Summarize trade-offs and evidence limits. Link to ADRs for
detailed comparisons and rationale.>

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
compatibility, cutover evidence, recovery, and retirement. For an agreed
deferral, identify the interim design, owner, trigger, and latest safe
time to reassess.>

## Verification and Fitness Functions

<Trace applicable drivers to design responses and the appropriate evidence or
verification plan. State what was inspected, analyzed, or executed and under
what conditions. Specify any further checks needed. Use a fitness
function entry for each justified recurring check.>

### <Fitness Function Identifier and Name>

- **Property:** <Architectural property and affected driver or decision>
- **Method and Data:** <Evidence source, scope, environment, and sample as applicable>
- **Criterion:** <Observable pass condition and its source>
- **Execution:** <Owner, trigger or cadence, and actual execution state>
- **Response:** <Action and responsible role if the criterion fails>
- **Result:** <Latest supported outcome and evidence, or whether the check remains unrun or unknown>

## Risks and Mitigations

<Describe residual risks and technical or transition debt. Identify
the impact, owner, mitigation, and conditions for reassessment.
Link any authorized exception.>

## Related Records and Terms

<Link relevant decisions, requirements, and supporting evidence. Define terms
here only where local meaning would otherwise be ambiguous.>
```
