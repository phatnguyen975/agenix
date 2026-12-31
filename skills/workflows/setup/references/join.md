# Verify Contributor Readiness

## Inputs and Applicability

Use `setup join` to verify a contributor's tools and personal access against the merged project setup, asking only to resolve an ambiguous target, account or role that changes required permissions. Record the starting branch, `HEAD`, index and worktree changes in the session and preserve that state along with all shared files, repository policy and tracker records. The only permitted write is initializing missing `.agenix/credentials/jira.yaml` storage in the requested worktree.

## Method

### Verify the Merged Setup

1. **Identify the baseline.** Match `origin` to the GitHub repository with authenticated `gh`, verify the default branch and current SHA and confirm Git transport separately with `git ls-remote`. Report any access you cannot confirm.
2. **Locate the settings.** Read `docs/project/settings.yaml` at the merged default-branch SHA, never substituting a local branch or open PR copy. If settings are missing, report any pending setup PR and stop without running checks that require merged settings or tracker access; if the revision is unavailable, pause dependent checks.
3. **Verify the installation.** Check the [runtime and dependencies](../../../../references/workflow-control.md#deterministic-helpers) and verify the merged `helper.repository` and `helper.revision` against trusted installation or upstream evidence, pausing dependent checks if compatibility is unresolved.
4. **Compare the worktree.** Compare local settings, [root instructions](../../../../references/project-content.md#instructions-and-settings), `.gitignore` and `.github/workflows/ci-artifacts.yml` against their merged copies without modifying the contributor's checkout. If local differences affect validation, run offline checks on a clean checkout of the verified revision or report the gap.
5. **Validate the baseline.** Run [artifact validation](../../../../references/project-content.md#artifact-validation) with `--phase setup`, the verified SHA as `--baseline` and all four settings flags using independent GitHub and helper evidence. Validate `AGENTS.md` and `CLAUDE.md` individually with `--record`.
6. **Review the guidance.** Compare root instructions against the [project instructions template](../../../../templates/project-instructions.md) for language rules, documentation map, scopes and safeguards. Verify the `@AGENTS.md` import in `CLAUDE.md`, host instruction loading (reporting unavailable host runtime checks separately from file and link inspection), private workspace protection and that `.github/workflows/ci-artifacts.yml` matches the merged default branch, helper pin and [artifact CI template](../assets/ci-artifacts.yml).

### Verify Personal Access

Check GitHub identity, branch and PR permissions, Actions visibility and effective merge rules for the contributor's role, comparing configured `merge.method` and `merge.queue` against repository rules. Verify the three platform results and `Artifacts Gate` on the merged revision separately from whether the gate is required. Then check personal access for the merged tracking mode only without creating or changing items:

- **[Local](../../../../references/trackers/local.md#record-selection).** Verify access to Git records and GitHub PR and CI evidence, skipping remote issue checks.
- **[GitHub Issues](../../../../references/trackers/github.md#status-mapping).** Verify issue and sub-issue access, assignment, blocking links and status handling, comparing actual support with recorded settings.
- **[Jira Cloud](../../../../references/trackers/jira.md#access-and-configuration).** Stop without editing `.gitignore` if the worktree's Jira target differs from merged settings or [private workspace isolation](../../../../references/project-content.md#private-workspace) fails. Authenticate privately via the [Jira helper](../../../../references/trackers/jira.md#cli-operations) (`initialize --write` and `identity` without reading `.agenix/credentials/jira.yaml` directly), then verify `project` ID, `permissions`, `link_types` against `native-links` and [saved mappings](../../../../references/trackers/jira.md#work-types-and-statuses).

## Outputs and Checks

Report the repository, verified revision and helper compatibility, separating verified access, denial and unavailable evidence for each required permission. Distinguish personal readiness from shared configuration or policy gaps, and identify the actions blocked by each gap (including transitions that require an authorized item). Confirm that the starting branch, `HEAD`, index and shared files remain unchanged, reporting any private credential initialization without exposing secrets. After an interruption or account change, recheck the target and repeat affected checks.

## Next Action

When ready, identify the next eligible action for the requested work. For personal access or tooling gaps, explain the remedy and recommend rerunning `setup join`; for shared setup gaps, cite the pending PR or recommend `setup configure` to the project owner. No publication is needed.
