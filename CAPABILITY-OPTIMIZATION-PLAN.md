# Capability Optimization Plan

**Status:** Approved.

## Goal and Scope

- Review and optimize the 21 Agenix-authored Capability skills listed in [Progress](#progress). Each skill directory must work when installed on its own on a compatible skill host.
- Cover each skill's `SKILL.md` and its own supporting resources and metadata. Update its entry in [the skill catalog](skills/README.md) when its documented purpose or applicability changes.
- Exclude imported skills, `agx-*` workflow changes, plugin-wide runtime changes and release work. Keep the plugin at `1.0.0`.
- This plan proposes a dedicated Capability review beyond the composition-blocker work recorded in the [v1 implementation plan](docs/agenix-plan.md#phase-2---capability-preparation). The [proposal's standalone contract](docs/agenix-proposal.md#skill-contract) remains the design baseline.

## Acceptance Criteria

### Standalone and Portable

- The skill can complete its core task from its own directory plus inputs and prerequisites declared to the caller. It requires no other skill, full Agenix installation, `agx-*` workflow, Agenix path, marker, tracker or gate.
- Keep the method independent of project conventions, programming languages and frameworks. Use technology-specific examples only where they clarify the method. Declare inherent prerequisites such as Git for `autonomous-git-workflow` and an available CodeGraph index for `codegraph-intelligence`.
- Keep skill-owned references, scripts and templates local to the skill directory. Take project paths, output formats and constraints from the caller or project context. Check inbound links before moving or changing an exposed resource. Preserve compatibility where possible and record any needed caller change for separate work.

### Accurate and Actionable

- Verify material claims, commands, tool behavior and version-sensitive examples against authoritative sources. Prefer official documentation, primary specifications, or the relevant implementation and its tests. Cite the narrowest useful source where it supports a decision or helps validate a claim.
- State the applicability and limits of a practice. Remove unsupported claims, fabricated examples presented as evidence, and defaults that depend on unconfirmed project choices. Identify illustrative examples as examples.
- Keep clear instructions for prerequisites, safety boundaries, essential checks and observable outputs. Let the agent choose techniques, tools and sequencing where the outcome permits. Preserve substantive checks and established behavior unless the evidence supports a correction within scope.

### Concise and Consistent

- Use a consistent order in `SKILL.md` where applicable: **Purpose and Scope**, **Inputs**, **Workflow**, **Outputs**, and **Verification**. Include applicability and exclusions in **Purpose and Scope**. Add sections only when the skill needs them.
- Write a focused frontmatter description that distinguishes when to use the skill. Keep the common task path in `SKILL.md`. Load detailed guidance from a local reference only when the task calls for it. Give each instruction one owner within the skill.
- Prefer direct wording, short bullets for discrete points and numbered lists when order matters. Use paragraphs when prose aids understanding and limit each paragraph to four sentences. Use tables for comparisons or structured lookups.
- Use title case for headings, subheadings and table column headers. Capitalize principal words and keep articles, coordinating conjunctions and short prepositions lowercase unless they begin or end the title. Preserve literal identifiers and official product names.
- Compare the before and after instructions for duplication, default reading load and clarity. Use word count or a token estimate when it helps explain a material change. Keep examples and details that support correct decisions.

## Execution and Publication

1. **Select one skill.** After plan approval, read `AGENTS.md`, this plan and the selected skill's local resources. Check the working tree and prior publication. Resume any unfinished skill before selecting another. Otherwise select the first pending row. The listed order is an execution convention. Skills have no implementation dependencies on one another.
2. **Review and revise.** Check the row's focus and the common acceptance criteria. Inspect callers and sibling skill descriptions as needed to verify interfaces and clarify boundaries. Limit edits to the selected skill and applicable records. Record a verified no-change outcome when the existing skill already meets the criteria.
3. **Verify.** Review the intended diff and check Markdown, UTF-8, frontmatter, local links and relevant inbound links. Inspect a standalone copy or equivalent isolated view for cross-skill and plugin dependencies. Walk through a representative task and one relevant boundary case using only the skill and its declared inputs. Label walkthroughs as such. Run affected executable helpers with safe inputs when applicable and record what actually ran.
4. **Record progress and publish.** Add a short receipt for the selected skill, then commit the verified changes and plan update together under the maintainer's Git authorization. Push to the authorized remote and branch, and confirm the published revision. If publication fails or authority is missing, keep the work pending publication and resolve or report the blocker before starting another skill. Never broaden scope to resolve a publication issue.

Execution and publication follow the maintainer's authorization for the selected skill. Confirm the permitted publication destination as part of that authorization.

## Progress

- The table is the progress record. Each row links to its skill and identifies the main review focus. The common acceptance criteria and verification procedure apply to every row.
- Use `Pending`, `In Progress`, `Blocked`, or `Complete`. A row marked `Complete` is final only when the commit containing that update is confirmed on the authorized remote. An unpublished completion update must be reconciled before another skill starts.
- Add one bullet under [Verification Receipts](#verification-receipts) for the current skill. Record the outcome, checks and results, material source references, remaining limitations or blockers, and the next action when unfinished. Use the commit that contains the receipt as the publication reference through Git history.

| #   | Capability                                                                           | Review Focus                                                                             | Status   |
| --- | ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------- | -------- |
| 1   | [context-priming](skills/context-priming/SKILL.md)                                   | Select enough context and reconcile sources, scope and unresolved facts.                 | Complete |
| 2   | [grilling](skills/grilling/SKILL.md)                                                 | Resolve consequential decisions and stop once dependent work is unblocked.               | Complete |
| 3   | [ideation](skills/ideation/SKILL.md)                                                 | Explore meaningful options and document the basis for a direction.                       | Complete |
| 4   | [prd-writing](skills/prd-writing/SKILL.md)                                           | Connect product outcomes, user journeys, requirements and success measures.              | Pending  |
| 5   | [domain-modeling](skills/domain-modeling/SKILL.md)                                   | Define business language, boundaries and invariants independently of implementation.     | Pending  |
| 6   | [evolutionary-architecture-design](skills/evolutionary-architecture-design/SKILL.md) | Connect drivers, trade-offs, incremental change and fitness functions.                   | Pending  |
| 7   | [codebase-design](skills/codebase-design/SKILL.md)                                   | Define source boundaries, ownership, dependencies and structural checks.                 | Pending  |
| 8   | [database-design](skills/database-design/SKILL.md)                                   | Derive data models, integrity rules and access patterns from requirements.               | Pending  |
| 9   | [spec-writing](skills/spec-writing/SKILL.md)                                         | Define feature behavior, states and verifiable acceptance scenarios.                     | Pending  |
| 10  | [api-contract-design](skills/api-contract-design/SKILL.md)                           | Define consumer-visible interactions and check compatibility across supported protocols. | Pending  |
| 11  | [data-impact-analysis](skills/data-impact-analysis/SKILL.md)                         | Trace persistence changes, affected consumers, migration risks and verification needs.   | Pending  |
| 12  | [test-strategy-design](skills/test-strategy-design/SKILL.md)                         | Match risks with checks, environments, run conditions and evidence.                      | Pending  |
| 13  | [work-breakdown-planning](skills/work-breakdown-planning/SKILL.md)                   | Define verifiable work, hard dependencies and execution order.                           | Pending  |
| 14  | [incremental-implementation](skills/incremental-implementation/SKILL.md)             | Execute verifiable increments and report partial work accurately.                        | Pending  |
| 15  | [tdd](skills/tdd/SKILL.md)                                                           | Derive behavior checks and preserve the Red–Green–Refactor feedback loop.                | Pending  |
| 16  | [systematic-debugging](skills/systematic-debugging/SKILL.md)                         | Isolate the cause of a failure and verify the authorized fix.                            | Pending  |
| 17  | [code-simplification](skills/code-simplification/SKILL.md)                           | Improve readability while preserving observable behavior.                                | Pending  |
| 18  | [codegraph-intelligence](skills/codegraph-intelligence/SKILL.md)                     | Declare tool and index prerequisites and verify graph findings against source.           | Complete |
| 19  | [code-review](skills/code-review/SKILL.md)                                           | Review a bounded change and tie findings to evidence, impact and scope.                  | Pending  |
| 20  | [autonomous-git-workflow](skills/autonomous-git-workflow/SKILL.md)                   | Preserve ownership, authorization, repository state and verified publication.            | Pending  |
| 21  | [handoff](skills/handoff/SKILL.md)                                                   | Preserve decisions, evidence, incomplete work and the next safe action across sessions.  | Complete |

## Verification Receipts

- **`context-priming`** reduced `SKILL.md` from 1,403 to 626 whitespace-delimited words and aligned the Codex invocation prompt. Checked the [standalone contract](docs/agenix-proposal.md#skill-contract) and [workflow binding](docs/agenix-plan.md#2-workflow-composition). The skill-creator validator, UTF-8 and YAML checks, Markdown structure and inbound links, and `git diff --check` passed. Inspection of the skill directory in isolation found no required external resources. In a manual walkthrough of an unfamiliar area, the applicable instructions, owning requirement, and affected source supported the next authorized action, so retrieval stopped. In a manual resume walkthrough, an old test result remained historical and an inaccessible contract blocked only the decision that needed it. These were walkthroughs of the instructions. The maintainer approved the changes.

- **`grilling`** consolidated question planning and answer resolution in `SKILL.md`, removed examples and retired the two references after confirming that no callers linked to them. The entrypoint is 779 whitespace-delimited words, down from 940 in the baseline, and contains the complete interview method. The Codex prompt and catalog match the entrypoint. The skill-creator validator passed on an isolated copy with only `SKILL.md` and `agents/openai.yaml`. UTF-8, YAML, basic Markdown, inbound links, and `git diff --check` passed. Checked the [standalone contract](docs/agenix-proposal.md#skill-contract) and [workflow binding](docs/agenix-plan.md#shared-capability-routes). Manual walkthroughs covered a prerequisite followed by dependent choices, a grouped round followed by a partial reply and an early stop, and a reply that cited an unavailable standard followed by scoped delegation. The summaries retained unresolved decisions and their impact, applicable prior decisions, and the basis for delegated choices. These were instruction walkthroughs. The maintainer approved the consolidated skill and authorized publication to the tracked branch.

- **`ideation`** clarified exploration, comparison, and concept outputs and their checks. It retained seven lenses, seven frameworks, all seven SCAMPER operations, the standalone save default, and all links used by the [PRD caller](skills/agx-prd/references/define.md#2-resolve-material-gaps). The entrypoint went from 1,319 to 1,134 whitespace-delimited words. Total Markdown fell from 3,832 to 2,251 words after checking inbound links and removing the example file.

  The [technique reference](skills/ideation/references/ideation-techniques.md) links to the SCAMPER, How Might We, Jobs to Be Done, pre-mortem, and analogous inspiration sources used in review. The skill-creator validator, UTF-8, YAML, Codex metadata, basic Markdown, local links, inbound links, and `git diff --check` passed. Manual walkthroughs from the isolated skill covered exploration, an open comparison for PRD, an already-settled direction, a delegated concept saved at the default path, a provisional draft saved at a supplied path, and a destination collision. Both saves were read back and the collision left the existing file intact.

  A follow-up review made the comparison steps and assumption tiers easier to scan and clarified the difference between a binding limit and the uncertainty about meeting it. Repeat walkthroughs set aside an option known to exceed the limit, kept an unmeasured option conditional, and paused a final concept awaiting a choice. A confirmed concept was saved and read back at the default path.

  The concept template gives **Scope and Exclusions** and **Next Step** their own sections. The final cross-file review clarified provisional feasibility, reserved new checks for material uncertainty, and refreshed the SCAMPER citation. The isolated validator and structure checks passed. Manual walkthroughs covered exploration without a save, comparison where all options violated a binding limit, a provisional draft at a supplied path, and a confirmed concept at the default path using existing findings. Both saved artifacts were read back. The maintainer approved the final skill and authorized publication to the tracked branch.

- **`codegraph-intelligence`** puts query selection for eight situations in `SKILL.md` and keeps syntax in one optional reference. The skill uses CodeGraph CLI v1.6.7 for its examples, checks capabilities on the installed CLI, and summarizes findings. Total Markdown fell from 2,356 to 1,523 whitespace-delimited words, with the entrypoint at 991 compared with 891 in the baseline. Checked the [standalone contract](docs/agenix-proposal.md#skill-contract), [workflow binding](docs/agenix-plan.md#shared-capability-routes), [reference CLI guide](https://github.com/colbymchenry/codegraph/blob/v1.6.7/site/src/content/docs/reference/cli.md), and [affected-test options](https://github.com/colbymchenry/codegraph/blob/v1.6.7/README.md#codegraph-affected).

  Checks passed for the isolated layout, UTF-8, YAML, Codex metadata, Markdown structure, local and inbound links, and `git diff --check`. Manual instruction walkthroughs covered an incoming-call query, a PR with and without a confirmed comparison, an installed release with only some of the needed CLI capabilities, and a renamed file with a stale candidate index. Live queries were unavailable because `codegraph` was not on PATH. The maintainer approved the skill and authorized publication to the tracked branch.

- **`handoff`** keeps its Markdown template and compaction and redaction guidance in `SKILL.md`. The default reading path fell from 1,566 to 915 whitespace-delimited words. The Codex prompt matches the entrypoint. The skill-creator validator passed on an isolated copy, along with UTF-8, YAML, basic Markdown, and link checks for the catalog and ten workflow callers. Checked the [standalone contract](docs/agenix-proposal.md#skill-contract) and [workflow binding](docs/agenix-plan.md#shared-capability-routes). Git probes in a temporary repository covered tracked paths, ignore negation, ignored parent directories, literal brackets in filenames, and post-save checks. Manual walkthroughs distinguished historical evidence from a pending check, identified an access request as the next action, preserved a destination owned by another work thread, and created unique files in the operating system's temporary directory for a non-Git document with no destination supplied. The [shared handoff template](templates/evidence/handoff.md) still supplies the Agenix workflow destination. Installed-host behavior was not tested. The maintainer approved the skill and authorized publication to the tracked branch.
