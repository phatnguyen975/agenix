# Codebase Review Template

## Coverage and Applicability

Use this template to assess codebase structure at a specific revision or in the working tree. Base findings on evidence and cite governing rules where applicable. Explain how the review's scope and limitations affect the conclusions.

Combine related sections and omit inapplicable ones unless required. Briefly explain why any required section does not apply. Confirm required metadata and omit optional fields without values. When updating a report, preserve finding IDs, linked headings, and the evidence behind earlier conclusions.

## Document Structure

Use [Coverage and Applicability](#coverage-and-applicability) to choose sections, then replace angle-bracket prompts with project-grounded content. End each metadata line except the last with two spaces. Use [Finding Classification](../references/review-and-restructuring.md#classify-and-prioritize-findings) for finding types and [Verification Coverage](../references/structural-enforcement.md#verify-coverage-and-results) for check results. Apply [Verification](../SKILL.md#verification) before delivering the findings.

````markdown
# Codebase Review: <Project or Scope Name>

> **Status:** <Report status under the project convention, such as Draft or Final>  
> **Owner:** <Person or role accountable for maintaining this report>  
> **Revision:** <Current report revision under the project convention>  
> **Last Updated:** <Date this report revision was last updated, YYYY-MM-DD>

## Purpose and Scope

<State the objective, assessment date, and examined revision or working-tree
state, including local changes in scope. Identify governing decisions or
rules and any areas excluded, sampled, or inaccessible.>

## Current Structure

<Describe the units, module ownership, interfaces, dependencies, tests, or
controls that matter to the review. Cite direct evidence and include a
focused tree of observed paths when it clarifies the boundaries.>

```text
<Observed root>/
├── <Observed path>          # <Role in the review>
└── <Related observed path>  # <Relevant boundary or consumer>
```

## Findings

<Repeat the record for each established issue or substantiated opportunity.
If there are no findings, state the examined scope and its limits.>

### <Finding ID, Such as F-01> — <Finding Title>

- **Type, Severity, and Confidence:** <Classification and its basis in
  impact and evidence>
- **Observation and Evidence:** <Observed paths, edges, manifests, behaviors,
  or check output and their sources>
- **Expected Boundary:** <Applicable rule and its authority for a
  violation, or the relevant expectation or design concern>
- **Impact and Affected Consumers:** <Observed or credible effects and
  the affected people, modules, or release units>

## Recommendations

<Link each proposed action to the findings it addresses. Explain the expected
benefit, trade-offs, prerequisites, and known ownership. When priorities
matter, order actions by impact, urgency, effort, and dependencies.>

## Comparison with Previous Review

<When a comparable review exists, link it and identify new, persisting,
resolved, or unverified issues. Explain material differences in the
affected rules, areas, or evidence.>

## Verification and Limitations

<Report actual check results and coverage. Use a compact table if it helps
scan several checks. Describe material blind spots and evidence still
needed, including how they affect the conclusions.>

| Check                       | Examined Scope                 | Result                                            | Evidence or Reason                      |
| --------------------------- | ------------------------------ | ------------------------------------------------- | --------------------------------------- |
| <Check or review criterion> | <Paths, graph, or environment> | <Passed, Failed, Not Run, Blocked, or Unverified> | <Output, source, or reason unavailable> |
````
