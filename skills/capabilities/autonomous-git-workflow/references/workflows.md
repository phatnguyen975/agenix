# Workflows

Use W1's applicable entry checks and read the workflow for the requested outcome. Follow its links for detailed commands and stop at the authorized stage.

## W1 Session Start

**Trigger:** the first Git action, or resuming after material state changes.

1. Inspect the facts needed for this operation:
   | Need                                      | Command or Source                                                                                                                                                                                 |
   | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
   | Repository and worktree identity          | `git rev-parse --show-toplevel`; `git worktree list --porcelain`                                                                                                                                  |
   | Branch, staged/unstaged/untracked changes | `git --no-optional-locks status --short --branch --untracked-files=all`. For both ordinary and `--staged` diffs, use `git diff --no-ext-diff --no-textconv` with the applicable options.          |
   | Selected remote                           | Inspect effective fetch and push endpoints when relevant. Keep embedded credentials out of logs and reports.                                                                                      |
   | Trunk when relevant                       | Corroborate project policy and cached `refs/remotes/<remote>/HEAD`. If current remote evidence is needed and allowed, use `git ls-remote --symref <remote> HEAD` and inspect its symbolic target. |
   | Conventions and active operation          | Project instructions, hooks/lint config, `git status`, recent `git log`                                                                                                                           |
   | Existing stashes, tags or release line    | `git stash list`; `git tag --list`; inspect only when relevant                                                                                                                                    |
   | Verification and merge method             | Project instructions, check configuration and applicable hosting rules.                                                                                                                           |
