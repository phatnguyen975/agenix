# Project Content

Resolve every project path from the verified consuming worktree. Give each decision one authoritative record, link to it wherever it applies and keep catalogs and instruction maps current.

## Instructions and Settings

Start with the root `AGENTS.md`, which defines project context, language rules, the documentation map, scope instructions, engineering principles and safeguards. Maintain a thin root `CLAUDE.md` containing `@AGENTS.md` so Claude hosts [import the shared instructions](https://code.claude.com/docs/en/memory#agentsmd), and preserve existing team guidance outside managed sections.

Before editing, read every applicable source from the documentation map and follow the scope instructions through each ancestor scope to every affected module or release unit `README.md`. Keep each scope's instructions focused on its own responsibilities, exclusions, public interfaces, owned data, dependencies, entry points, tests and child scopes; local instructions cannot relax root security, verification or approval rules.

Apply the approved languages for discussion, repository content and product output independently. Write repository documentation to stand on its own without chat history, preserve exact identifiers and required notices, distinguish assumptions from decisions and verify material external claims against primary sources.

## Shared Records

Create only artifacts required by the approved scope. Use Markdown for narrative guidance, a safe deterministic [YAML 1.2](https://yaml.org/spec/1.2.2/) subset for managed records, YAML for OpenAPI and AsyncAPI contracts, JSON for UI demonstration fixtures and native formats for external tools.

| Project Path                              | Authoritative Content                                                                                                                 |
| ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `docs/project/settings.yaml`              | Repository identity, merge policy, scope, product types, targets, tracking mode, tracker settings, helper pins and release operations |
| `docs/project/environment.yaml`           | Verified operations by stable ID, services, permissions, isolation and instruction routing                                            |
| `docs/PRD.md`                             | Users, outcomes, journeys, functional requirements, measurable quality goals, dependencies and exclusions                             |
| `docs/blueprint/`                         | Domain model, architecture, decisions, data and UI design, engineering conventions, verification strategy and codebase layout         |
| `docs/contracts/`                         | Shared interface definitions, schemas, canonical examples and compatibility obligations                                               |
| `docs/features/catalog.yaml`              | Feature IDs, record locations and navigation by requirement                                                                           |
| `docs/features/<feature-id>/feature.yaml` | Feature scope, priority, dependencies, lifecycle status, references, acceptance, delivery strategy, ticket mappings and history       |
| `docs/features/<feature-id>/spec.md`      | Feature scenarios, rules, acceptance criteria, quality allocations, real integrations and exposure boundary                           |

Store feature-specific `api-contract.md`, `data-impact.md` and `ui-prototype/` alongside `spec.md` when applicable. Locate tickets and tasks through the [selected tracking mode](work-items.md#identity-and-coverage).

## Using Shared Templates

Use the owning skill's format for phase-specific documents. When rendering a shared template, replace every `<...>` prompt with confirmed facts, remove template instructions and omit optional sections or fields that do not apply yet. Never invent missing decisions; report the gap, pause dependent work and preserve unrelated content and append-only history on updates.

| Template                                                        | First Use              | Subsequent Updates                                                                                          |
| --------------------------------------------------------------- | ---------------------- | ----------------------------------------------------------------------------------------------------------- |
| [project-instructions.md](../templates/project-instructions.md) | `setup configure`      | Update the documentation map as shared docs change; add scope instructions and verified runs in `scaffold`  |
| [feature.yaml](../templates/feature.yaml)                       | `product features`     | Add `acceptance` in `spec`; add `delivery-strategy` and `tickets` in `plan`; append `decisions` in `ship`   |
| [local-ticket.yaml](../templates/tracking/local-ticket.yaml)    | `plan` (local mode)    | Add `tasks` in `build tasks`; append `results` in `build`/`review`; append `decisions` in `review`/`ship`   |
| [native-ticket.md](../templates/tracking/native-ticket.md)      | `plan` (remote modes)  | Read-only approved scope for `build`, `review` and `ship`; keep mutable state in tracker fields/discussions |
| [native-task.md](../templates/tracking/native-task.md)          | `build tasks` (remote) | Read-only approved criteria and verification for `build` and `review`; keep results in discussions          |

- **Empty lists vs omitted fields.** Use `[]` only where explicit confirmation of an empty set is required: `depends-on`, `checks` for manual-only tasks and `cancellation.affected`. Omit optional fields and sections until their stage or event applies, following each template's field notes.
- **Immutability and history.** Never edit approved definitions or prior entries in `decisions` or `results`. Append new entries with their tested or reviewed revision, and attach `cancellation` only when `status` is `canceled`.
- **Precise references.** Set `source` to a project-relative path with an optional `#heading` or a pinned HTTPS URL, adding `focus` for the exact section, rule, symbol or row and `purpose` when not self-explanatory. Verify the cited passage before relying on it.

```yaml
references:
  - source: "docs/features/F003/spec.md#refunds"
  - source: "docs/PRD.md#payment-rules"
    focus: "FR-17, partial refund exception"
    purpose: "Determines the maximum refundable amount in AC-03."
```

## Artifact Validation

Validate managed records offline with [validate-artifacts.py](../scripts/validate-artifacts.py) both locally and in CI. The helper enforces strict YAML types, valid identifiers and enums, lowercase `status` without `state`, in-root references, dependency graphs, acceptance coverage and baseline immutability.

- **Full validation.** Pass `--baseline <commit>` for baseline comparison; at phase completion, add `--phase` (`setup`–`ship`) and `--scope` (feature ID for `spec`/`plan`, ticket ID for `build`/`review`/`ship`).
- **Settings pins.** During setup or CI, add `--repository`, `--default-branch`, `--helper-repository` and `--helper-revision` to verify `docs/project/settings.yaml` against the repository, default branch and pinned helper.
- **Single file.** Run `--record <path>` alone with `--project` to check one rendered YAML or Markdown file for unfilled placeholders, comments, links, heading anchors and YAML types.

```shell
# Full phase and baseline check
python -B "<installation>/scripts/validate-artifacts.py" --project "<worktree>" --baseline "<commit>" --phase plan --scope F003

# Single rendered file check
python -B "<installation>/scripts/validate-artifacts.py" --project "<worktree>" --record "docs/features/F003/spec.md"
```

## Private Workspace

Keep drafts, evidence caches, handoffs, scratch files and developer credentials under `.agenix/` inside the current worktree. Before any private write, confirm that Git ignores `/.agenix/`, the exact target is untracked and the resolved path stays inside `.agenix/` without symbolic or hard links. Create only what the current invocation needs, naming project files by phase, feature files by `<feature-id>-<phase>` and ticket or task files by full Agenix ID:

| Path Under `.agenix/`   | Contents                                                                                            |
| ----------------------- | --------------------------------------------------------------------------------------------------- |
| `drafts/issues/`        | Draft remote descriptions per ticket or task, e.g. `F003-T02-01.md`                                 |
| `drafts/pull-requests/` | Draft PR bodies, e.g. `F003-spec.md` or `F003-T02.md`                                               |
| `drafts/reviews/`       | Draft review comments, e.g. `F003-T02.md`                                                           |
| `evidence/`             | Sanitized check outputs grouped by item ID and check ID                                             |
| `handoffs/`             | Requested session transfers                                                                         |
| `scratch/`              | Disposable working files                                                                            |
| `credentials/`          | Personal developer credentials under [Jira access rules](trackers/jira.md#access-and-configuration) |

Verify owner, branch, scope and candidate before reusing an existing draft, and never overwrite an unrelated draft. Remove only disposable files for a completed, verified operation while preserving unresolved drafts, requested handoffs and credentials. Keep all private material out of shared validation, logs, commits and distributions, and separate developer credentials from application secrets.
