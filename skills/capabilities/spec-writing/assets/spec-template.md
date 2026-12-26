# Spec Template

## Coverage and Applicability

Cover the feature's purpose and scope, applicable obligations and observable acceptance outcomes. Include actors or initiating events, preconditions, and alternate or failure paths where they affect the behavior. Reference any upstream decision or external contract that governs the feature.

Combine sections or omit inapplicable sections and fields. If lifecycle state affects acceptance or the outcome of an event, cover the relevant states and transitions. Use the [output rules](../SKILL.md#outputs) for gaps in applicable behavior or criteria.

## Document Structure

Replace the angle-bracket prompts with feature content, keeping any parameters required by the acceptance notation. End each metadata line except the last with two spaces. Use the [Writing Conventions](../references/writing-conventions.md) for requirements and coverage. For Gherkin, see [Choosing the Structure](../references/gherkin-guidelines.md#choosing-the-structure).

````markdown
# Spec: <Feature Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this specification>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

## Context

<Feature purpose, intended change and applicable prior decisions. Record the
requirement wording convention and any accepted empirical assumptions with
their basis, impact and validation plan.>

## Scope

### In Scope

- <included capability and boundary>

### Out of Scope

- <explicit exclusion and boundary/rationale>

## Actors and Flow

### Actors

- **<Actor>:** <role, responsibility and relevant access boundary>

### Preconditions

- <condition needed before the main flow>

### Main Flow

<Link to relevant alternate, denial, failure or recovery scenarios.>

1. <event or actor action>
2. <observable response>
3. <completion>

## Business Rules

- **BR-001:** <explicit domain policy using the agreed normative convention>.
  _(Source: <confirmed decision or authoritative contract>)_

## Functional Requirements

- **FR-001:** <subject> MUST <one cohesive observable obligation under relevant conditions>.
  _(Source: <BR-ID, scope/flow, transition row or exact external contract>)_

## State Transitions

<Name each entity and define its states. Use separate named tables when
needed. Include the resulting state and observable effect for accepted and
rejected events. Where relevant, explain how to handle unlisted state and
event combinations, overlapping guards, and concurrent or duplicate events.>

| From State | Event   | Guard                        | Outcome                     | Observable Effect                                  |
| ---------- | ------- | ---------------------------- | --------------------------- | -------------------------------------------------- |
| <state>    | <event> | <condition or unconditional> | Accepted: <new state>       | <success effect>                                   |
| <state>    | <event> | <failed condition>           | Rejected: <resulting state> | <denial/failure and unchanged data where required> |

## Non-Functional Requirements

### NFR-001: <Quality Criterion>

<Subject> MUST <verifiable quality criterion under defined conditions>.

- **Source or Need:** <feature-specific or inherited requirement>
- **Assessment Basis:** <how to assess the stated criterion>

## Technical Constraints

- **<Constraint Name>:** <mandated restriction>.
  _(Source: <authority, exact contract section and reason>)_

## Acceptance Criteria

<Concrete scenarios in the selected notation. The example below shows the
placement of Gherkin scenarios and their IDs.>

```gherkin
Feature: <Feature Name>

  @AC-001
  Scenario: <behavior not grouped by a business rule>
    Given <relevant starting state>
    When <event>
    Then <observable result>

  Rule: BR-001 – <policy name>

    @AC-002
    Scenario: <concrete illustration of BR-001>
      Given <relevant starting state>
      When <event>
      Then <observable result>
```

### Coverage

<Map scenario IDs to their covered obligations and observable outcomes.>

| Acceptance ID | Covers                                       | Observable Outcome  |
| ------------- | -------------------------------------------- | ------------------- |
| AC-001        | <FR-ID(s), applicable state/event/guard row> | <observable result> |
| AC-002        | <BR-ID and related FR-ID(s)>                 | <observable result> |

## References

<Include genuine sources and contracts the spec relies on. Link to the
applicable section or revision when known.>

| Artifact / Section                                           | Role                                                   |
| ------------------------------------------------------------ | ------------------------------------------------------ |
| [<document title and exact section>](<verified path or URL>) | <source or implementation dependency and why relevant> |
````
