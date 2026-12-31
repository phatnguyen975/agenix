# Configure Project Setup

## Inputs and Applicability

Use `setup configure` to configure a new project in one GitHub repository or amend an existing setup, verifying the result in the same invocation; for personal readiness alone, recommend `setup join`. Require an initial commit on the default branch before writing, stopping to explain any missing prerequisite or scope conflict.

## Method

### Inspect the Project

1. **Verify the target.** Match `origin` to the GitHub repository with authenticated `gh` to derive `repository` and `default-branch` automatically. Verify the active account, default branch tip and Git transport with `git ls-remote`, and check Actions availability and permissions for branch, PR and workflow changes without probing writes.
2. **Resolve merge policy.** Inspect repository merge settings, branch protection, rulesets, required reviews, checks and any merge queue. Derive `merge.queue` and any single allowed or enforced `merge.method` automatically, leaving a setting unresolved only when policy is inaccessible; report protection gaps to the owner without altering repository rules.
3. **Verify the installation.** Check the [runtime and dependencies](../../../../references/workflow-control.md#deterministic-helpers), derive `helper.repository` from installed assets and resolve a fetchable full 40-character `helper.revision` matching installed scripts and `requirements.txt`. Preserve a compatible existing pin unless an update is requested.
4. **Identify the change.** Compare the default branch, worktree and any open setup PR, inspecting [project instructions](../../../../references/project-content.md#instructions-and-settings), settings, ignore rules and workflows for conflicting guidance, duplicate check names and unrelated work. For an amendment, trace affected consumers and preserve decisions outside the request.

### Resolve Open Decisions

Derive every deterministic field from repository metadata, tool inspection, installed assets and existing setup first, asking only about human decisions or inaccessible settings that remain open. Use [Grilling](../../../capabilities/grilling/SKILL.md#workflow) for an interview or several open choices, grouping independent questions with concrete recommendations and trade-offs.

| Decision  | What to Resolve                                                                                                                                                                      |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Project   | Name, users, outcome, repository responsibilities and exclusions. Propose applicable [product types and targets](../assets/settings.yaml) from that scope for confirmation.          |
| Languages | Discussion, repository content and user-facing languages or locales independently; propose defaults from the request and conversation and omit product language when inapplicable.   |
| Merge     | Ask only when multiple allowed methods remain compatible with repository and queue rules, or policy is inaccessible. Recommend a compatible method and resolve conflicts with rules. |
| Tracking  | Local Git records, GitHub Issues or Jira Cloud. For Jira, ask for the site URL and project key only if unknown.                                                                      |
| Release   | Whether any release, deployment, activation or infrastructure operations apply. For each, capture stable ID, type, target and verification; omit the list when none apply.           |

### Verify the Selected Tracker

Use only the selected guide, checking personal access and existing behavior without creating test items, changing records or modifying tracker configuration.

- **[Local](../../../../references/trackers/local.md#record-selection).** Verify Git access for ticket and task records and skip remote issue checks.
- **[GitHub Issues](../../../../references/trackers/github.md#status-mapping).** Verify issue and sub-issue support, permissions, assignment, blocking links, statuses and automation, using the documented fallback only when detailed statuses are unavailable.
- **[Jira Cloud](../../../../references/trackers/jira.md#access-and-configuration).** Complete the Jira access and mapping sequence below.

For remote tracking, check whether a task can close while its parent stays open from existing workflow rules, item history or administrator evidence, and report transitions requiring an authorized item as untested. Derive `native-links` from verified blocking-link support (setting `false` only for confirmed lack of support) and leave affected settings pending for unknown link support, incompatible workflows or unresolved mappings.

#### Jira Access and Mappings

1. Confirm the `site-url` and `project-key`, resolving `cloud-id` automatically from `https://<site>.atlassian.net/_edge/tenant_info` (or ask the administrator if unavailable). If `/.agenix/` is missing from the root `.gitignore`, obtain approval for that change alone, apply it on the [owned setup branch](../../../../references/git-publication.md#branches-and-pull-requests) and verify [private workspace isolation](../../../../references/project-content.md#private-workspace) before initializing storage.
2. Run `initialize --write` through the [Jira helper](../../../../references/trackers/jira.md#cli-operations) without reading `.agenix/credentials/jira.yaml` directly, then probe with `identity`. Pause only if credentials are missing, empty or rejected, instructing the contributor to update `email` and a scoped `api-token` locally (never in chat), then resume with `identity`.
3. Derive `project-id`, `mapping` and `native-links` automatically with `project`, `permissions`, `mapping`, `fields` and `link_types`, verifying [work types and status mappings](../../../../references/trackers/jira.md#work-types-and-statuses), required fields and automation. Ask for human approval only when default `Task`/`Subtask` types or status names are missing or ambiguous, and include all verified IDs and mappings in the setup proposal.

### Apply the Approved Changes

If the merged setup already matches the request, skip edits and publication, run local validation and report current readiness. Otherwise present the proposed settings, helper pin and affected files for [specific approval](../../../../references/workflow-control.md#prerequisites-and-authority), reusing approval for unchanged decisions (configuring a release operation grants no authority to run it). Before editing, prepare or resume the [owned setup branch](../../../../references/git-publication.md#branches-and-pull-requests) against the current default branch via [Autonomous Git Workflow](../../../capabilities/autonomous-git-workflow/SKILL.md#routing), and confirm [private workspace isolation](../../../../references/project-content.md#private-workspace) before any private write.

Follow the [template rules](../../../../references/project-content.md#using-shared-templates), reusing valid files and preserving unrelated team guidance. For new instructions, retain supplied headings, labels and safeguards (translating them when the repository language requires it) and omit unverified application commands:

| Project File                         | Action                                                                                                                                                                         |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `.gitignore`                         | Ensure an effective root `/.agenix/` rule and confirm private paths are ignored and untracked.                                                                                 |
| `docs/project/settings.yaml`         | Render [settings](../assets/settings.yaml) for the selected tracker, keeping IDs as strings and booleans unquoted.                                                             |
| `AGENTS.md`                          | Render [project instructions](../../../../templates/project-instructions.md) with context, languages, safeguards and a settings link. Link only existing scopes and documents. |
| `CLAUDE.md`                          | Include one root `@AGENTS.md` import and preserve compatible team guidance.                                                                                                    |
| `.github/workflows/ci-artifacts.yml` | Render [artifact CI](../assets/ci-artifacts.yml) with the escaped literal default branch and verified helper SHA, preserving GitHub expressions.                               |

## Outputs and Checks

1. **Validate locally.** Run [artifact validation](../../../../references/project-content.md#artifact-validation) with `--phase setup`, the current default-branch SHA as `--baseline` and all four settings flags, supplying expected values from GitHub and verified helper evidence independently of the rendered settings. Validate `AGENTS.md` and `CLAUDE.md` individually with `--record`.
2. **Review the candidate.** Inspect the full diff, including new files, against approved decisions, templates, safeguards, links, imports, private paths and secret exposure. Verify CI syntax, triggers, helper pins, action SHAs and all three runners, checking whether repository rules require `Artifacts Gate` separately from whether it passes.
3. **Publish when authorized.** Present the candidate, evidence, gaps and [publication actions](../../../../references/git-publication.md#candidate-publication) for approval before pushing or opening a PR. Verify all three platform jobs and `Artifacts Gate` on the PR integration revision and any merge group, fixing failures on the same branch and rerunning affected checks.
4. **Verify integration.** Merge only through the PR under [merge and delivery](../../../../references/git-publication.md#merge-and-delivery), reporting any branch-protection or required-check gap separately. Verify merged files, default-branch CI and [decision evidence](../../../../references/verification-and-evidence.md#evidence-and-decisions), reconciling the branch, PR and checks before retrying after an interruption.

## Next Action

Report local validation, publication, policy enforcement and merge status separately. If blocked, identify the prerequisite and recommend resuming `setup configure` once resolved. After verified integration and passing required checks, recommend `product requirements` for a new project or the earliest affected step for an amendment.
