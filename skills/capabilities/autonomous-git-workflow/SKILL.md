---
name: autonomous-git-workflow
description: Perform scoped Git work while preserving unrelated changes. Use for repository history, branches, worktrees, commits, synchronization, conflicts, pushes, pull requests, authorized merges, recovery, and releases.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Autonomous Git Workflow

## Purpose and Scope

Handle the requested Git operation and preserve unrelated work. Follow the project's collaboration model, defaulting to short-lived topic branches, small verified changes, and review-based integration into a stable trunk. For long-lived or large changes, assess integration drift and whether the change can be split, and isolate unfinished behavior when needed.

Git manages repository content and refs. Use the project's hosting tool for pull requests, native reviews, required checks, and merge queues. Hosting administration and pipeline design are outside this skill's scope.

## Inputs

Use an installed Git version that supports the selected operation. For hosting actions, verify that the project's hosting tool is available, authenticated, and supports the requested operation with the required permissions. Continue independent Git work when hosting access is unavailable.

Establish the requested outcome, repository, applicable permissions, and project instructions. For writes, identify a checkout and branch owned by the task or handed over for the stated purpose. Resolve the remote, base and candidate when the action depends on them. Use the caller's task breakdown, verification, commit cadence and output requirements where supplied.

## Workflow

1. **Inspect.** Apply the relevant [Session Start](references/workflows.md#w1-session-start) checks to identify the repository, existing changes and any active Git operation. Read-only work can stay in the current checkout.
2. **Bound the action.** Local preparation, committing, pushing, PR writes, merging, cleanup, and release require applicable authority for each effect. Reuse authority that already covers the action. For writes and remote access, use the applicable [Command Policy](references/command-policy.md#1-tiers) entries. Preserve pre-existing staged, unstaged, untracked, and ignored content.
3. **Follow the matching route.** Use [Routing](#routing) to open the procedure for the requested outcome. Substitute verified values for angle-bracket placeholders and confirm syntax in installed help when uncertain. For Git writes that take paths, quote for the shell and check pathspec interpretation before acting.
4. **Verify and report.** Check the actual state after the selected operation, reconcile uncertain remote writes before retrying, and stop at the requested stage.

## Routing

### Local Work and History

| Requested Outcome                           | Start Here                                                                                                                                                                                    |
| ------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Start or resume Git work                    | [Session Start](references/workflows.md#w1-session-start)                                                                                                                                     |
| Name, create, or resume a branch            | [Branch Naming](references/branching-and-pr.md#1-branch-naming) and [Start or Resume a Task](references/workflows.md#w2-start-or-resume-a-task)                                               |
| Use an isolated or handed-over worktree     | [Worktree Ownership](references/worktrees.md#ownership-and-shared-state) and [Create or Resume](references/worktrees.md#create-or-resume)                                                     |
| Implement a change, fix a bug, or refactor  | [Develop Loop](references/workflows.md#w3-develop-loop), [Fix a Bug](references/workflows.md#w4-fix-a-bug), or [Refactor](references/workflows.md#w5-refactor)                                |
| Draft a commit message or check attribution | [Commit Format](references/commit-convention.md#1-format) or [Identity and Attribution](references/commit-convention.md#9-identity-and-attribution)                                           |
| Group mixed changes, stage, or commit       | [Organize a Messy Working Tree](references/workflows.md#w6-organize-a-messy-working-tree) or [Staging and Pre-Commit Checks](references/commit-convention.md#7-staging-and-pre-commit-checks) |
| Correct an unpublished commit               | [Amend and Fixup](references/commit-convention.md#8-amend-and-fixup)                                                                                                                          |
| Fetch one branch for inspection             | [Fetch the Incoming Revision](references/branching-and-pr.md#fetch-the-incoming-revision)                                                                                                     |
| Integrate a branch or continue a conflict   | [Sync and Resolve Conflicts](references/workflows.md#w7-sync-and-resolve-conflicts)                                                                                                           |
| Inspect history or bisect a regression      | [Investigate History](references/workflows.md#w14-investigate-history)                                                                                                                        |
| Revert a published change or recover work   | [Revert](references/workflows.md#w12-revert) or [Recovery](references/workflows.md#w13-recovery)                                                                                              |

### Publication and Release

| Requested Outcome                          | Start Here                                                                                                                      |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------- |
| Push a branch                              | [Push and Prepare a Pull Request](references/workflows.md#w8-push-and-prepare-a-pull-request), through ref verification         |
| Create or update a PR                      | [Push and Prepare a Pull Request](references/workflows.md#w8-push-and-prepare-a-pull-request), using the verified source branch |
| Draft a PR title and body                  | [Pull Request Template](references/branching-and-pr.md#5-pull-request-template)                                                 |
| Review a PR or address feedback            | [Review or Address Feedback](references/workflows.md#w9-review-or-address-feedback)                                             |
| Merge a PR with separate authorization     | [Merge an Authorized Pull Request](references/workflows.md#w15-merge-an-authorized-pull-request)                                |
| Prepare a hotfix                           | [Hotfix](references/workflows.md#w11-hotfix)                                                                                    |
| Prepare or publish a release               | [Release Flow](references/release.md#6-release-flow)                                                                            |
| Choose a version or write release notes    | [Version Determination](references/release.md#3-version-determination) or [Changelog](references/release.md#4-changelog)        |
| Create, publish, or verify a release tag   | [Tag and Naming](references/release.md#5-tag-and-naming)                                                                        |
| Backport a fix or patch a maintenance line | [Release Maintenance Branch and Patch Release](references/release.md#7-release-maintenance-branch-and-patch-release)            |

### Authority and Cleanup

| Requested Outcome                             | Start Here                                                                                                                                                                                                   |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Check what a command is allowed to do         | [Tiers](references/command-policy.md#1-tiers), [Forbidden Operations](references/command-policy.md#2-forbidden-operations), or [Restricted Operations](references/command-policy.md#3-restricted-operations) |
| Restore or unstage selected content           | [Bounded Local Corrections](references/command-policy.md#4-bounded-local-corrections)                                                                                                                        |
| Report a blocked action                       | [Blocked Actions](references/command-policy.md#5-blocked-actions)                                                                                                                                            |
| Clean up after a merge                        | [Post-Merge Cleanup](references/workflows.md#w10-post-merge-cleanup)                                                                                                                                         |
| Delete a branch or remove or prune a worktree | [Branch Lifecycle](references/branching-and-pr.md#3-branch-lifecycle) or [Worktree Cleanup](references/worktrees.md#cleanup)                                                                                 |

## Outputs

Use the caller's format if supplied. Report the requested outcome, the actions actually taken, the applicable identifiers (branch, commit, ref, tag, PR or release), and the furthest confirmed delivery stage. State which checks ran, what revision or tree they covered, and their results and limitations. If blocked, report the outstanding action, observed state and the prerequisite or permission needed.

## Verification

- Compare relevant diffs, index entries, and refs before and after writes. Verify unrelated content is preserved.
- Bind checks to the contents actually committed or proposed for delivery. Reverify material changes and renew candidate-bound authority if it no longer applies.
- Read back the authorized remote result. Distinguish a confirmed ref update, PR write, queue submission, merge, published tag and release record.
