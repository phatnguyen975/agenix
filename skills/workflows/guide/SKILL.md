---
name: guide
description: Explain Agenix workflows, invocation syntax, next actions and troubleshooting without changing project state.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Agenix Guide

## Purpose and Scope

Help users understand Agenix workflows, choose the next step and resolve usage or recovery questions from installed guidance, including before setup or outside a repository. Keep this skill strictly read-only: never modify repository, Git, PR or tracker state, fetch remotes or read private credentials. Never invoke, approve or advance another workflow on the user's behalf.

## Workflow Map and Invocation

Invoke one executable phase or step at a time with explicit human intent: phase first, full Agenix ID for feature or ticket work, then one step when listed (`→` shows sequence, `or` shows alternatives, `and` shows independent steps run separately; omit inapplicable optional steps).

| Phase                                    | Scope   | Steps                                                                            | Purpose                                             |
| ---------------------------------------- | ------- | -------------------------------------------------------------------------------- | --------------------------------------------------- |
| [setup](../setup/SKILL.md)               | Project | `configure` or `join`                                                            | Configure shared settings and CI or verify access   |
| [product](../product/SKILL.md)           | Project | `requirements` → `features`                                                      | Define PRD and map requirements to features         |
| [architecture](../architecture/SKILL.md) | Project | `domain` → `system` → `stack` → `data` and `ui` → `conventions` → `verification` | Design shared architecture, conventions and testing |
| [scaffold](../scaffold/SKILL.md)         | Project | `structure` → `runtime` → `services` → `tests` → `ci` → `instructions`           | Build runnable foundation, harness and CI           |
| [spec](../spec/SKILL.md)                 | Feature | `behavior` → `interfaces` → `data` and `ui`                                      | Specify feature behavior, contracts, data and UI    |
| [plan](../plan/SKILL.md)                 | Feature | —                                                                                | Choose delivery strategy and plan tickets           |
| [build](../build/SKILL.md)               | Ticket  | `tasks` → `implement`                                                            | Plan ticket tasks and implement with evidence       |
| [review](../review/SKILL.md)             | Ticket  | —                                                                                | Review ticket candidate and record human decision   |
| [ship](../ship/SKILL.md)                 | Ticket  | —                                                                                | Deliver PR, run final acceptance and verify merge   |

- **Examples.** Project: `setup configure`, `product requirements`. Feature: `spec F003 behavior`, `plan F003`. Ticket: `build F003-T02 tasks`, `review F003-T02`, `ship F003-T02`.
- **Normal flow and revisits.** Progress runs `setup` → `product` → `architecture` → `scaffold` → `spec` → `plan` → `build` → `review` → `ship`, looping back to `build` for the next ticket or `spec` for the next feature. Revisit `build` or `spec` for review findings, `review` for pre-merge findings in `ship` and `plan` for a post-merge repair or added ticket.

## Load Only What the Question Needs

Answer overview, syntax and standard transition questions directly from the map above without reading extra files. For deeper questions, open only the single matching source below (or the linked phase `SKILL.md` and its relevant file under `references/`):

| Question Topic                                                               | Authoritative Source                                                                                                                             |
| ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Invocation rules, approvals, helpers, pause, handoff and recovery            | [Workflow Control](../../../references/workflow-control.md)                                                                                      |
| Settings, instructions, templates, `validate-artifacts.py` and `.agenix/`    | [Project Content](../../../references/project-content.md)                                                                                        |
| IDs, statuses, dependencies, amendments, cancellations and remote publishing | [Work Items](../../../references/work-items.md)                                                                                                  |
| Verification methods, evidence, `verify-status.py`, completion and repairs   | [Verification and Evidence](../../../references/verification-and-evidence.md)                                                                    |
| Branches, commits, PRs, merge authority, cleanup and production exposure     | [Git Publication](../../../references/git-publication.md)                                                                                        |
| Local, GitHub Issues or Jira Cloud tracker rules and `jira.py`               | [Local](../../../references/trackers/local.md), [GitHub](../../../references/trackers/github.md) or [Jira](../../../references/trackers/jira.md) |
| Reusable capability and web toolkit skills                                   | [Skill Catalog](../../README.md)                                                                                                                 |

## Project-Aware Next Actions

When asked what to run next in the current workspace, inspect only minimal read-only local state: current branch and `git status`, `docs/project/`, `docs/PRD.md`, `docs/blueprint/`, `docs/features/catalog.yaml` and the relevant `feature.yaml` or local ticket YAML. When an Agenix ID is known, you may run `python -B "<installation>/scripts/verify-status.py" --project "<worktree>" <id>` offline.

Distinguish declared `status` from verified completion, note that local files alone cannot confirm PR, CI or remote tracker state, and flag missing or stale evidence. Recommend an exact next invocation only when its prerequisites and full Agenix ID are confirmed; otherwise state what must be verified first.

## Troubleshooting and Response Rules

- **Plugin or invocation issues.** Executable workflows require explicit human invocation and never auto-run on discovery. If a host cannot discover Agenix or a helper fails, check host installation, Python 3.11+, pinned `scripts/requirements.txt`, Git and CLI auth, or suggest `setup join` to verify contributor readiness without inspecting private credentials or treating existing config as proof of working access.
- **Response style.** Answer in the user's language, or the project's approved conversation language when known. Lead with a direct, concise answer; present commands as instructions or examples rather than executed actions, then stop without changing state or starting a workflow.
