---
name: codebase-design
description: Design, evolve, or review how a codebase is organized. Use when deciding where code belongs, how its parts fit together, or what structural changes would make it easier to maintain.
metadata:
  author: phatnguyen975
  version: "1.0"
---

# Codebase Design

## Purpose and Scope

Design or assess how source code and tests are organized. Define where changes belong, what each module owns, how callers use its interfaces, and how maintainers and coding agents find and verify structural rules. Match the structure to the project's responsibilities and toolchain. Apply the method to a focused placement decision, a module or release unit, or the whole codebase.

- **Design** establishes the initial structure or defines a target for an existing codebase. Include a transition when the change needs staged verification, compatibility, or recovery.
- **Review** assesses the existing structure and recommends improvements based on evidence. When the request also calls for a target structure or detailed migration, use Design for that part.

Map applicable product, domain, runtime architecture, API, data, and test strategy decisions to source boundaries, interfaces, and test locations. Raise conflicts with the owners of those decisions. Detailed behavior, contract schemas, UI appearance, deployment topology, test strategy, and general feature implementation are outside the skill's scope.

## Inputs

Start with the requested outcome, affected scope, and relevant constraints. Use applicable requirements, project instructions, and accepted decisions. Identify the requested deliverable and any language, format, or destination requirements.

- **Design.** Identify the responsibilities to organize, the expected changes and consumers, and what the project plans to build or release. Check which toolchain constraints are known and relevant to placement or access.
- **Evolution.** Identify the current structure, why it needs to change, and the behavior and rules that must be preserved. Where compatibility could change, identify the affected interfaces and supported consumers or releases.
- **Review.** Identify the code state to assess, the question prompting the review, and any governing rules or comparison baseline. Check which areas can be examined and record any evidence or access limits.

For existing code, gather the evidence the task needs from source, tests, manifests, imports and exports, applicable design records, and check results. Use the caller's evidence where available, and check what it covers before relying on it.

When missing or conflicting evidence leaves a material choice unresolved, ask the accountable person and keep dependent choices provisional. Use stated, reversible assumptions for minor gaps and continue the supported work. Record what would resolve material uncertainties.

## Workflow

Apply the steps that fit the requested outcome. Open linked guidance only for decisions, checks, or deliverables that need it.

### 1. Establish Scope and Evidence

