# Agenix — Skill Catalog

Use [capabilities](#capability-skills) for individual tasks, [workflows](#workflow-skills) to coordinate Agenix steps, and [toolkits](#imported-skills) for specialized tools and platform guidance.

## Directory Structure

```text
skills/
├── README.md          # Skill catalog and upstream sources
├── capabilities/      # Reusable methods for planning, design, development, and verification
├── workflows/         # Agenix entry points for guidance and each stage of delivery
└── toolkits/          # Specialized skills grouped by where they apply
    ├── shared/        # Cross-platform practices for CI/CD and security review
    └── web/           # Web design, implementation, browser testing, and performance
```

Each skill has its own directory. Start with its `SKILL.md` and load supporting references, scripts, or assets as needed.

## Maintaining This Catalog

- Link each skill to its local `SKILL.md` and update its entry when its path, purpose, or scope changes.
- List workflows in delivery order after the guide. Sort capabilities and each toolkit alphabetically.
- Keep cross-platform toolkit skills in `toolkits/shared/`. Add a sibling directory for each new platform when its first skill is introduced.
- For each imported skill, record its upstream source, exact revision, and license. Keep `LICENSE` and required notices beside the skill.

## Capability Skills

Use a method in `capabilities/` on its own or as part of a workflow.

| Skill                                                                                      | Purpose and Use                                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [api-contract-design](capabilities/api-contract-design/SKILL.md)                           | Design, revise, or review API contracts for network or messaging interfaces. Select protocols, define what consumers can rely on, and assess compatibility with existing integrations.           |
| [autonomous-git-workflow](capabilities/autonomous-git-workflow/SKILL.md)                   | Follow the project's Git workflow for authorized operations on history, branches, worktrees, commits, and remotes. Handle conflicts, pull requests, merges, recovery, and releases within scope. |
| [ci-cd-engineering](capabilities/ci-cd-engineering/SKILL.md)                               | Automate change verification and software delivery with reliable CI/CD pipelines.                                                                                                                |
| [code-review](capabilities/code-review/SKILL.md)                                           | Review a specific code change against requirements and quality criteria without editing it. Report findings, supporting evidence, coverage gaps, and a reasoned verdict.                         |
| [code-simplification](capabilities/code-simplification/SKILL.md)                           | Assess opportunities to simplify code or refactor it for clarity. Confirm that relevant tests pass before editing and verify that the refactor preserves observable behavior.                    |
| [codebase-design](capabilities/codebase-design/SKILL.md)                                   | Design or review the organization of source code and tests. Define where changes belong, what each module owns, how modules interact, and how to verify structural rules.                        |
| [codegraph-intelligence](capabilities/codegraph-intelligence/SKILL.md)                     | Use the project's CodeGraph CLI and a usable index to map unfamiliar code, trace symbol relationships, assess potential change impact, and identify candidate tests.                             |
| [context-priming](capabilities/context-priming/SKILL.md)                                   | Establish the context needed to start, resume, or redirect a task. Reconcile relevant instructions, earlier decisions, repository state, and evidence before proceeding.                         |
| [data-impact-analysis](capabilities/data-impact-analysis/SKILL.md)                         | Assess how a change affects stored data and its consumers, even when the schema stays the same. Identify compatibility risks, migration needs, and what to verify.                               |
| [database-design](capabilities/database-design/SKILL.md)                                   | Design an initial logical or physical data model for a relational or document database. Use business rules and access patterns to define ownership, relationships, and integrity constraints.    |
| [domain-modeling](capabilities/domain-modeling/SKILL.md)                                   | Create or revise a model in the domain's own language. Define concepts, relationships, boundaries, and responsibilities, and explain how business rules shape behavior.                          |
| [evolutionary-architecture-design](capabilities/evolutionary-architecture-design/SKILL.md) | Design, assess, or evolve software architecture. Compare options against requirements and constraints, record significant decisions, and use fitness functions to guide incremental change.      |
| [grilling](capabilities/grilling/SKILL.md)                                                 | Interview the user in focused rounds when requested or when several open choices could materially change an idea, plan, or decision. Summarize confirmed decisions and open questions.           |
| [handoff](capabilities/handoff/SKILL.md)                                                   | Write a Markdown handoff when pausing or transferring unfinished work. Capture the goal, current state, decisions, evidence, blockers, and next action so the recipient can resume.              |
| [ideation](capabilities/ideation/SKILL.md)                                                 | Explore or compare alternative directions for a product, feature, or process. Develop a chosen direction into a concept with explicit trade-offs, assumptions, and a validation plan.            |
| [incremental-implementation](capabilities/incremental-implementation/SKILL.md)             | Implement a defined change in small increments as their prerequisites are met. Verify each increment and check the combined result against the acceptance criteria.                              |
| [prd-writing](capabilities/prd-writing/SKILL.md)                                           | Create or revise a product requirements document (PRD) for a product or significant feature. Connect user needs and journeys to scope, traceable requirements, and success measures.             |
| [spec-writing](capabilities/spec-writing/SKILL.md)                                         | Create or revise a feature specification. Define observable behavior, business rules, relevant state transitions, and quality criteria. Trace requirements to concrete acceptance scenarios.     |
| [systematic-debugging](capabilities/systematic-debugging/SKILL.md)                         | Investigate unexpected or intermittent failures, incorrect results, and performance regressions. Test hypotheses to isolate the cause and verify any authorized fix or mitigation.               |
| [tdd](capabilities/tdd/SKILL.md)                                                           | Use Red–Green–Refactor for features, fixes, and other behavior changes. Verify that refactors preserve behavior or design test cases independently of implementation.                            |
| [test-strategy-design](capabilities/test-strategy-design/SKILL.md)                         | Design, revise, or assess a risk-based test strategy. Decide what to verify, where and when checks should run, and what evidence they must provide for implementation or release decisions.      |
| [work-breakdown-planning](capabilities/work-breakdown-planning/SKILL.md)                   | Break scoped work into verifiable slices for handoff or execution. Define acceptance criteria and verification for each slice, then order the work by its dependencies.                          |

## Workflow Skills

Start with `agx-guide` to choose a workflow. Each phase in `workflows/` coordinates the steps, approvals, and evidence needed for its outcome.

| Skill                                             | Purpose and Use                                                                                                                                                                                 |
| ------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [agx-guide](workflows/agx-guide/SKILL.md)         | Explain Agenix workflows, step selection, recovery and plugin access on demand.                                                                                                                 |
| [agx-setup](workflows/agx-setup/SKILL.md)         | Prepare project configuration, root instructions and artifact CI on a setup branch. Verify and publish first-time setup or check a developer's readiness to join an already configured project. |
| [agx-prd](workflows/agx-prd/SKILL.md)             | Define or amend the approved product requirements baseline, including user journeys, measurable outcomes and stable requirement IDs.                                                            |
| [agx-feature](workflows/agx-feature/SKILL.md)     | Define demonstrable features from the approved PRD, map requirement and journey coverage, and record delivery dependencies.                                                                     |
| [agx-architect](workflows/agx-architect/SKILL.md) | Design the owned product blueprint from approved requirements and feature definitions.                                                                                                          |
| [agx-scaffold](workflows/agx-scaffold/SKILL.md)   | Prepare the approved product foundation and a runnable, verifiable project environment.                                                                                                         |
| [agx-spec](workflows/agx-spec/SKILL.md)           | Define the behavior and applicable contracts of an owned feature.                                                                                                                               |
| [agx-plan](workflows/agx-plan/SKILL.md)           | Choose a feature delivery strategy and plan verifiable tickets with dependencies and integration coverage.                                                                                      |
| [agx-build](workflows/agx-build/SKILL.md)         | Prepare and carry out approved ticket work with scoped verification and evidence.                                                                                                               |
| [agx-review](workflows/agx-review/SKILL.md)       | Assess ticket changes and evidence against approved obligations before delivery.                                                                                                                |
| [agx-ship](workflows/agx-ship/SKILL.md)           | Verify and publish ticket or feature delivery with evidence and appropriate authority.                                                                                                          |

## Imported Skills

The tables below group imported skills by toolkit and identify the upstream revision and license for each one.

### Shared Toolkit

Use `toolkits/shared/` for delivery automation and security checks across platforms.

| Skill                                                                 | Purpose and Use                                                                                                         | Upstream Source                                                                                                                                 | Revision                                   | License |
| --------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ | ------- |
| [ci-cd-and-automation](toolkits/shared/ci-cd-and-automation/SKILL.md) | Design and automate CI quality gates and delivery workflows.                                                            | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/8c99fa36d90068c82d547f7c12a9d67a3e95f4ee/skills/ci-cd-and-automation) | `8c99fa36d90068c82d547f7c12a9d67a3e95f4ee` | MIT     |
| [security-review](toolkits/shared/security-review/SKILL.md)           | Assess controls for trust boundaries, input handling, authentication, authorization, secrets, and sensitive operations. | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/3f14a103a8694e51c1df9a806217a6d0b5f7a6f7/skills/security-review)                            | `3f14a103a8694e51c1df9a806217a6d0b5f7a6f7` | MIT     |

