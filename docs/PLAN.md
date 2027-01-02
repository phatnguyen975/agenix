# Agenix Workflow Refactor Plan

> **Status:** Approved  
> **Source:** [Agenix 1.0.0](AGENIX.md)  
> **Last Updated:** 2027-01-02

Rebuild the Agenix workflow layer as nine phase skills and a read-only guide. The [approved proposal](AGENIX.md) defines product behavior. This plan assigns ownership, sequences the refactor and defines how to verify each stage.

## Implementation Order

After plan approval, align the root maintainer instructions with the plan and proposal. Preserve `skills/capabilities/` and `skills/toolkits/web/` in full. Keep changes isolated from the distributed plugin until the [release criteria](AGENIX.md#release-criteria) are met.

Build shared resources first, then implement each phase against the verified outputs of its predecessors. Define detailed procedures, templates, schemas and checks when work on the owning phase begins.

| Stage                        | Status          | Deliverable                                                                             | Completion Check                                                                                                                |
| ---------------------------- | --------------- | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| S01 · Shared Rules           | Done (verified) | Establish invocation, approval, resource lookup and recovery rules.                     | Trace valid, invalid and interrupted requests. Verify that invalid input causes no writes.                                      |
| S02 · Shared Helpers         | Done (verified) | Implement record validation, workspace isolation, tracker adapters and evidence checks. | Test record updates, dependency checks, partial writes and resource lookup outside the source tree.                             |
| S03 · Foundation             | Done (verified) | Implement `setup` → `product` → `architecture` → `scaffold`.                            | Verify artifact CI, contributor access and reproducible operations from a clean checkout.                                       |
| S04 · Feature Definition     | Done (verified) | Implement `spec` → `plan` using the merged foundation.                                  | Trace criteria to tickets and confirm that a published ticket remains ineligible until its plan merges and prerequisites pass.  |
| S05 · Ticket Delivery        | Done (verified) | Implement `build` → `review` → `ship`.                                                  | Correct an open PR and deliver the final ticket. Confirm that missing evidence prevents verified completion and dependent work. |
| S06 · Guide and Distribution | In progress     | Complete `guide`, host adapters, manifests, catalogs and installation instructions.     | Install each package and verify discovery, invocation, resource access and distribution contents.                               |

For each [phase](AGENIX.md#phase-responsibilities), implement and [test](#refactor-checks) one invocation at a time. Correct defects in the resource that owns the behavior and repeat affected checks before proceeding. Record the tested revision, expected and observed results, evidence and outstanding gaps with each stage.

Update `skills/README.md` and affected references alongside each verified workflow. Consolidate `prd` and `feature` into `product` and replace `architect` with `architecture` once their successors pass verification. Remove only the resources they supersede.

## Plugin Organization

### Source Layout

Keep shared resources at the plugin root. The `setup` and `architecture` examples show how to organize phases with named steps.

```text
agenix/
├── skills/
│   ├── README.md
│   ├── capabilities/
│   ├── toolkits/web/
│   └── workflows/
│       ├── setup/
│       │   ├── SKILL.md
│       │   ├── agents/openai.yaml
│       │   ├── references/
│       │   │   ├── configure.md
│       │   │   └── join.md
│       │   └── assets/
│       │       ├── settings.yaml
│       │       └── ci-artifacts.yml
│       ├── product/
│       ├── architecture/
│       │   ├── SKILL.md
│       │   ├── agents/openai.yaml
│       │   ├── references/
│       │   │   ├── domain.md
│       │   │   ├── system.md
│       │   │   ├── stack.md
│       │   │   ├── data.md
│       │   │   ├── ui.md
│       │   │   ├── conventions.md
│       │   │   └── verification.md
│       │   └── assets/
│       │       ├── tech-stack-template.md
│       │       ├── ui-design-template.md
│       │       └── convention-template.md
│       ├── scaffold/
│       ├── spec/
│       ├── plan/
│       ├── build/
│       ├── review/
│       ├── ship/
│       └── guide/
├── references/
│   ├── workflow-control.md
│   ├── project-content.md
│   ├── work-items.md
│   ├── verification-and-evidence.md
│   ├── git-publication.md
│   └── trackers/
│       ├── local.md
│       ├── github.md
│       └── jira.md
├── templates/
│   ├── project-instructions.md
│   ├── feature.yaml
│   └── tracking/
│       ├── local-ticket.yaml
│       ├── native-ticket.md
│       └── native-task.md
├── scripts/
│   ├── validate-artifacts.py
│   ├── verify-status.py
│   ├── jira.py
│   ├── requirements.txt
│   ├── helpers/
│   └── tests/
├── .agents/plugins/marketplace.json
├── .claude-plugin/
│   ├── marketplace.json
│   └── plugin.json
├── .codex-plugin/plugin.json
├── .antigravity-plugin/plugin.json
├── .opencode-plugin/index.ts
└── package.json
```

### Workflow Entries

Each workflow `SKILL.md` declares its purpose and [accepted invocations](AGENIX.md#invocation). Load only the procedure and resources needed for the current request. Installed skills must work independently of this plan and the maintainer checkout.

- **Entry point.** Start each executable workflow with `../../../references/workflow-control.md`, resolved from its skill directory. Pass the accepted forms to the shared procedure for validation before routing.
- **Named steps.** Route each step to `references/<step>.md` within its phase. Keep step-specific decisions and recovery instructions there.
- **Single actions.** Keep `plan`, `review` and `ship` in their respective `SKILL.md` files. Extract a conditional procedure only when it warrants separate loading, such as whole-feature acceptance.
- **Procedure format.** Use **Inputs and Applicability**, **Method**, **Outputs and Checks** and **Next Action**. Identify the owning artifact, skill triggers, decisions and verification criteria. Return the next eligible action to the shared closing procedure.
- **Guide.** Answer usage and troubleshooting questions from installed guidance, including before setup. Leave project state and approvals unchanged.
- **Assets.** Reuse suitable formats from independent skills, including the [handoff format](../skills/capabilities/handoff/SKILL.md#content-and-format). Keep formats used by one phase in its `assets/` directory. Specify short outputs directly in the procedure. For example, `setup configure` writes the `@AGENTS.md` import in the root `CLAUDE.md`.

### Shared Responsibilities

Keep policy in references, reusable formats in templates and deterministic checks in helpers. Load applicable policies and tracker guidance on demand. Follow the [approval boundaries](AGENIX.md#approval-boundaries) for local decisions, merged inputs and publication.

| Owner                                     | Responsibility                                                                                                                                                                            |
| ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `references/workflow-control.md`          | Validate the request, resolve roots, check authority and manage interruptions. End each invocation with results, evidence, blockers and the next eligible action, then wait for the user. |
| `references/project-content.md`           | Resolve project settings, instruction scopes, artifact paths, language, indexing and private workspace rules.                                                                             |
| `references/work-items.md`                | Define identity, coverage, amendments, cancellation, dependency evaluation and lifecycle decisions across tracking modes.                                                                 |
| `references/verification-and-evidence.md` | Bind checks and human judgments to a candidate. Distinguish pending, failed and verified outcomes.                                                                                        |
| `references/git-publication.md`           | Coordinate branches, atomic commits, PRs, merge authority, post-merge checks and separately authorized exposure.                                                                          |
| `references/trackers/`                    | Translate shared decisions into each provider's records, relationships, transitions, permissions and read-back checks.                                                                    |

Group local records and remote issue descriptions under [`templates/tracking/`](#source-layout). Review each format with the maintainer before using it to create a project artifact. Use descriptive `<...>` placeholders for guidance, replace them when rendering and preserve unrelated content on later updates.

| Template                               | First Use                                                | Later Uses                                                                                      |
| -------------------------------------- | -------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `templates/project-instructions.md`    | `setup configure` establishes root `AGENTS.md`.          | `product` and `architecture` add documentation links. `scaffold` adds scopes and verified runs. |
| `templates/feature.yaml`               | `product features` creates the feature record.           | `spec`, `plan` and `ship` add references, acceptance, strategy, ticket mappings and decisions.  |
| `templates/tracking/local-ticket.yaml` | `plan` creates a ticket in local tracking mode.          | `build` adds tasks and results. `review` and `ship` record decisions and outcomes.              |
| `templates/tracking/native-ticket.md`  | `plan` drafts the remote ticket description.             | `build` uses the approved outcome, scope and acceptance references to plan tasks.               |
| `templates/tracking/native-task.md`    | `build <ticket-id> tasks` drafts each child description. | `build` and `review` verify the task against its criteria and verification commitments.         |

GitHub Issues and Jira Cloud share the two `native-` templates. The [tracking adapters](#tracking-adapters) publish descriptions as Markdown on GitHub and convert them to Atlassian Document Format for Jira. Manage assignment, parent relationships, status, results, decisions and cancellations natively through each provider's fields and discussions.

### Portable Helpers

Use [Python 3.11 or later](AGENIX.md#portable-helpers), pass explicit project paths and treat the installed plugin as read-only. Pin PyYAML and other required dependencies in `scripts/requirements.txt` for local and CI use. Keep schema, dependency and evidence checks in `scripts/helpers/`. Enforce the approved [YAML subset](AGENIX.md#sources-of-truth) by extending the [safe loader](https://pyyaml.org/wiki/PyYAMLDocumentation) to reject duplicate keys and ambiguous scalars while keeping unsafe tags disabled.

In S02, test parsing and shared validation with isolated fixtures. Add checks for required fields, types and relationships as each phase defines its [records](#project-artifacts). Keep these rules in the helpers so local runs and CI apply them consistently without separate `.schema.json` files.

- `validate-artifacts.py` validates records, identifiers, references, coverage, dependencies and optional settings pins offline. Use the same rules locally and in CI. Reject references outside their owning root. Compare the candidate with its baseline and applicable phase requirements to detect missing or deleted records.
- `verify-status.py` reads Git, PR, CI and tracker evidence without modifying state. Report declared status, verified completion, dependency readiness and missing evidence separately.
- `jira.py` exposes the [Jira operations](#jira-operations) through `scripts/helpers/jira_client.py`. Keep authentication, request validation and response filtering in the client.

### Artifact CI

Maintain one `ci-artifacts.yml` template in `skills/workflows/setup/assets/`. During `setup configure`, render it into `.github/workflows/` with the default branch and pinned helper commit SHA. Verify repository, default-branch and helper pins through `validate-artifacts.py` and check whether repository rules require the aggregate result. Preserve unrelated workflows and report conflicts.

Run [artifact validation](AGENIX.md#continuous-integration) on pull requests, [merge groups](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#merge_group) and pushes to the default branch. [Pin actions by full commit SHA](https://docs.github.com/en/actions/reference/security/secure-use), verify the helper revision and install its pinned dependencies. Run on Windows, Linux and macOS without personal credentials or an agent host. Give the aggregate check a stable name and require all three results to pass.

### Host Installation

Resolve installed references, scripts and templates independently of the current working directory. Expose the capability, web toolkit and workflow skill directories once per host. Map each host command to the same [canonical invocation](AGENIX.md#invocation) and keep plugin identity and version consistent across packages.

| Host                                                                      | Installation and Discovery                                                                                                                                                                                                            |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Claude Code](https://code.claude.com/docs/en/plugins/manifest-reference) | Register the three skill directories in `.claude-plugin/plugin.json`. Verify marketplace installation, plugin-qualified commands and [explicit invocation](https://code.claude.com/docs/en/skills) for executable workflows.          |
| [Codex](https://developers.openai.com/plugins/build/plugins)              | Use `.agents/plugins/marketplace.json` and `.codex-plugin/plugin.json`. Set [`allow_implicit_invocation`](https://learn.chatgpt.com/docs/build-skills) to `false` in each executable workflow's `agents/openai.yaml`.                 |
| [Antigravity](https://antigravity.google/docs/build-plugins/)             | Use `.antigravity-plugin/plugin.json` for GitHub installation. Verify [unqualified skill commands](https://antigravity.google/docs/slash-commands/) against built-ins. Test a host-specific `plan` entry because `/plan` is built in. |
| [OpenCode](https://opencode.ai/docs/plugins)                              | Export the server adapter from the root [package manifest](https://opencode.ai/docs/build/plugins/). Test `opencode plugin add github:phatnguyen975/agenix` without manual configuration.                                             |

Use the OpenCode [server skill API](https://opencode.ai/docs/build/plugins/server/) to register [skills](https://opencode.ai/docs/skills) with distinct IDs and their installed paths. Disable automatic invocation for executable workflows and allow discovery of `guide`. Verify registration after installation and updates, and confirm removal clears the entries.

Before publishing installation instructions, verify discovery, explicit selection, argument handling and resource access on each host. Document host-specific command names only after testing that they reach the intended workflow. Exclude private files and maintainer-only content from runtime discovery.

## Project Artifacts

Write guidance in Markdown. Use YAML for [project records](AGENIX.md#sources-of-truth) such as settings, environment descriptions, catalogs, features and local work items. Store demo data in JSON. Use YAML for OpenAPI and AsyncAPI definitions and follow the [native format](AGENIX.md#domain-and-interfaces) for other interfaces and tooling.

### Shared Project Tree

Resolve paths from the consuming repository root, both locally and in CI. This example shows one instruction scope, one web feature and one local ticket. Create only the artifacts relevant to the approved scope.

```text
project/
├── AGENTS.md
├── CLAUDE.md
├── .gitignore
├── .env.example
├── .github/workflows/
│   ├── ci-artifacts.yml
│   └── ci-application.yml
├── <selected-scope>/README.md
├── docs/
│   ├── PRD.md
│   ├── project/
│   │   ├── settings.yaml
│   │   └── environment.yaml
│   ├── blueprint/
│   │   ├── domain-model.md
│   │   ├── system-design.md
│   │   ├── tech-stack.md
│   │   ├── database-design.md
│   │   ├── test-strategy.md
│   │   ├── codebase-design.md
│   │   ├── decisions/
│   │   ├── conventions/
│   │   │   └── <concern>.convention.md
│   │   └── ui-design/
│   ├── contracts/
│   └── features/
│       ├── catalog.yaml
│       └── F003/
│           ├── feature.yaml
│           ├── spec.md
│           ├── api-contract.md
│           ├── data-impact.md
│           ├── ui-prototype/
│           └── tickets/
│               └── F003-T02.yaml
└── .agenix/
```

- **Setup.** Store repository identity, merge policy, scope, product types, targets, tracking mode, tracker settings, helper pins and optional release operations in `docs/project/settings.yaml`. Establish [root instructions](AGENIX.md#project-and-scope-instructions) with language rules, ignore rules and [artifact CI](#artifact-ci).
- **Product.** Record requirements and journeys in `docs/PRD.md`. Index features in `catalog.yaml` and maintain each feature's scope, dependencies and lifecycle in `feature.yaml`.
- **Architecture and scaffold.** Keep shared design decisions in `blueprint/`. Derive code, test and scope locations from `codebase-design.md`. Record [verified operations](AGENIX.md#verified-operations), services, permissions and isolation in `docs/project/environment.yaml`. Add application CI and use `.env.example` only for application placeholders.
- **Specification.** Link `spec.md` to the relevant shared definitions under `docs/contracts/`. Let each project organize those definitions by interface standard. Use `api-contract.md` only for feature semantics that supplement a shared contract.
- **Delivery.** Maintain delivery strategy, acceptance, link-only ticket mappings and decisions in `feature.yaml` across all modes. In local mode, embed tasks in the ticket YAML. In remote modes, keep tickets and tasks in the tracker and task mappings in the parent ticket discussion.

### Web Demonstrations

Use the same layout in `docs/blueprint/ui-design/` and `docs/features/<feature-id>/ui-prototype/`. The shared `README.md` defines design rules and the feature `README.md` links interactions to acceptance criteria. Include replay instructions in both and link each approved revision from its review record.

```text
./
├── README.md
├── index.html
├── styles.css
├── app.js
├── assets/
└── data/
    ├── scenarios.json
    └── fixtures/
        └── <fixture>.json
```

Define scenarios, expected states and reset behavior in `data/scenarios.json`. Serve the UI directory over local HTTP and load fixtures relative to `index.html`. Reuse shared contract examples for API payloads. Follow the [web verification policy](AGENIX.md#web-experience) for browser checks, design history and production exclusions.

### Private Workspace

Ignore `/.agenix/` in each worktree and verify private paths are untracked before writing. Create files only as needed for the current invocation. Restrict automated credential access to the [Jira helper](#jira-access).

```text
.agenix/
├── credentials/
│   └── jira.yaml
├── drafts/
│   ├── issues/
│   ├── pull-requests/
│   └── reviews/
├── evidence/
├── handoffs/
└── scratch/
```

Use the phase name for project work, the feature ID and phase for feature work, and the full item ID for tickets and tasks. Keep these names consistent across directories.

| Directory               | Contents                                     | Example                |
| ----------------------- | -------------------------------------------- | ---------------------- |
| `drafts/issues/`        | Ticket and task descriptions                 | `F003-T02-01.md`       |
| `drafts/pull-requests/` | Shared phase or implementation PR bodies     | `F003-spec.md`         |
| `drafts/reviews/`       | Ticket review comments                       | `F003-T02.md`          |
| `evidence/`             | Sanitized results grouped by scope and check | `F003-T02/<check-id>/` |
| `handoffs/`             | Optional session transfer notes              | `F003-T02.md`          |
| `scratch/`              | Disposable working files                     | `product/`             |

Follow the [worktree coordination rules](AGENIX.md#parallel-work) for concurrent work. Before reusing a draft, verify the owner, branch, scope and candidate. Preserve unmatched drafts until ownership is resolved.

### Interruption and Recovery

On [interruption](AGENIX.md#continuity-and-re-entry), record the invocation, branch, base and candidate revisions, decisions, evidence, blockers and pending actions. Identify any remote write whose outcome is uncertain.

On resume, reconcile the intended changes with Git, PR, CI and tracker evidence. Save confirmed IDs in the owning record or discussion. If a response was lost, verify the exact target and change before retrying. Pause the affected operation while the outcome remains uncertain.

Private files alone cannot establish approval or completion. After confirming durable records, remove only disposable files for the completed work. Preserve unresolved drafts, requested handoffs and credentials.

## Skill Selection

Use the primary method for the selected [invocation](AGENIX.md#invocation). **Direct** assigns the work to the workflow or its helper. Add a supporting or web skill only when its stated condition applies to the current task, stack or evidence gap. Preserve each skill's substantive checks within the workflow's scope and approval rules.

The tables omit item IDs for readability. A dash indicates that the step needs no dedicated web skill. Apply the [step order and dependencies](AGENIX.md#step-order-and-dependencies) when selecting routes.

### Common Triggers

- Use `autonomous-git-workflow` for branches, worktrees, commits, PRs, merges and recovery. Use `verify-status.py` for read-only readiness checks.
- Use `grilling` for a requested interview or several consequential choices. Handle isolated questions directly.
- Use `codegraph-intelligence` to trace callers, assess impact or identify candidate tests when the project uses CodeGraph and has an up-to-date index for the current worktree. Confirm findings in source.
- Use `systematic-debugging` to isolate unexpected failures and regressions. During test-first work, investigate failures that differ from the intended assertion.

The workflow handles routine preparation and the closing summary. Keep `context-priming` available for restoring context and `handoff` for explicit transfers of unfinished work.

### Web Design and Verification

Replay the [shared demo or feature prototype](AGENIX.md#web-experience) in real browsers before design approval. Once implementation begins, test the actual frontend. Record the revision, browser, viewport, scenario, observed result and gaps.

- **Design.** In `architecture ui`, compare visual directions against the audience, content and primary tasks. Translate the chosen direction into tokens, themes, variants and interaction rules. In `spec ui`, reuse those decisions and resolve feature-specific interactions.
- **Browser checks.** Replay journeys with `playwright-cli` when available and authorized, or use another approved browser method. Check roles, names and states in browser snapshots. Inspect screenshots for hierarchy, spacing, clipping and reflow across target layouts. Use the project test harness for repeatable regression checks.
- **Accessibility.** Verify keyboard navigation, focus, contrast, zoom and error recovery for affected journeys. Combine automated checks with manual inspection and identify untested states.
- **Performance.** Measure loading, interaction and layout stability against applicable budgets. Compare equivalent scenarios and distinguish observations from hypotheses.

### Implementation and Testing

Apply the approved [verification method](AGENIX.md#verification-methods) to each change. Select tools compatible with the project's stack and installed versions. Record evidence against the task and candidate it covers.

- **Incremental Implementation.** Use `incremental-implementation` to verify each increment. In `build implement`, follow the [task selection rules](AGENIX.md#build) and [live status synchronization](AGENIX.md#lifecycle-statuses) until no eligible local work remains. Skip tasks awaiting human or PR checks and allow [provisional progress](AGENIX.md#automatic-dependency-evaluation) only when a local check proves the prerequisite in that invocation. Run regression checks on the combined result before proposing commits.
- **Test-Driven Development.** Use `tdd` by default for behavior changes, including fixes and executable configuration. Confirm the test fails for the intended reason, make it pass and refactor with passing checks. Honor approved test-after exceptions and manual verification requirements.
- **Behavior-Preserving Refactoring.** Establish a passing baseline and add characterization tests where coverage is insufficient. Use `code-simplification` for focused cleanup and rerun affected checks after each change.
- **Frontend Implementation.** In `build implement`, follow the approved `ui-design/` and `ui-prototype/` guidance. If a decision is missing, pause only the affected work. Refer shared rules to `architecture ui`, feature interactions to `spec ui` and business behavior to `spec behavior`.
  - Use `ui-styling` for tokens, responsive layouts and component styles in Tailwind CSS or shadcn/ui projects.
  - Use `vercel-composition-patterns` for reusable React component APIs, variants and shared state.
  - Use `vercel-react-best-practices` for React or Next.js rendering, data fetching and bundle performance. Combine the Vercel skills when a change affects both composition and performance.
- **Test Tooling.** Use `react-testing` for React component, hook and page tests. Add `vitest` for runner-specific configuration, assertions, fixtures, mocks or coverage. Run established checks through verified project commands.

### Review and Acceptance

In `review`, check the approved specification and contracts before assessing conformance. Limit an approved partial handoff to its contract question. For a verified build, use `code-review` to assess the full candidate without modifying the implementation. Record findings, manual results and the human decision against the reviewed revision only after approval.

Use a supporting skill only when a specific risk remains unresolved by the primary review and available evidence. Use `api-contract-design` for network or messaging compatibility, `data-impact-analysis` for persistence and migration risks and `ci-cd-engineering` for pipeline behavior.

For UI changes, compare [browser evidence](#web-design-and-verification) from the actual frontend with approved visual rules, component states and acceptance criteria. Distinguish implementation defects from proposed design changes and route design decisions to the owning step. Use the [implementation and testing criteria](#implementation-and-testing) for framework-specific risks without repeating design or implementation work.

In `ship`, verify the reviewed candidate against the current integration base. For [whole-feature acceptance](AGENIX.md#whole-feature-acceptance), test the combined outcome with required real integrations before merge and record the human decision. After merge, verify the actual revision and [completion evidence](AGENIX.md#completion-and-recovery) before unlocking dependent tickets or features.

### Project Foundation

| Route                       | Primary Method and Purpose                                                                 | Supporting Method or Constraint                                                                                         | Web Skills by Task                                                                                                                                     |
| --------------------------- | ------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `setup configure`           | **Direct** — configure settings, guidance and tracker mappings. Verify access.             | Render the [artifact CI template](#artifact-ci) and verify the aggregate check.                                         | —                                                                                                                                                      |
| `setup join`                | **Direct** — verify merged settings, tools and personal access.                            | Report gaps without changing shared settings.                                                                           | —                                                                                                                                                      |
| `product requirements`      | `prd-writing` — define users, outcomes, journeys and measurable requirements.              | `ideation` for unresolved product directions.                                                                           | —                                                                                                                                                      |
| `product features`          | `work-breakdown-planning` — group requirements and journeys into demonstrable features.    | Plan one level. The workflow assigns IDs and checks coverage and dependencies.                                          | —                                                                                                                                                      |
| `architecture domain`       | `domain-modeling` — establish language, ownership and invariants.                          | Validate rules against representative scenarios.                                                                        | —                                                                                                                                                      |
| `architecture system`       | `evolutionary-architecture-design` — define boundaries, interactions and deployment.       | `api-contract-design` for protocol selection. Define contracts in `spec interfaces`.                                    | —                                                                                                                                                      |
| `architecture stack`        | **Direct** — choose tools and versions for the approved design and verification needs.     | For web clients, settle client architecture first. Use `evolutionary-architecture-design` for material trade-offs.      | `vercel-react-best-practices` for rendering and fetching decisions after selecting React or Next.js.                                                   |
| `architecture data`         | `database-design` for relational and document stores. **Direct** for other storage models. | Define ownership, initial structures, shared constraints and [migration policy](AGENIX.md#data-evolution).              | —                                                                                                                                                      |
| `architecture ui`           | `frontend-design` — establish and demonstrate the visual direction.                        | Preserve approved decisions when extending a design.                                                                    | `ui-ux-pro-max` for options, `design-system` for reusable rules, `playwright-cli` and `accessibility` for [demo checks](#web-design-and-verification). |
| `architecture conventions`  | **Direct** — turn approved decisions into enforceable engineering rules.                   | Cover only applicable concerns; leave module layout, public surfaces and dependency directions to `scaffold structure`. | `design-system` for token usage, `vercel-composition-patterns` for React APIs and `vercel-react-best-practices` for rendering conventions.             |
| `architecture verification` | `test-strategy-design` — map risks to levels, environments and evidence.                   | Plan browser checks for rendering and complete journeys where applicable.                                               | `accessibility` for observable criteria and `react-testing` for React test boundaries.                                                                 |

### Runnable Foundation

| Route                   | Primary Method and Purpose                                                                                                 | Supporting Method or Constraint                                                                                                       | Web Skills by Task                                                                                                                          |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `scaffold structure`    | `codebase-design` — define release units, modules, public interfaces and the layout of code and tests.                     | Define dependency directions and instruction scopes.                                                                                  | `vercel-composition-patterns` for shared React component APIs.                                                                              |
| `scaffold runtime`      | `incremental-implementation` — build and verify the skeleton, packaging and startup.                                       | `tdd` for executable behavior by default.                                                                                             | `ui-styling` for theme setup, `vercel-react-best-practices` for client loading, `playwright-cli` and `accessibility` for a visible shell.   |
| `scaffold services`     | `incremental-implementation` — provision disposable services and verify isolation, migrations, startup, reset and cleanup. | Limit setup to shared data and structures needed for startup, checks or parallel work. Defer feature migrations to `build implement`. | —                                                                                                                                           |
| `scaffold tests`        | `incremental-implementation` — implement the test harness, fixtures and repeatable checks.                                 | Prove discovery, an intended assertion failure and recovery in the project harness.                                                   | `react-testing` for React fixtures, `vitest` for runner setup, `playwright-cli` for browser replay and `accessibility` for targeted checks. |
| `scaffold ci`           | `ci-cd-engineering` — connect verified operations to jobs and prove failure and recovery on the draft PR.                  | Include queue checks where applicable.                                                                                                | `vitest` for CI runner options and `web-perf` for measured budget failures.                                                                 |
| `scaffold instructions` | **Direct** — document verified operations, permissions and scope routing.                                                  | Reproduce setup, build, startup and tests from a clean checkout. Confirm final CI results.                                            | —                                                                                                                                           |

### Feature Delivery and Guidance

| Route             | Primary Method and Purpose                                                                                  | Supporting Method or Constraint                                                                                         | Web Skills by Task                                                                                                                                                                                                                                                                                                                                               |
| ----------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `spec behavior`   | `spec-writing` — define scenarios, acceptance criteria and exposure constraints.                            | Apply approved quality requirements. Use `domain-modeling` for conflicting domain rules. Define UI states in `spec ui`. | —                                                                                                                                                                                                                                                                                                                                                                |
| `spec interfaces` | `api-contract-design` for network and messaging contracts. **Direct** for library exports and CLI commands. | Use native formats, assess compatibility and identify conformance cases.                                                | —                                                                                                                                                                                                                                                                                                                                                                |
| `spec data`       | `data-impact-analysis` — assess effects on stored data and consumers against the integrated baseline.       | `database-design` for new relational or document structures. Identify migration and compatibility checks.               | —                                                                                                                                                                                                                                                                                                                                                                |
| `spec ui`         | `frontend-design` — prototype feature journeys and states linked to acceptance criteria.                    | Refer shared design changes to `architecture ui`.                                                                       | `ui-ux-pro-max` for open UX choices, `design-system` for component gaps, `playwright-cli` and `accessibility` for [prototype checks](#web-design-and-verification).                                                                                                                                                                                              |
| `plan`            | `work-breakdown-planning` — choose a strategy and define independently verifiable tickets.                  | `test-strategy-design` for unresolved integration coverage.                                                             | —                                                                                                                                                                                                                                                                                                                                                                |
| `build tasks`     | `work-breakdown-planning` — define tasks, prerequisites, methods and checks.                                | `tdd` for test design when boundary or failure cases are missing.                                                       | Fill gaps in React test scope with `react-testing` and in keyboard, focus or recovery criteria with `accessibility`.                                                                                                                                                                                                                                             |
| `build implement` | `incremental-implementation` — implement eligible tasks and verify the combined result.                     | Default to `tdd` for behavior changes. Follow the [implementation and testing rules](#implementation-and-testing).      | `ui-styling` for styles, `playwright-cli` and `accessibility` for UI checks, `web-perf` for regressions. Use `vercel-composition-patterns` for React APIs, `vercel-react-best-practices` for rendering, `react-testing` for React tests and `vitest` for runner-specific work.                                                                                   |
| `review`          | `code-review` — compare the candidate with its specification and report findings.                           | Choose [review methods](#review-and-acceptance) by risk. Limit partial reviews to the approved contract decision.       | Use `playwright-cli` for missing browser evidence, `accessibility` for unresolved access barriers and `web-perf` for performance measurements. For framework-specific gaps, use `vercel-composition-patterns` for component APIs, `vercel-react-best-practices` for rendering or loading, `react-testing` for React tests and `vitest` for runner configuration. |
| `ship`            | **Direct** — verify readiness, coordinate integration and confirm [completion](#review-and-acceptance).     | `autonomous-git-workflow` for integration and `ci-cd-engineering` for pipeline questions.                               | `playwright-cli` for integrated journeys, `accessibility` for required checks and `web-perf` for performance budgets.                                                                                                                                                                                                                                            |
| `guide`           | **Direct** — explain syntax, prerequisites and recovery.                                                    | Use only installed guidance relevant to the question.                                                                   | —                                                                                                                                                                                                                                                                                                                                                                |

## Tracking Adapters

Apply the [record hierarchy](AGENIX.md#record-ownership), [status mapping](AGENIX.md#native-status-mapping) and [publication rules](AGENIX.md#assignment-and-publication) through a common adapter interface. The workflow determines which actions the user authorized. Adapters resolve identities, verify access, perform scoped operations and return sanitized evidence.

- **Local.** Validate tickets against the merged feature plan and embedded tasks against the approved task plan on the ticket branch. Check the merged revision, PR and CI evidence before confirming delivery.
- **GitHub Issues.** Workflows invoke `gh` directly for repository, PR and issue operations, while `scripts/helpers/github_adapter.py` provides repeatable helper checks for issues, sub-issues, assignees, dependencies, comments and closure reasons. Detect [issue status](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses) support and recheck automated changes after assignment or PR activity. Apply the [GitHub fallback](AGENIX.md#github-issues) when detailed statuses are unavailable.
- **Jira Cloud.** Expose `scripts/jira.py` backed by the local Jira Cloud REST API v3 client to resolve status IDs and categories separately for each work type and perform authorized reads and writes. After publication, verify the work type, parent, assignee, dependency direction and mapped status.

### Jira Access

Use [HTTP Basic authentication](https://developer.atlassian.com/cloud/jira/platform/basic-auth-for-rest-apis/) for the developer's local script. Store the account email and expiring [scoped API token](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/) in `.agenix/credentials/jira.yaml` within the current worktree. Keep this plaintext file separate from application secrets. The developer manages local access through the operating system.

1. **Confirm the target.** In `setup configure`, verify the site URL, [cloud ID](https://support.atlassian.com/jira/kb/retrieve-my-atlassian-sites-cloud-id/) and project key. In `setup join`, use the merged settings and verify the same target.
2. **Prepare storage.** Check that the path is ignored, untracked and contained in the private workspace. Reject symbolic links, linked files and paths that escape the worktree. Create a missing file with empty `email` and `api-token` fields, preserving existing credentials on retries.
3. **Authenticate locally.** Pause for the developer to enter missing values privately. Only the helper reads the file and constructs the authorization header in memory. Keep credentials and headers out of prompts, arguments, logs, CI and responses.
4. **Verify access.** Confirm the active account, project ID, permissions and [Jira mappings](AGENIX.md#jira-cloud). Only `setup configure` saves shared identifiers and approved mappings in `docs/project/settings.yaml`. Report untested transitions until an authorized issue exists.
5. **Recover access.** If the token expires or is revoked, pause affected operations. After private replacement, repeat identity, project and permission checks before resuming.

### Jira Operations

Send validated requests over verified HTTPS to `https://api.atlassian.com/ex/jira/{cloudId}/rest/api/3` using the relative paths below. Reject redirects, arbitrary URLs and responses outside the verified scope. Use [Atlassian Document Format](https://developer.atlassian.com/cloud/jira/platform/apis/document/structure/) for descriptions and comments.

| Helper Methods                                           | REST Operations                                                                                                                                                                                                                                                                | Purpose                                                                                                                             |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------- |
| `identity`, `permissions`                                | GET [`/myself`](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-myself/), [`/mypermissions`](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-permissions/)                                                                         | Identify the caller and check permissions in a project or issue context.                                                            |
| `project`, `statuses`, `work_types`, `mapping`, `fields` | GET [`/project/{project}` and its `/statuses`](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-projects/), [`/issue/createmeta/{project}/issuetypes` and its `/{typeId}`](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issues/) | Resolve project and work type IDs, valid status IDs and categories per work type, resolved mappings and required creation fields.   |
| `get`, `list`, `search`, `children`                      | GET `/issue/{key}`, POST [`/search/jql`](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issue-search/)                                                                                                                                                  | Follow stored IDs, list project or feature issues, enumerate children and reconcile exact Agenix IDs within the project and parent. |
| `assignees`, `assign`                                    | GET [`/user/assignable/search`](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-user-search/), PUT `/issue/{key}/assignee`                                                                                                                               | Search or verify assignable users by account ID or query, and perform authorized assignments or unassignments.                      |
| `create`, `edit`                                         | POST `/issue`, GET `/issue/{key}/editmeta`, PUT `/issue/{key}`                                                                                                                                                                                                                 | Write approved title and description fields. At subtask creation, set the parent ID and the current parent assignee's account ID.   |
| `link_types`, `link`                                     | GET [`/issueLinkType`](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issue-link-types/), POST [`/issueLink`](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issue-links/)                                                       | Identify the blocking link type and create missing dependencies in the approved direction.                                          |
| `get_link`, `unlink`                                     | GET and DELETE `/issueLink/{id}`                                                                                                                                                                                                                                               | Verify the link type, endpoints and direction by ID. Remove only the verified obsolete link after an approved amendment.            |
| `transitions`, `transition`                              | GET and POST `/issue/{key}/transitions`                                                                                                                                                                                                                                        | Inspect available actions with `expand=transitions.fields` and apply only an authorized transition.                                 |
| `comments`, `comment`                                    | GET and POST [`/issue/{key}/comment`](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issue-comments/)                                                                                                                                                   | List and publish task approvals, child mappings, reviews and closure evidence.                                                      |
| `get_comment`                                            | GET `/issue/{key}/comment/{id}`                                                                                                                                                                                                                                                | Verify the referenced comment, author and decision against the intended issue and candidate.                                        |
| `history`                                                | GET `/issue/{key}/changelog`                                                                                                                                                                                                                                                   | Reconstruct changes to fields, assignment and status after an interruption.                                                         |

Verify the `Task` and `Subtask` hierarchy or its approved equivalent during setup. Reuse the saved work type and status IDs and pause affected writes if they become invalid. Check the direction of blocking links and use approved dependency IDs when native links are unavailable.

- **Permissions.** Check project permissions before each batch and issue permissions before modifying an existing item. Verify required fields and transitions for the acting user. If the parent assignee is missing or ineligible, pause subtask creation.
- **Dependencies.** Link creation returns no ID. Read `GET /issue/{key}?fields=issuelinks` and match both issue IDs, link type and direction before recording the link or retrying.
- **Transitions.** Match the authorized transition to the mapped destination status ID and verify the result. For closure, check the terminal status against the approved outcome and supporting evidence.

Build bounded JQL queries from validated inputs and follow each endpoint's pagination rules. Verify writes directly by ID where possible. Search results can lag, so an empty search after a timeout cannot justify another create.

Respect [rate limits](https://developer.atlassian.com/cloud/jira/platform/rate-limiting/) and `Retry-After` with bounded retries for safe requests. For uncertain writes, [reconcile the outcome](#interruption-and-recovery) against the item, links and discussion. Preserve completed writes and stop on ambiguous matches or changed ownership.

## Verification and Closeout

### Test Environment

Use one disposable GitHub repository for all three tracking modes and a dedicated Jira Cloud project. Keep the [independent clone](https://git-scm.com/docs/git-clone) and local fixtures under the maintainer repository's ignored workspace. Retain default repository settings, verify Actions and Issues access and use synthetic data.

```text
agenix/.agenix/testing/
├── sandbox/                 # Clone of the disposable GitHub repository
│   └── .agenix/
│       └── credentials/
│           └── jira.yaml
└── fixtures/                # Isolated local projects and simulated responses
```

- **Repository isolation.** Verify the [Git root](https://git-scm.com/docs/git-rev-parse), remote, branch and account before writes. Target the sandbox explicitly in GitHub commands and pass the intended project root to helpers. Exclude the entire testing directory from distribution.
- **Jira access.** Follow [Jira setup](#jira-access) in the sandbox. Confirm the clone's own ignore rules cover its private file before entering credentials. Limit operations to the verified test site and project.
- **Sandbox permissions.** Test commits, pushes, branches, PRs, merges and tracker writes are authorized only within the designated test targets. Use direct commits to `main` for preparation, isolated checks and cleanup. Exercise [publication and merge rules](AGENIX.md#merge-authority) on real PRs, including cases that must pause for approval.

### Refactor Checks

Use isolated examples in S01 and test helpers directly in S02. Exercise live tracker operations once access is verified. From S03 onward, follow the installed or staged workflow instructions and carry verified outputs into the next step. Test success and a relevant failure or interruption for each route.

- **Helpers.** Check outputs, exit codes and writes against predefined expectations. Simulate timeouts, permission failures and partial writes. Verify that recovery preserves successful changes and avoids duplicates.
- **GitHub Actions.** Pin the workflow to a fetchable revision of the helpers under test. On a sandbox PR, introduce an invalid artifact, verify the expected failure and restore the valid record. Inspect all three validation jobs, the aggregate result and the post-merge run.
- **Repository policy.** Test [branch protection and required checks](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) separately from CI execution. If setup reports a blocking policy gap, use prepared inputs to exercise downstream components. Simulate unavailable protections or queue behavior locally and mark live enforcement and any blocked end-to-end run as unverified.
- **Workflow execution.** Compare generated artifacts, provider records and the closing summary with the expected outcome. Distinguish local simulations from observed provider behavior in the stage results.

### Tracking Modes and Cleanup

Exercise the same web feature sequentially in local, GitHub Issues and Jira Cloud modes. Run all applicable phases through verified delivery in each mode, including `setup join` from a clean checkout. Use a non-web project to check conditional steps and artifacts.

| Mode          | Evidence to Verify                                                                                                     |
| ------------- | ---------------------------------------------------------------------------------------------------------------------- |
| Local         | Inspect feature and ticket YAML, embedded tasks and merged history. Confirm that no remote tracker items were created. |
| GitHub Issues | Verify issues, sub-issues, assignees, dependencies, review evidence and closure reasons.                               |
| Jira Cloud    | Verify both work types, parentage, assignees, blocking links and transitions across all six required statuses.         |

1. **Before each mode.** Start from a clean commit on `main` that ignores `/.agenix/`. Record its revision and track test branches, PRs and native IDs separately. Do not reuse a prior run's item based on its Agenix ID alone.
2. **Between cases.** Retain sanitized evidence and remove only disposable case data. Preserve required inputs, credentials and unresolved work.
3. **After each mode.** Close remaining test PRs and tracker items with the appropriate outcome. Remove obsolete test branches and restore the starting files with a cleanup commit on `main`. Compare the restored tree with the starting revision and check for remaining active items before switching modes.
4. **After testing.** The maintainer [revokes the token](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/) and removes local credentials, the test repository and the Jira project.

### Coverage and Release

- **Routing.** Compare entries, procedures and guide examples with the [invocation table](AGENIX.md#invocation). Test invalid inputs, optional steps, independent data and UI ordering, and instruction lookup through ancestor scopes.
- **Web demonstrations.** Replay both demos and verify that reset restores the expected fixture data. Check that implementation tests target the running frontend.
- **Workspace isolation.** Prepare issue, PR and review drafts for one ticket and a separate task draft. Resume after a branch change and a lost response. Verify that unrelated drafts and credentials remain intact.
- **Record integrity.** Check YAML scalar types, duplicate keys, missing records, invalid references, duplicate IDs, cycles, cancellations and concurrent allocations. Confirm that invalid records block only the work that depends on them.
- **Tracking.** Exercise assignment at creation, pagination, conflicting automation and partial publication. Verify one logical item per approved ID and distinct completion and cancellation outcomes.
- **Jira.** Test both work type mappings, transitions between `Blocked` and `To Do`, and rejection of incomplete mappings. Exercise issue-level denial despite project access and link creation without a returned ID.
- **Delivery.** Test [task dependencies](AGENIX.md#automatic-dependency-evaluation) within one invocation and after interruption, including pending human and PR checks. Exercise atomic commits, revised PRs, supported merge methods and queue changes. Verify tasks before merge and tickets after merge. Check [whole-feature acceptance](AGENIX.md#whole-feature-acceptance) on the final ticket, cancellation, post-merge repair, dependent readiness and separate approval for exposure.
- **Distribution.** Verify `guide` before setup and test installed workflows, shared resources and independent skills on each host. Check UTF-8, paths with spaces, dependency pins, notices and private file exclusions. Run CI without a host on Windows, Linux and macOS.

Apply the [release criteria](AGENIX.md#release-criteria) across all supported product boundaries before distribution. Record host versions, environments, results and gaps before claiming support. Move lasting guidance into runtime resources, contributor documentation and installation instructions before retiring this plan.

## Stage Verification Record

S01–S05 workflows and the read-only `guide` skill have been live-tested end to end in local tracking mode on `phatnguyen975/agenix-sandbox` through verified completion of `F001` (`86bc69842825e4d2a94a81fc1160a048433d57b6`). Host packaging, distribution checks and remote-tracking (`github`, `jira`) delivery runs remain for S06 closeout.

| Stage                        | Tested Revision | Observed Result and Evidence                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Remaining Gaps                                                                                                                                   |
| ---------------------------- | --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| S01 · Shared Rules           | `5c78d89`       | Shared references, tracker guides and templates passed link, anchor, placeholder and rendered-fixture validation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Reverify any rules updated during S06 distribution.                                                                                              |
| S02 · Shared Helpers         | `e360713`       | Offline helper test suite (`66/66` unit tests and end-to-end fixture suite), static checks (`ruff`, `basedpyright --warnings`) and live GitHub Actions, GitHub Issues and Jira Cloud checks passed against `phatnguyen975/agenix-sandbox` and the isolated test Jira project.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Reverify live GitHub Issues and Jira Cloud delivery/repair flows (`72/72` unit tests and live local `verify-status.py` pass on updated helpers). |
| S03 · Foundation             | `baaa657`       | Live end-to-end verification from an isolated staged plugin copy passed all 4 phases (`setup`, `product`, `architecture`, `scaffold`), 4 negative ordering cases, clean-checkout reproduction (16/16 operations), real headless browser UI replay, CI failure-and-recovery trial and PRs #11–#14 (`Artifacts Gate` and `Application Gate` on 3 OS, pre- and post-merge). Merged sandbox baseline `e95c2adb32784ae901185a49bfc70910667d44c8` on `phatnguyen975/agenix-sandbox` (`main`) was carried into S04–S05.                                                                                                                                                                                                                                              | Host installation manifests (S06) and repository branch-protection enforcement (disabled on test repo).                                          |
| S04 · Feature Definition     | `cfc05aa`       | Live end-to-end verification on `F001` (`phatnguyen975/agenix-sandbox`, `main` bumped to `0a415b1`) passed invalid-invocation checks (`spec F001`, `plan F001 tickets`), all 4 `spec` steps (`behavior`, `interfaces`, `data`, `ui`), 2-ticket `plan` (`F001-T01` ready, `F001-T02` blocked, 17/17 criteria), PRs #15–#16 (`Artifacts Gate` and `Application Gate` on 3 OS, pre- and post-merge) and squash merges (`12b5d91`, `38e58ec`).                                                                                                                                                                                                                                                                                                                    | Live headless Playwright replay of `ui-prototype/` (Playwright not installed in sandbox) and remote-tracking `plan` runs.                        |
| S05 · Ticket Delivery        | `cfc05aa`       | Live end-to-end verification on `F001-T01` and `F001-T02` passed dependency blocking (`build F001-T02 tasks`), invalid IDs (`review F001`, `ship F001`), TDD backend + frontend builds (42/42 tests), pre-merge review finding and fix cycle (`F001-T01-06`), leaf `manual` task handling (`F001-T02-04`), whole-feature acceptance (live HTTP/SQLite/web probe), PRs #17–#18 (8/8 checks on 3 OS, pre- and post-merge), squash merges (`2756977`, `86bc698`) and live `verify-status.py --evidence` (`F001-T01`, `F001-T02` and `F001` verified complete; `F002` and `F003` unlocked `ready: true`). Post-test helper and workflow fixes verified (`72/72` unit tests, `ruff`, `basedpyright`, live `verify-status.py` cache speedup and manual-task check). | Live GitHub Issues and Jira Cloud delivery runs, live post-merge repair trial, live merge-queue trial and Playwright browser E2E.                |
| S06 · Guide and Distribution | `cfc05aa`       | Read-only `guide` skill passed live tests for broad overview, invalid invocations (`ship F001`, `product requirements features`) and project-aware next action on the sandbox (`spec F001 behavior`) with zero writes and minimal file reads.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Host adapters, manifests, catalogs, installation docs, cross-host installation/discovery verification and remaining remote-mode live runs.       |