Identify the existing or proposed build targets, packages, release units, and modules that matter to the task. Use the [boundary distinctions](references/repository-layout.md#identify-build-and-release-boundaries) to map what ships, what the tooling recognizes, and where code responsibilities belong.

For work covering the whole codebase, inventory the relevant units, shared packages, and cross-unit boundaries before deeper inspection. Scale depth according to risk and report inaccessible or sampled scope. For existing code, distinguish governing decisions and proposed changes from evidence of current structure and check results. Cite the source of material evidence, including summaries supplied by the caller.

### 2. Make or Assess Structural Decisions

In Design, start with the responsibility and expected changes. Establish the owning unit and module, public access, and permitted dependencies. Retain a viable existing structure when it meets the drivers.

For a material open choice, compare plausible options using the same constraints, show the consequences for consumers and contributors, and identify feasibility checks. Obtain a decision from the accountable owner before adopting a material new commitment, and reuse applicable recorded approvals. Documenting a proposal, adopting it, and editing source each require the applicable authority.

In Review, assess observed boundaries against applicable rules and examine evidence of change friction or risk. Use [Assess the Current Structure](references/review-and-restructuring.md#assess-the-current-structure) and [Classify and Prioritize Findings](references/review-and-restructuring.md#classify-and-prioritize-findings) to distinguish established violations, evidenced risks, and improvement opportunities. Deliver findings and proposed recommendations at the requested depth.

| Decision                                                   | Guidance                                                                                                                                                                                                            |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Map source roots and release units                         | [Map Source and Release Layout](references/repository-layout.md#map-source-and-release-layout)                                                                                                                      |
| Group code within a unit or select an internal pattern     | [Choose a Primary Grouping](references/code-organization-strategies.md#choose-a-primary-grouping) and [Choose Module-Internal Patterns](references/code-organization-strategies.md#choose-module-internal-patterns) |
| Define module ownership and public access                  | [Derive Modules from Responsibilities](references/module-design.md#derive-modules-from-responsibilities) and [Define the Public Surface](references/module-design.md#define-the-public-surface)                     |
| Decide whether a module should split, merge, or stay as is | [Choose Whether to Split, Merge, or Retain](references/module-design.md#choose-whether-to-split-merge-or-retain)                                                                                                    |
| Define permitted dependencies                              | [Specify Dependency Rules](references/dependency-rules.md#specify-dependency-rules)                                                                                                                                 |
| Investigate or redesign a static cycle                     | [Resolve Static Cycles](references/dependency-rules.md#resolve-static-cycles)                                                                                                                                       |
| Govern shared code or independently evolving contracts     | [Assign Ownership for Shared Code](references/dependency-rules.md#assign-ownership-for-shared-code) and [Protect Consumer Compatibility](references/dependency-rules.md#protect-consumer-compatibility)             |
| Decide where new or existing files belong                  | [Place Files and Directories](references/repository-layout.md#place-files-and-directories)                                                                                                                          |
| Define rules for recurring placement or access decisions   | [Define Structural Conventions](references/structural-conventions.md#define-structural-conventions)                                                                                                                 |
| Make guidance discoverable to maintainers and agents       | [Map Contributor Instructions](references/repository-layout.md#map-contributor-instructions)                                                                                                                        |
| Place tests, fixtures, and test support                    | [Place Tests at Their Owning Boundary](references/test-layout.md#place-tests-at-their-owning-boundary) and [Define Access and Test Support](references/test-layout.md#define-access-and-test-support)               |

### 3. Define Checks and Plan Changes

In Design, tie important structural rules to a concrete check, a review criterion, or an explicit gap. Reuse applicable controls and [select a mechanism](references/structural-enforcement.md#select-an-enforcement-mechanism) where one is needed. [Record coverage](references/structural-enforcement.md#record-the-control) and [account for existing violations](references/structural-enforcement.md#manage-existing-violations) if a check is being introduced. In Review, assess relevant existing controls and report evidence or gaps.

When designing a change to existing boundaries, [define the current-to-target change](references/review-and-restructuring.md#define-the-current-to-target-change). For changes that need a transition, [plan the sequence](references/review-and-restructuring.md#plan-the-transition) with consumer compatibility, verification, and recovery. Apply source changes within the granted implementation scope. After an authorized structural change, reconcile affected design records, placement guidance, and contributor links within scope, and report outstanding updates.

## Outputs

Return a focused decision or findings in the requested format. For a fuller deliverable, use the caller's format, an applicable existing document or project convention, or the [Codebase Design Template](assets/codebase-design-template.md#document-structure) or [Codebase Review Template](assets/codebase-review-template.md#document-structure). A design records the intended structure and decision status. A review records the examined code state, coverage, findings, and proposed improvements.

Save when a file is requested or writing is otherwise authorized. Use the caller's destination, the identified document for a revision, or the project documentation location. If the project root is known and no documentation location is established, use `docs/codebase-design.md` or `docs/codebase-review.md` under that root.

Before replacing an occupied destination for a new document, confirm that replacement is within scope or use another authorized location. Follow the requested or project documentation language, with English as the fallback. Apply [Verification](#verification) before delivering the result.

## Verification

- In Design, [walk a representative change](references/code-organization-strategies.md#walk-through-a-representative-change) through ownership, placement, access, and tests. Check proposed edges against the intended rules and verify that any directory tree reflects the build and placement constraints. If the design proposes contributor instructions, trace the route from the entry point to the governing guidance.
- In Review, verify that the examined scope supports the conclusions and that each material finding traces to evidence. Compare observed edges with governing rules using the stated dependency model. Label unresolved facts and inspection limits.
- Check consequential design choices and proposed improvements against constraints, consumers, and decision authority. For a transition, check each affected compatibility interval, acceptance criterion, and applicable recovery step.
- Trace the structural rules in scope to concrete mechanisms or gaps. [Verify coverage and results](references/structural-enforcement.md#verify-coverage-and-results) and report the checks that actually ran. For a new or changed checker, exercise a compliant case and a known violation when execution is available.
- Read back any saved artifact. Check references, stable identifiers, path and status accuracy, and whether approved and provisional decisions are clear to a future maintainer.