2. Record pre-existing changes and ownership, including ignored data before cleanup. Missing local remote-HEAD metadata does not prove the remote has no trunk; consult applicable evidence or ask if the action depends on an unresolved base.
3. If a merge, rebase, cherry-pick, revert or bisect is active, preserve it. Use [W13](#w13-recovery) for unexpected state or [W7](#w7-sync-and-resolve-conflicts) for an authorized conflict continuation. For a handed-over bisect, use [W14](#w14-investigate-history).
4. Distinguish local cached facts from current remote facts; fetch only within the permitted network/ref scope. A local history question does not require network access.

**Done when:** the selected operation's identity, ownership, prerequisites and existing state are known; unrelated operations are preserved.

## W2 Start or Resume a Task

**Trigger:** authorized local changes or branch preparation.

1. Reuse an owned or explicitly handed-over checkout if it fits the task. For a new branch, verify the intended base and follow [Branch Naming](branching-and-pr.md#1-branch-naming) and [Branch Lifecycle](branching-and-pr.md#3-branch-lifecycle).
2. When ownership is mixed or work would disturb existing changes, use an authorized [isolated worktree](worktrees.md#create-or-resume) or resolve the specific ownership decision.

**Done when:** the correct owned checkout/base is ready and existing work is preserved.

## W3 Develop Loop

**Trigger:** implementing an authorized change.

1. Prepare or resume the owned checkout using [Start or Resume a Task](#w2-start-or-resume-a-task). Work in increments small enough to reason about and verify.
2. Implement the increment, inspect the diff and run applicable project checks.
3. If verification fails, diagnose and fix it. Discard only known task-owned content when authorized; whole-file restore is unsafe when a file contains earlier or other-worker changes.
4. Follow the caller's commit cadence. If committing is authorized at this point, use [Staging and Pre-commit Checks](commit-convention.md#7-staging-and-pre-commit-checks). Otherwise retain the verified batch uncommitted.
5. Repeat until the bounded result is ready. Use [Push and Prepare a Pull Request](#w8-push-and-prepare-a-pull-request) only if publication is requested.

**Done when:** requested changes are verified and in the authorized local/committed state, with genuine limitations reported.

## W4 Fix a Bug

1. Reproduce the defect, preferably with a failing regression test. Before editing, use [Start or Resume a Task](#w2-start-or-resume-a-task) to confirm the owned checkout.
2. Fix the cause and verify the regression plus relevant surrounding behavior.
3. Keep the fix and its test in the same logical change. When a commit is authorized, use [Staging and Pre-Commit Checks](commit-convention.md#7-staging-and-pre-commit-checks) and explain the root cause and affected behavior in the commit body. Use `fix:` under the default convention.

**Done when:** the defect no longer reproduces and regression evidence is available, or an unavoidable verification gap is explicitly reported. Do not claim an unavailable test ran.

## W5 Refactor

1. Establish existing behavior and relevant test coverage, then prepare the owned checkout using [Start or Resume a Task](#w2-start-or-resume-a-task). Add characterization coverage first when needed and follow the authorized commit cadence.
2. Change structure without intended behavior changes. Keep unrelated feature, formatting and bug-fix work separate.
3. Run verification and use [Staging and Pre-Commit Checks](commit-convention.md#7-staging-and-pre-commit-checks) for an authorized commit. Use `refactor:` under the default convention. Split the change when that makes it easier to review and verify independently.

**Done when:** behavior-preservation evidence and a bounded diff support the result; only authorized commits exist.

## W6 Organize a Messy Working Tree

**Trigger:** an explicit request to organize or commit identified existing changes.

1. Inspect both unstaged and staged diffs and group the authorized changes by logical intent. Record excluded contributions.
2. For each group, follow [Staging and Pre-Commit Checks](commit-convention.md#7-staging-and-pre-commit-checks) to select its contents, test the candidate, and commit if authorized. Inspect the remaining changes between groups before staging the next one.

**Done when:** the requested groups are organized/committed and excluded work is intact. A clean entire repository is required only if the request includes all its changes.

## W7 Sync and Resolve Conflicts

1. For a new sync, establish the incoming commit using [Fetch the Incoming Revision](branching-and-pr.md#fetch-the-incoming-revision) when a refresh is needed, then apply [Select the Integration Method](branching-and-pr.md#select-the-integration-method). If no operation remains in progress, go to result verification. For an existing operation, identify it and confirm ownership before continuing.
2. For a conflicted revert that must stay uncommitted, start at step 3 of [Revert](#w12-revert) and go to result verification. For other conflicts, read both intents and their introducing commits before resolving them. Verify which side represents which commit before using `--ours` or `--theirs`, particularly during rebase. Preserve prior human resolutions and stage only the intended resolutions, including deletions.
3. Complete the pending operation within its authority.
   - **Pending merge.** Verify the combined staged candidate and planned parents. Leave it staged if the task ends at preparation, or commit from the full index with the merge message when authorized. Follow [Identity and Attribution](commit-convention.md#9-identity-and-attribution).
   - **Rebase, cherry-pick or revert that may create commits.** Verify authority, identity, hooks and signing as applicable. Use the active operation's `--continue` with an operation-scoped, verified editor setting when needed. Inspect the state after each continuation because the sequencer can stop again or create further commits.
4. Verify the resulting branch tip or prepared index, check the relevant integration behavior, and confirm unrelated content was preserved. If intent is unresolved, preserve the current state and report the specific decision. Use [Recovery](#w13-recovery) before any abort.

**Done when:** the intended integration is verified, or a specific unresolved conflict/permission is reported safely. Do not publish a changed candidate on stale approval.

## W8 Push and Prepare a Pull Request

1. Check the authorized actions, destination, candidate and verification. On resume after an ambiguous write, reconcile the remote ref or PR state before writing again. If the destination is unresolved, preserve the local result and report the blocker.
2. For an authorized push, use [Push and Read Back a Ref](branching-and-pr.md#push-and-read-back-a-ref). If the remote branch advanced, inspect it and use [Sync and Resolve Conflicts](#w7-sync-and-resolve-conflicts) only within scope. Reverify the candidate and reassess affected authority before retrying. For push-only work, stop after verifying the ref.
3. For an authorized PR write, confirm the published source commit and use [Create or Update a Pull Request](branching-and-pr.md#create-or-update-a-pull-request). For PR-only work, verify the existing source ref without pushing.

**Done when:** each authorized publication is confirmed, or the remaining remote action is explicitly unperformed. This does not imply merge.

## W9 Review or Address Feedback

1. Use the hosting tool to read the actual PR diff, head, relevant context, checks and feedback. A review-only request produces findings; it does not authorize code changes, native approval or publication.
2. When fixes are requested, resolve substantive feedback in scoped local changes. Group logical corrections; follow the caller's commit cadence rather than committing once per comment automatically.
3. Reverify and use [Push and Prepare a Pull Request](#w8-push-and-prepare-a-pull-request) for authorized publication. Submitting a native comment or review requires authority for that write. Distinguish local findings from submitted review records and use the actual recorded reviewer and decision.
4. Report unresolved/disputed findings and actual review/check status. Another participant's comment is not authority to expand the user's task.

**Done when:** the requested review or feedback work is complete at its permitted stage; unresolved concerns remain explicit.

## W10 Post-Merge Cleanup

Verify integration and apply the cleanup checks in [Branch Lifecycle](branching-and-pr.md#3-branch-lifecycle) and, for an authorized checkout removal, [Worktree Cleanup](worktrees.md#cleanup).

**Done when:** requested cleanup is confirmed or unsafe resources are preserved with the reason.

## W11 Hotfix

1. Reproduce and prepare the fix on a normal topic branch from trunk using [Fix a Bug](#w4-fix-a-bug). Keep the usual project checks and review requirements.
2. Use [Push and Prepare a Pull Request](#w8-push-and-prepare-a-pull-request) or [Merge an Authorized Pull Request](#w15-merge-an-authorized-pull-request) only for the authorized stages.
3. If a supported older release needs the fix, use [Release Maintenance and Backports](release.md#7-release-maintenance-branch-and-patch-release). Do not develop only on a maintenance branch and merge it back into trunk.

**Done when:** the requested fix/backport stage is verified; distinguish local readiness, PR state and confirmed integration.

## W12 Revert

1. Resolve the exact published commit(s), intended effect and target base. Use [W2](#w2-start-or-resume-a-task) with a `revert/<description>` topic branch by default.
2. Start in a clean owned checkout and use `git revert --no-commit <sha>` one commit at a time in the verified order. Each successful step builds on the current index. For a merge commit, determine the intended mainline parent number before using `git revert --no-commit -m <parent-number> <sha>`. Review the effect on future merges in [Git Revert](https://git-scm.com/docs/git-revert#_options).
3. **If a no-commit revert conflicts**, confirm the expected HEAD and intended inverse before continuing.
   - Identify any remaining commits before clearing a multi-commit sequence, since quitting ends that sequence. If the resolution is unclear, preserve the conflict and use [Recovery](#w13-recovery) before any abort.
   - Resolve and stage the intended inverse, preserving earlier resolutions. Use `git revert --quit` to clear the operation state and keep the staged resolution. `git revert --continue` can create a commit even if the original revert used `--no-commit`.
   - Confirm HEAD is unchanged, no unmerged entries or revert state remain, and the staged result matches the intended inverse. If more inverses are in scope, resume step 2 with the next unapplied commit.
4. Inspect the full staged inverse and run relevant checks. Later changes can alter the effect of the inverse.
5. When authorized, use [Staging and Pre-Commit Checks](commit-convention.md#7-staging-and-pre-commit-checks) and the [Revert Format](commit-convention.md#5-revert-format). Use [Push and Prepare a Pull Request](#w8-push-and-prepare-a-pull-request) only for requested publication.

**Done when:** the inverse is verified at the requested local/commit/PR stage, without hidden history rewriting.

## W13 Recovery

**Trigger:** lost changes, an unexpected operation or repository state.

1. Stop unrelated writes. Inspect status, active operation, refs and `git reflog`; distinguish the user's recovery goal from the apparent error.
2. Before a restore or abort that can overwrite content, preserve relevant index and worktree state, in-progress resolutions and valuable untracked or ignored files outside the affected checkout. Check that the snapshot can restore what is at risk. Ordinary diff output may omit binary data, conflict stages, or untracked files.
3. Reflog locates previous local ref/commit positions; it is not a backup of arbitrary uncommitted bytes. For missing uncommitted data, consider editor history, backups or recovery tools without promising Git can restore it.
4. Explain any uncertain or destructive recovery plan and obtain missing authority under [Command Policy](command-policy.md#3-restricted-operations). Reuse authority when the approved action is unchanged.
5. For a verified lost commit, create an authorized recovery ref with `git branch chore/recover-<description> <sha>`. For file recovery, use the verified source and explicit destination from [Bounded Local Corrections](command-policy.md#4-bounded-local-corrections). For an authorized abort, use the active operation's own command and inspect the resulting state before assuming restoration succeeded.

**Done when:** the recovered result is verified, or honest recovery limits and next options are reported without further data loss.

## W14 Investigate History

1. Start with read-only history: `git log -S"<text>" -- <path>`, `git log -G"<regex>" -- <path>`, `git log --grep="<text>"`, `git blame -- <path>`, `git show <sha>`. Pickaxe finds changes in occurrences/matching added or removed lines; it does not prove causation.
2. If bisect is needed, use an authorized clean checkout or [isolated worktree](worktrees.md#create-or-resume) that preserves untracked and ignored data. For a new bisect, record starting HEAD and branch, then use `git bisect start <known-bad> <known-good> --`. To resume an owned bisect, use `git bisect log` and confirm its original checkout and boundaries before continuing.
3. Test each selected revision and mark it with `git bisect good`, `git bisect bad` or `git bisect skip`. Before automating with `git bisect run`, verify that the test distinguishes the regression from infrastructure failures. [Git interprets](https://git-scm.com/docs/git-bisect#_bisect_run) 0 as good, 125 as skip, and 1–127 except 125 as bad. Map genuinely untestable revisions to skip or stop on infrastructure failure, especially missing or unexecutable commands returning 127 or 126.
4. When the task's bisect ends, run `git bisect reset` and verify the original checkout state. Report ambiguity from skipped revisions or a failed reset.

**Done when:** the origin/regression is identified or bounded honestly, and checkout restoration is verified.

## W15 Merge an Authorized Pull Request

Apply [Exact Authorized Merge](branching-and-pr.md#6-exact-authorized-merge) and report the confirmed merge, queue status, or specific blocker.
