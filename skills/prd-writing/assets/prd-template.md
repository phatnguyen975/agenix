# PRD Template

## Coverage and Applicability

Cover the problem and affected users or consuming systems, goals and success criteria, scope and meaningful exclusions, and requirements with their verification basis. Keep that coverage when combining headings or using a project format.

Include other topics when they affect a decision, product behavior or verification. Omit inapplicable headings and fields. Treat missing information about an applicable topic as a gap. Describe journeys at the depth needed to explain material interactions and outcomes.

## Document Structure

Replace the angle-bracket prompts with actual content. End each metadata line except the last with two spaces. Repeat the journey and requirement blocks for applicable entries, using the headings for stable anchors. Follow the [Writing Conventions](../references/writing-conventions.md) for requirement wording, success criteria and ID allocation.

```markdown
# PRD: <Product or Feature Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this PRD>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>  
> **Baseline:** <Parent or prior baseline document, revision if known; omit if absent>

## Executive Summary

<If useful for readers, summarize the problem, affected users, proposed change and
intended outcome.>

## Problem and Affected Users

<Describe the current situation, who is affected, their context and the impact.
Link evidence and identify consequential hypotheses.>

## Goals and Success Criteria

<State the intended product outcomes and how each will be evaluated. If a
criterion depends on a starting point, cite the measurement baseline or its
collection plan.>

## Scope

<Define the product or feature boundary, included capabilities, meaningful
exclusions and any applicable release boundary. For a feature, identify the
parent product and cite any inherited obligations that apply.>

## User Journeys

### UJ-01: <Journey Name>

<Identify the actor, linked goal, trigger and observable outcome. Describe
meaningful interactions and any material alternate, failure or recovery path.>

## Functional Requirements

### FR-01: <Requirement Name>

<State the observable obligation and its conditions.>

- **Source or Need:** <Reference to the journey, goal, constraint or other
  authoritative source.>
- **Verification Basis:** <Check to perform and the result that passes.>

## Non-Functional Requirements

### NFR-01: <Requirement Name>

<State the quality obligation and applicable operating conditions.>

- **Source or Need:** <Reference to the goal, journey, constraint or other
  authoritative source.>
- **Verification Basis:** <Check to perform and the result that passes.>

## Constraints

<State confirmed limits that shape the product and give their source, applicable
scope and rationale.>

## Data Overview

<Describe the information the product needs or produces when it affects scope
or behavior. Reference the applicable data requirements.>

## Assumptions

<Describe each accepted empirical assumption, its basis, the impact if it is
false and who will validate it, how and by when.>

## Dependencies and Risks

<Describe material dependencies and risks, affected outcomes, required readiness
or response, and accountable parties.>

## Glossary and References

<Define terms needed to interpret the PRD and link its supporting sources.>
```

For a requested working draft, record unresolved items only as permitted by the [output rules](../SKILL.md#outputs).
