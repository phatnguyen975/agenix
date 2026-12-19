# Codebase Design Template

## Coverage and Applicability

Use this outline to document the requested scope, source boundaries, important decisions, rules, and verification for an initial or evolving codebase. Include details on ownership, contributor navigation, or transitions when they affect the design. Combine related sections and omit inapplicable sections and fields. Give a brief reason where the caller requires an inapplicable section.

Use confirmed metadata when available and omit optional fields that lack a value. For a required field whose value is unknown, indicate that it is pending. Keep material revision, ownership, compatibility, or approval gaps visible. When revising a design, preserve identifiers and links that readers use, and keep unaffected decisions and coverage.

## Document Structure

Use [Coverage and Applicability](#coverage-and-applicability) to choose sections, then replace angle-bracket prompts with project-grounded content. End each metadata line except the last with two spaces. Consult the applicable guidance on [source and release layout](../references/repository-layout.md#map-source-and-release-layout), [file placement](../references/repository-layout.md#place-files-and-directories), [contributor instructions](../references/repository-layout.md#map-contributor-instructions), [structural conventions](../references/structural-conventions.md#choose-conventions-that-affect-boundaries), [test discovery and execution](../references/test-layout.md#record-discovery-and-execution), and [enforcement records](../references/structural-enforcement.md#record-the-control). Apply [Verification](../SKILL.md#verification) to the completed design.

````markdown
# Codebase Design: <Project or Scope Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this design>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

## Purpose and Scope

<Describe the intended outcome, the parts of the codebase in scope,
meaningful exclusions, and the current baseline when applicable.
Link the requirements, constraints, conventions, and accepted decisions
that govern the design.>

## Drivers and Decisions

<Explain the constraints and expected changes that drive the design. For a
consequential decision, record the choice, viable alternatives, trade-offs,
affected consumers, decision status and authority, and applicable revisit
conditions. Link to existing records that own those decisions.>

## Repository and Release Layout

<Show the significant source, build, release, shared, and support locations
in an annotated tree. Label the view as observed or proposed. Explain how
the relevant source paths and build targets contribute to what ships.>

```text
<Codebase root>/
├── <Source or release-unit path>/  # <Responsibility or role>
│   └── <Key entry or build path>   # <Entry point or build definition>
└── <Other relevant path>           # <Purpose or owner>
```

<Add a compact table only if readers need release details beyond the tree.
Combine this section with module layout when one tree covers both.>

| Release Unit | Build Targets and Inputs          | Ownership          | Release Boundary                              |
| ------------ | --------------------------------- | ------------------ | --------------------------------------------- |
| <Unit>       | <Relevant targets or definitions> | <Accountable role> | <What is published, deployed, or distributed> |

## Source Organization and Module Boundaries

<Explain the primary grouping and any internal patterns that affect change
locality, access, or navigation. Add a focused tree for a unit or module whose
entry points, extension paths, or required source locations need more detail.>

```text
<Unit or module root>/
├── <Entry or interface path>  # <Consumers and intended access>
└── <Implementation path>/     # <Owned behavior or extension point>
```

<Describe module responsibilities, ownership, interfaces, and consumers.
Where a module occupies several paths, show how those paths belong together.
Use a compact catalog only when readers need to compare several modules.>

| Module       | Responsibility and Owner         | Public Surface and Consumers                           |
| ------------ | -------------------------------- | ------------------------------------------------------ |
| <Name or ID> | <Owned responsibility and owner> | <Supported interface and consumers, or internal scope> |

## Dependency Rules

<Define the dependency relation, direction, scope, allowed edges, and
material exclusions. Identify intended and observed edges when both appear.
Use a separate graph when it clarifies the relationship. Define each binding
allowlist once and refer to it from related rules and views.>

- **<Rule ID and name, such as DR-01>** — <State the scope, allowed or
  forbidden edges, any bounded exception, the governing authority or
  proposed status, and the control or gap.>

## Shared Code and Contracts

<Identify deliberately shared code and independently evolving interfaces.
Record who owns each one, where consumers find the supported interface,
which consumers rely on it, and who verifies its compatibility and release
obligations. Link to the governing rule and contract source.>

## Structural Conventions and Contributor Instructions

<Record conventions that affect where code belongs or how boundaries are
used. Give rules stable identifiers, such as CV-01, where they are referenced.
For each relevant instruction scope, give its location and parent, owned
responsibilities, applicable rules, and the source of verified checks.
Include a representative placement decision where it helps contributors.>

## Test Layout

<Map applicable test strategy checks or boundaries to their locations,
owners, and exercised interfaces. Use test paths from the trees where
available. Cover integration and contract verification, fixtures and
doubles, and packaging or execution constraints where they apply. Mark
proposed tests and established checks clearly.>

## Structural Enforcement

<Repeat the control record for each significant check, review criterion,
or enforcement gap. Refer to rule IDs where available.>

### <Control ID, Such as EN-01> — <Control Title>

- **Coverage:** <Rules, paths, edges, and material blind spots>
- **Mechanism and Owner:** <Check or review criterion, run stage, and owner,
  or explicit gap and next action>
- **Status and Evidence:** <Implementation status and observed execution
  result or reason it is unavailable>

## Transition and Recovery

<For evolution, link target changes to the current evidence and affected
consumers. Sequence verifiable steps with owners, prerequisites, path or
dependency changes, acceptance criteria, and compatibility windows where
applicable. State how to recover and when temporary paths or allowances
can be removed.>

## Risks and Open Decisions

<Identify unresolved decisions, the affected scope, and evidence or
authority needed. State what can proceed and what depends on resolution.>
````
