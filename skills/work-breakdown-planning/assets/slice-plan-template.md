# Slice Plan Template

## Coverage and Applicability

Use this outline for a standalone breakdown. Cover the work item's outcome and boundary, the planned slices, and the views derived from them. Omit optional metadata, headings and fields when they do not apply. Use the [Slice Quality Bar](../SKILL.md#slice-quality-bar) to check each slice's outcome, acceptance and verification.

Start slice and reference IDs at `S01` and `R01`. Give retained slices stable IDs in allocation order and append new IDs after the highest known allocation, including retired IDs. Use the slice records as the source of truth for dependencies, granularity and status under the [Status Model](../references/dependency-and-status.md#status-model) and [Sync Rules](../references/dependency-and-status.md#sync-rules).

## Document Structure

Copy the contents of the outer fence as the outline and repeat the slice block for each retained slice. Fill in Work Item and Slices first, then derive Progress, Dependency Graph and Execution Order from the records. Replace prompts with confirmed content or explicit gaps, and omit guidance and sample entries. End each metadata line except the last with two spaces.

Use the [standalone graph notation](../references/dependency-and-status.md#dependency-graph-notation) for the diagram. Use [Waves and Execution Order](../references/dependency-and-status.md#waves-and-execution-order) for the wave table and keep restrictions visible even when the recorded status is `READY`.

````markdown
# Slice Plan: <Work Item Title>

> **Status:** <Draft or Approved>  
> **Mode:** <Flat or Recursive>  
> **Owner:** <Person or role accountable for maintaining this plan>  
> **Revision:** <Current document revision under the project convention>  
> **Source:** <Work item reference>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

## Work Item

<State the observable outcome and the boundary of the work. Describe the
included behavior or deliverables and any meaningful exclusions.>

<If governing sources apply, list each with its stable reference ID and link
or path. Give the applicable section, the pinned version when relevant and
the obligation it governs. Reuse the ID of a source already in the plan.>

<If coordinated through a shared contract, identify the agreed version or
decision, the boundaries it enables, and where real integration is verified.>

<If a prerequisite applies to the plan as a whole, state its required result,
source or owner when known, and current evidence or obstacle.>

## Progress

<Count recorded statuses and granularity from the slices below. If completion
evidence is missing, stale or disputed, identify the counts as recorded progress
and point to the eligibility restriction in Execution Order.>

| Total   | READY   | BLOCKED | IN-PROGRESS | DONE    | Atomic  | Coarse  |
| ------- | ------- | ------- | ----------- | ------- | ------- | ------- |
| <Count> | <Count> | <Count> | <Count>     | <Count> | <Count> | <Count> |

## Dependency Graph

<Derive the Mermaid view from the internal dependencies and recorded statuses.
Use the given class definitions and emit one node and class assignment per
slice and one arrow per prerequisite. Replace the example IDs and edge with
the actual graph, including isolated slices.>

```mermaid
flowchart TD
    S01["S01 · <Slice title>"]
    S02["S02 · <Slice title>"]
    S01 --> S02
    classDef ready fill:#d4edda,stroke:#2e7d32,color:#000
    classDef blocked fill:#f8d7da,stroke:#c62828,color:#000
    classDef in-progress fill:#fff3cd,stroke:#b8860b,color:#000
    classDef done fill:#d1e7ff,stroke:#1565c0,color:#000
    class S01 ready
    class S02 blocked
```

## Execution Order

<Show the waves for the checked graph and explain significant decisions about
the breakdown or order. State the boundary if the graph is partial. Record
execution restrictions and the conditions for resolving them. Identify each
affected slice by ID or describe the unresolved scope when it has no slice.>

| Wave          | Slices                          |
| ------------- | ------------------------------- |
| <Wave number> | <Slice IDs and titles in order> |

## Slices

### <Slice ID, such as S01> · <Outcome Title>

| Field         | Value                                                                                                            |
| ------------- | ---------------------------------------------------------------------------------------------------------------- |
| Status        | <READY, BLOCKED, IN-PROGRESS, or DONE>                                                                           |
| Granularity   | <Atomic or Coarse>                                                                                               |
| Coarse Reason | <Coarse only. Give the remaining complexity, stopping reason and any known condition for further refinement.>    |
| Depends on    | <For each internal prerequisite, give its ID, the result it provides and why the slice needs it. Use — if none.> |

**Outcome and Scope**

<Describe the observable outcome and its owned boundary. Include meaningful
exclusions and name another slice by ID when it owns an excluded obligation.>

<If sources govern this slice, cite their IDs and relevant sections or
identifiers. For external prerequisites, give the required result, source or
owner when known, and current evidence or obstacle.>

**Acceptance Criteria**

- [ ] <AC1. Relevant precondition and observable pass condition. Include
      concrete values or thresholds when established by the owning source.
      Check the box when passing evidence supports this criterion.>

**Verification**

- <AC1. The check or manual procedure, expected observation and responsible
  observer when human judgment is required. Identify unrun checks as planned
  and link the available verified results. Map every criterion to a check.>

## Status Rules

<Summarize the standalone status model for plan readers. Explain that READY
reflects recorded internal prerequisites and point to Execution Order for
eligibility restrictions and Verification for completion evidence.>
````
