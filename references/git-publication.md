# Git Publication

Coordinate branches, atomic commits, pull requests, merges and post-merge recovery under [Autonomous Git Workflow](../skills/capabilities/autonomous-git-workflow/SKILL.md#routing), preserving unrelated changes, the index and published history.

## Branches and Pull Requests

Verify the repository root, remote, branch and worktree ownership before writing. Refresh the default branch and create or switch to the matching owned branch before making changes, never editing or committing directly on the default branch. Reuse the matching owned branch and PR on continuation, and use separate branches and worktrees for parallel tickets:

| Scope                                | Branch and PR Unit                                                                                             |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------- |
| `setup configure` through `scaffold` | One short-lived branch and PR per shared phase                                                                 |
| `spec` and `plan`                    | One branch and PR per phase and feature                                                                        |
| `build`, `review` and `ship`         | One ticket branch across task planning, implementation, review and fixes; open the implementation PR in `ship` |
| Shared amendment                     | Update the owning open PR, or publish a scoped amendment branch and PR against the merged baseline             |
| `guide` and `setup join`             | No publication                                                                                                 |

- **Publication cadence and drafts.** Keep intermediate outputs of shared phases local by default. With explicit approval, open a draft PR early for collaboration, handoff or CI verification and continue on that PR until the phase completes; for ticket work, publish the task plan, implementation and review evidence as each receives approval.
- **Implementation PR readiness.** Before opening or resuming an implementation PR, verify acceptance coverage, completed dependencies, current review approval and passing local and manual checks. Include whole-feature acceptance when shipping the final ticket and list remaining CI jobs by the stage where they can run.
- **PR format and issue links.** Follow the project's PR format or the [Pull Request Template](../skills/capabilities/autonomous-git-workflow/references/branching-and-pr.md#5-pull-request-template). Use non-closing issue references in commits and PR bodies and confirm that links or tracker automation will not close remote issues before delivery verification.

## Candidate Publication

1. **Prepare for approval.** Run required local checks, inspect the full diff including new files, exclude unrelated edits and secrets and present the base, candidate, [verification results](verification-and-evidence.md#evidence-and-decisions), proposed commits and intended PR and tracker writes for [explicit approval](workflow-control.md#prerequisites-and-authority).
2. **Commit atomically.** If Git records need tracker keys or URLs, [publish and verify those items](work-items.md#remote-publication) first, insert the returned mappings and revalidate only the updated records before committing; content approval carries over only for such mechanical updates. Create the agreed commits in order under the project's commit format or [Commit Format](../skills/capabilities/autonomous-git-workflow/references/commit-convention.md#1-format), grouping each logical change with its tests and stating the purpose, ticket ID and relevant task IDs in every implementation commit.
3. **Push and verify.** Confirm that the combined diff matches the approved candidate, push once to the owned branch, verify the remote reference, then apply and read back remaining authorized PR and tracker writes. Any material change to behavior, scope, contracts, verification commitments or inputs requires renewed approval before publishing.

If publication fails or its outcome is uncertain, follow [recovery](workflow-control.md#interruption-and-completion) before retrying, reusing confirmed commits and the existing PR. Route new pre-merge findings back to `review`, publish approved fixes on the same ticket branch and resume `ship` on the existing PR.

## Merge and Delivery

Route every default-branch change through a protected PR. A person may merge directly or explicitly authorize the agent to merge a specific PR at an exact head SHA, including for auto-merge, enforcing the [server-side head precondition](../skills/capabilities/autonomous-git-workflow/references/branching-and-pr.md#6-exact-authorized-merge) and renewing merge authority whenever the head changes.

- **Last-ticket selection.** Identify which ticket finishes the feature from the current plan, verified deliveries, open PRs and merge queue, holding the final merge if any prior merged ticket still lacks verified completion. Reserve one ticket for [whole-feature acceptance](verification-and-evidence.md#completion-criteria) when multiple tickets could finish it, and propose feature `done` in that PR once local checks and human acceptance pass; if merge order changes which ticket finishes the feature, remove any earlier `done` proposal and repeat acceptance.
- **Last-ticket cancellation.** When canceling the last open ticket leaves the approved outcome covered by verified deliveries, use the planning PR recording that cancellation for whole-feature acceptance and proposed feature `done`.
- **Pre-merge readiness and integration.** Confirm the authorized head, current base, completed dependencies, valid platform reviews and passing required pre-merge jobs; chat approval cannot satisfy a required platform review. Follow the project's configured merge commit, squash or rebase method and merge queue policy. Queue submission leaves delivery pending; if the integrated tree changes, rerun affected checks and renew approvals.
- **Post-merge verification and cleanup.** After merge, refresh Git objects and link the PR, reviewed head and tested integration to the default-branch commit. After squash or rebase, use the PR head for task evidence, verify the integrated tree and revalidate affected behavior if it differs from the tested result. Confirm required post-merge jobs before declaring verified completion, then clean up authorized obsolete branches via [Branch Lifecycle](../skills/capabilities/autonomous-git-workflow/references/branching-and-pr.md#3-branch-lifecycle).
- **Post-merge repair.** Preserve any post-merge defect against its original revision and use `plan <feature-id>` to approve a linked repair ticket against the merged baseline without making the repair depend on the original ticket's closure. When only the repair blocks closure, count the pair as one delivery for last-ticket selection; after the repair merges, rerun failed checks and affected acceptance, resume `ship` for the original ticket and reconcile both PRs and tracker records.
- **Isolation and production exposure.** Verify that every merge keeps unfinished behavior isolated. After verified feature completion, obtain separate explicit authority for any configured release, deployment, activation or infrastructure operation against the exact target and revision, recording the outcome separately and inspecting actual effects before any retry.
