# Architecture Decision Record Template

## Coverage and Applicability

Use for one significant decision and follow established project conventions. Apply the [ADR Guide](../references/adr-guide.md#write-the-record) to choose the evidence and rationale to include.

Replace the angle-bracket prompts with sourced content and omit optional fields or sections with no applicable information. When naming people or roles in YAML, use a list and quote or escape the values as needed.

## Document Structure

```markdown
---
status: "<Documented status from the ADR lifecycle>"
date: "<Documented creation or most recent status change date, YYYY-MM-DD, if known>"
decision-makers:
  - "<Authorized person or role, if known>"
---

# <Title of the Architectural Decision>

## Context and Drivers

<State the question to resolve, why it matters now, and the relevant scope,
requirements, constraints, and evidence.>

## Options Considered

<Describe the actual alternatives and compare their relevant trade-offs against
the same drivers. Explain why alternatives are infeasible if a binding constraint
leaves only one option.>

## Decision

<State the choice and explain how the architectural drivers shaped it.
Cite the basis for the current status. When the status changes, explain
why and preserve the original rationale.>

## Consequences

<Describe material benefits, costs, risks, effects on consumers and operations,
and reversal implications.>

## Confirmation

<When applicable, describe how to confirm the decision, where evidence will be
recorded, and what would trigger reconsideration. Link any existing check.>

## Related Decisions and Sources

<Link supporting material where relevant. For a replacement, link the prior decision
and describe the lifecycle relationship and any condition for taking effect.>
```
