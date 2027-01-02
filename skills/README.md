# Agenix — Skill Catalog

Use [workflows](#workflow-skills) to coordinate Agenix delivery stages, [capabilities](#capability-skills) for standalone engineering tasks and [toolkits](#toolkit-skills) for platform-specific tools and guidance.

## Directory Structure

```text
skills/
├── README.md          # Skill catalog and upstream sources
├── workflows/         # Agenix entry points for guidance and each stage of delivery
├── capabilities/      # Reusable methods for planning, design, development and verification
└── toolkits/          # Specialized skills grouped by platform
    └── web/           # Web design, implementation, browser testing and performance
```

Each skill lives in its own directory. Start with its `SKILL.md` and load supporting references, scripts or assets only when needed.

## Maintaining This Catalog

- Link each skill to its local `SKILL.md`, keep entries aligned with each skill's current path and scope and remove retired skills.
- List workflows in delivery order after `guide`. Sort capabilities and each toolkit alphabetically.
- Group toolkit skills by platform and register any new platform directory in each host manifest.
- Record upstream source and exact pinned revision for each imported skill, keeping `LICENSE` and required notices beside it.

## Workflow Skills

Start with `guide` for read-only navigation and usage help. Each executable phase in `workflows/` runs only on explicit human invocation and coordinates the steps, approvals and evidence for its outcome.

| Skill                                           | Purpose and Use                                                                                                 |
| ----------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| [guide](workflows/guide/SKILL.md)               | Explain Agenix workflows, invocation syntax, next actions and troubleshooting without changing project state.   |
| [setup](workflows/setup/SKILL.md)               | Configure project settings, root instructions and artifact CI, or verify contributor readiness.                 |
| [product](workflows/product/SKILL.md)           | Define product requirements and map approved requirements, journeys and quality goals to demonstrable features. |
| [architecture](workflows/architecture/SKILL.md) | Design the shared architecture, engineering conventions and verification strategy for the approved product.     |
| [scaffold](workflows/scaffold/SKILL.md)         | Turn the approved architecture into a runnable foundation with verified checks and contributor instructions.    |
| [spec](workflows/spec/SKILL.md)                 | Specify a feature's behavior, acceptance criteria and applicable interfaces, data impact and web prototype.     |
| [plan](workflows/plan/SKILL.md)                 | Choose a feature delivery strategy and plan verifiable tickets with dependencies and integration coverage.      |
| [build](workflows/build/SKILL.md)               | Plan verifiable tasks for a ticket and implement approved changes with verification evidence.                   |
| [review](workflows/review/SKILL.md)             | Assess ticket changes and evidence against approved specification and checks before delivery.                   |
| [ship](workflows/ship/SKILL.md)                 | Deliver a reviewed ticket through its implementation PR and verify ticket and feature completion.               |

## Capability Skills

Use a skill in `capabilities/` directly for standalone engineering tasks or as a reusable method inside a workflow.

| Skill                                                                                      | Purpose and Use                                                                                                                                                                                |
| ------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [api-contract-design](capabilities/api-contract-design/SKILL.md)                           | Design, revise or review API contracts for network or messaging interfaces. Select protocols, define what consumers can rely on and assess compatibility with existing integrations.           |
| [autonomous-git-workflow](capabilities/autonomous-git-workflow/SKILL.md)                   | Follow the project's Git workflow for authorized operations on history, branches, worktrees, commits and remotes. Handle conflicts, pull requests, merges, recovery and releases within scope. |
| [ci-cd-engineering](capabilities/ci-cd-engineering/SKILL.md)                               | Build and maintain reliable CI/CD pipelines for automated verification and safe software delivery. Decide how checks run and which results block merges or releases.                           |
| [code-review](capabilities/code-review/SKILL.md)                                           | Review a bounded code change against requirements and quality criteria without editing it. Report findings, supporting evidence, coverage gaps and a reasoned verdict.                         |
| [code-simplification](capabilities/code-simplification/SKILL.md)                           | Assess opportunities to simplify code or refactor it for clarity. Confirm that relevant tests pass before editing and verify that the refactor preserves observable behavior.                  |
| [codebase-design](capabilities/codebase-design/SKILL.md)                                   | Design or review the organization of source code and tests. Define where changes belong, what each module owns, how modules interact and how to verify structural rules.                       |
| [codegraph-intelligence](capabilities/codegraph-intelligence/SKILL.md)                     | Use the project's CodeGraph CLI and a usable index to map unfamiliar code, trace symbol relationships, assess potential change impact and identify candidate tests.                            |
| [context-priming](capabilities/context-priming/SKILL.md)                                   | Establish the context needed to start, resume or redirect a task. Reconcile relevant instructions, earlier decisions, repository state and evidence before proceeding.                         |
| [data-impact-analysis](capabilities/data-impact-analysis/SKILL.md)                         | Assess how a change affects stored data and its consumers, even when the schema stays the same. Identify compatibility risks, migration needs and what to verify.                              |
| [database-design](capabilities/database-design/SKILL.md)                                   | Design an initial logical or physical data model for a relational or document database. Use business rules and access patterns to define ownership, relationships and integrity constraints.   |
| [domain-modeling](capabilities/domain-modeling/SKILL.md)                                   | Create or revise a model in the domain's own language. Define concepts, relationships, boundaries and responsibilities, and explain how business rules shape behavior.                         |
| [evolutionary-architecture-design](capabilities/evolutionary-architecture-design/SKILL.md) | Design, assess or evolve software architecture. Compare options against requirements and constraints, record significant decisions and use fitness functions to guide incremental change.      |
| [grilling](capabilities/grilling/SKILL.md)                                                 | Interview the user in focused rounds when requested or when several open choices could materially change an idea, plan or decision. Summarize confirmed decisions and open questions.          |
| [handoff](capabilities/handoff/SKILL.md)                                                   | Write a Markdown handoff when pausing or transferring unfinished work. Capture the goal, current state, decisions, evidence, blockers and next action so the recipient can resume.             |
| [ideation](capabilities/ideation/SKILL.md)                                                 | Explore or compare alternative directions for a product, feature or process. Develop a chosen direction into a concept with explicit trade-offs, assumptions and a validation plan.            |
| [incremental-implementation](capabilities/incremental-implementation/SKILL.md)             | Implement a defined change in small increments as their prerequisites are met. Verify each increment and check the combined result against the acceptance criteria.                            |
| [prd-writing](capabilities/prd-writing/SKILL.md)                                           | Create or revise a product requirements document (PRD) for a product or significant feature. Connect user needs and journeys to scope, traceable requirements and success measures.            |
| [spec-writing](capabilities/spec-writing/SKILL.md)                                         | Create or revise a feature specification. Define observable behavior, business rules, relevant state transitions and quality criteria. Trace requirements to concrete acceptance scenarios.    |
| [systematic-debugging](capabilities/systematic-debugging/SKILL.md)                         | Investigate unexpected or intermittent failures, incorrect results and performance regressions. Test hypotheses to isolate the cause and verify any authorized fix or mitigation.              |
| [tdd](capabilities/tdd/SKILL.md)                                                           | Use Red–Green–Refactor for features, fixes and other behavior changes. Verify that refactors preserve behavior or design test cases independently of implementation.                           |
| [test-strategy-design](capabilities/test-strategy-design/SKILL.md)                         | Design, revise or assess a risk-based test strategy. Decide what to verify, where and when checks should run and what evidence they must provide for implementation or release decisions.      |
| [work-breakdown-planning](capabilities/work-breakdown-planning/SKILL.md)                   | Break scoped work into verifiable slices for handoff or execution. Define acceptance criteria and verification for each slice, then order the work by its dependencies.                        |

## Toolkit Skills

Use a skill in `toolkits/` for platform- or framework-specific tools and guidance, standalone or inside a workflow. Imported skills record their upstream source and pinned revision, with `LICENSE` and required notices stored beside each skill.

### Web Toolkit

Skills under `toolkits/web/` for web design, implementation, browser testing and performance.

| Skill                                                                            | Purpose and Use                                                                                                       | Upstream Source                                                                                                                                                            | Revision                                   |
| -------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| [accessibility](toolkits/web/accessibility/SKILL.md)                             | Evaluate web accessibility against WCAG criteria using source inspection, browser evidence and manual checks.         | [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills/tree/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/accessibility)                       | `afa8da942115f2961fdbfa80807ea0b232ff6c00` |
| [design-system](toolkits/web/design-system/SKILL.md)                             | Define, extend and review web design tokens, themes, component variants and states, CSS custom properties and usage.  | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/6232af2d96dd32274d7fbbac67c3ae3f3fffc71d/.claude/skills/design-system) | `6232af2d96dd32274d7fbbac67c3ae3f3fffc71d` |
| [frontend-design](toolkits/web/frontend-design/SKILL.md)                         | Set a visual direction and translate it into intentional typography, composition and interface details.               | [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design)                                             | `719bc4d770751e89b8937629f83a2f87bcdef070` |
| [playwright-cli](toolkits/web/playwright-cli/SKILL.md)                           | Replay browser interactions with Playwright CLI and capture screenshots, snapshots or other browser evidence.         | [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli/tree/e21cc1fbaaff0f57dedc4e1a07f174978f729403/skills/playwright-cli)                                | `e21cc1fbaaff0f57dedc4e1a07f174978f729403` |
| [react-testing](toolkits/web/react-testing/SKILL.md)                             | Verify React components and hooks with observable assertions, isolated providers and network mocks.                   | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/react-testing)                                                         | `88e768f5966094ce7ee163d205ce61c0a566ae31` |
| [ui-styling](toolkits/web/ui-styling/SKILL.md)                                   | Implement responsive components, design tokens and themes with Tailwind CSS and shadcn/ui.                            | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/6232af2d96dd32274d7fbbac67c3ae3f3fffc71d/.claude/skills/ui-styling)    | `6232af2d96dd32274d7fbbac67c3ae3f3fffc71d` |
| [ui-ux-pro-max](toolkits/web/ui-ux-pro-max/SKILL.md)                             | Find UI design recommendations for a product and stack, including styles, palettes, typography and interaction rules. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/6232af2d96dd32274d7fbbac67c3ae3f3fffc71d/.claude/skills/ui-ux-pro-max) | `6232af2d96dd32274d7fbbac67c3ae3f3fffc71d` |
| [vercel-composition-patterns](toolkits/web/vercel-composition-patterns/SKILL.md) | Design reusable React component APIs, shared state and composition boundaries.                                        | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/composition-patterns)                          | `18e8440f8e9eebe072fe1617bf19af957e942a97` |
| [vercel-react-best-practices](toolkits/web/vercel-react-best-practices/SKILL.md) | Improve React and Next.js rendering, data fetching and bundle performance.                                            | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices)                          | `18e8440f8e9eebe072fe1617bf19af957e942a97` |
| [vitest](toolkits/web/vitest/SKILL.md)                                           | Configure Vitest and use its assertions, mocks, fixtures, filters and coverage tools.                                 | [antfu/skills](https://github.com/antfu/skills/tree/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vitest)                                                                | `33347c73b1227a4e15ee653fc4d617ac2e820b86` |
| [web-perf](toolkits/web/web-perf/SKILL.md)                                       | Measure and diagnose web loading and interaction performance using browser traces and runtime evidence.               | [cloudflare/skills](https://github.com/cloudflare/skills/tree/632f781b4a1f889050af7dbf70e83375135ba1ad/skills/web-perf)                                                    | `632f781b4a1f889050af7dbf70e83375135ba1ad` |
