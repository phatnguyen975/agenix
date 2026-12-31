# <Concern> Conventions

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this document>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

<Replace placeholders with confirmed engineering rules for this concern, keep two
trailing spaces on each metadata line except the last, omit inapplicable sections
and remove all angle-bracket authoring instructions when rendering.>

## Scope and Rationale

<Identify the product boundaries, release units, languages or workflows governed by these
rules, state meaningful exclusions and link the approved PRD or blueprint decisions that
require them.>

## Rules and Enforcement

<Assign each rule a stable ID (e.g. CONV-SEC-01), name the automated check or manual review
that enforces it (noting checks still planned for scaffold) and state when it runs. Group
rules under H3 topics when a concern spans multiple areas; omit H3 headings when one
table is clear enough.>

| Rule ID     | Requirement              | Applies To | Enforcement              | Pass Condition      |
| ----------- | ------------------------ | ---------- | ------------------------ | ------------------- |
| <Stable ID> | <Rule and source or ADR> | <Scope>    | <Check and when it runs> | <Verifiable result> |

## Patterns and Examples

<Document reusable formats or conventions that do not fit a table cell (e.g. error
envelope, structured log fields or naming patterns) and show minimal compliant vs
violating examples referencing each Rule ID. Omit this section when the rules are
self-explanatory.>

## Exceptions

<Omit this section when no exceptions apply. Record each approved exception with its
bounded scope, rationale, compensating check and revisit trigger.>

| Rule ID   | Scope     | Rationale             | Compensating Check and Revisit  |
| --------- | --------- | --------------------- | ------------------------------- |
| <Rule ID> | <Bounded> | <Why it is necessary> | <Safeguard and revisit trigger> |
