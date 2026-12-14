# Domain Model Template

## Coverage and Applicability

Cover the agreed scope, the concepts that matter, and the responsibilities, rules, and behavior that readers need to understand. Adapt the layout and omit headings or fields that do not apply. Where a topic does apply, resolve material gaps before finalizing.

## Document Structure

Use [Coverage and Applicability](#coverage-and-applicability) to choose sections and replace the angle-bracket prompts with confirmed content. End each metadata line except the last with two spaces. When several contexts need their own language, rules, or behavior, group the relevant sections under each context. Define a rule once and refer to it from dependent scenarios and guarantees. Keep stable identifiers when other sections or documents use them as references.

```markdown
# Domain Model: <Domain Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this PRD>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

## Purpose and Scope

<State what this model explains, the scope it covers, and meaningful exclusions.>

## Domain Concepts and Language

<Define key terms, concepts, and relationships in the domain's language.
Where identity or equality affects behavior, say what makes an instance the
same over time or makes values interchangeable. Scope terms that differ
across contexts.>

## Capabilities and Subdomains

<Group capabilities into subdomains where useful. Include strategic
classifications only when they inform a decision and have a clear basis.>

## Responsibilities and Boundaries

<Identify the actors, roles, or models that own important decisions. When
distinct contexts matter, state where each model applies and which
capabilities it covers. Record external responsibilities at the boundary.>

## Rules

| Rule                                       | Conditions and Exceptions                  | Source                                  |
| ------------------------------------------ | ------------------------------------------ | --------------------------------------- |
| <Confirmed rule, with an ID if referenced> | <When it applies and supported exceptions> | <Authoritative requirement or decision> |

## Behavior and Outcomes

### <Scenario or Decision>

- **Trigger:** <Action, occurrence, or condition that starts the scenario>
- **Starting Conditions:** <Relevant starting state or facts the decision needs>
- **Decision:** <Decision owner and applicable rules, where relevant>
- **Outcomes:** <Required results, state changes, and applicable refusals>

<Describe lifecycle restrictions, events, or reactions where they affect
behavior. If modeling a domain service, name the operation and its inputs
and results. Repeat the scenario block where useful.>

## Dependencies and Exchanges

<State the direction and scope of model influence. Use a relationship pattern
if it explains the arrangement. For exchanges, identify the sender, recipient,
and purpose. Record material translations, timing, or obligations.>

## Consistency and Invariants

<State what must hold, when, and who can enforce it. Refer to the governing
rules if defined elsewhere. If using an aggregate, identify its root and
the state it governs. Explain how cross-boundary coordination or failure
affects the guarantee.>
```