### Web Toolkit

Use `toolkits/web/` to design, build, test, and assess web interfaces.

| Skill                                                                            | Purpose and Use                                                                                                           | Upstream Source                                                                                                                                                            | Revision                                   | License    |
| -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ | ---------- |
| [accessibility](toolkits/web/accessibility/SKILL.md)                             | Evaluate web accessibility against WCAG criteria using source inspection, browser evidence, and manual checks.            | [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills/tree/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/accessibility)                       | `afa8da942115f2961fdbfa80807ea0b232ff6c00` | MIT        |
| [frontend-design](toolkits/web/frontend-design/SKILL.md)                         | Set a visual direction and translate it into intentional typography, composition, and interface details.                  | [anthropics/skills](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/frontend-design)                                             | `e4bb5d960d87126ff3b3a8af1a104b7db67560ba` | Apache-2.0 |
| [playwright-cli](toolkits/web/playwright-cli/SKILL.md)                           | Replay browser interactions with Playwright CLI and capture screenshots, snapshots, or other browser evidence.            | [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli/tree/c872a33cec77fa03c28fa7c6d1ad99d15d04ce42/skills/playwright-cli)                                | `c872a33cec77fa03c28fa7c6d1ad99d15d04ce42` | Apache-2.0 |
| [react-testing](toolkits/web/react-testing/SKILL.md)                             | Verify React components and hooks with observable assertions, isolated providers, and network mocks.                      | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/3f14a103a8694e51c1df9a806217a6d0b5f7a6f7/skills/react-testing)                                                         | `3f14a103a8694e51c1df9a806217a6d0b5f7a6f7` | MIT        |
| [ui-styling](toolkits/web/ui-styling/SKILL.md)                                   | Implement responsive components, design tokens, and themes with Tailwind CSS and shadcn/ui.                               | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/2de1134dc4d1cfe112934611ae5803ae17a1bd7e/.claude/skills/ui-styling)    | `2de1134dc4d1cfe112934611ae5803ae17a1bd7e` | Apache-2.0 |
| [ui-ux-pro-max](toolkits/web/ui-ux-pro-max/SKILL.md)                             | Find UI design recommendations for a product and stack, including styles, palettes, typography, and interaction patterns. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/2de1134dc4d1cfe112934611ae5803ae17a1bd7e/.claude/skills/ui-ux-pro-max) | `2de1134dc4d1cfe112934611ae5803ae17a1bd7e` | MIT        |
| [vercel-composition-patterns](toolkits/web/vercel-composition-patterns/SKILL.md) | Design reusable React component APIs, shared state, and composition boundaries.                                           | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62/skills/composition-patterns)                          | `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62` | MIT        |
| [vercel-react-best-practices](toolkits/web/vercel-react-best-practices/SKILL.md) | Improve React and Next.js rendering, data fetching, and bundle performance.                                               | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62/skills/react-best-practices)                          | `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62` | MIT        |
| [vitest](toolkits/web/vitest/SKILL.md)                                           | Configure Vitest and use its assertions, mocks, fixtures, filters, and coverage tools.                                    | [antfu/skills](https://github.com/antfu/skills/tree/4a6bb39e7b45e26402eb215393c51ccf5df1ca4c/skills/vitest)                                                                | `4a6bb39e7b45e26402eb215393c51ccf5df1ca4c` | MIT        |
| [web-design-guidelines](toolkits/web/web-design-guidelines/SKILL.md)             | Review implemented web UI against the bundled Web Interface Guidelines and report actionable findings.                    | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62/skills/web-design-guidelines)                         | `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62` | MIT        |
| [web-perf](toolkits/web/web-perf/SKILL.md)                                       | Measure and diagnose web loading and interaction performance using browser traces and runtime evidence.                   | [cloudflare/skills](https://github.com/cloudflare/skills/tree/5108325ecceabc899c761e07aa617b09c02445ee/skills/web-perf)                                                    | `5108325ecceabc899c761e07aa617b09c02445ee` | Apache-2.0 |
