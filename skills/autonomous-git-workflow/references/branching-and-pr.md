# Branching and Pull Requests

## 1. Branch Naming

Default to `<type>/<kebab-description>` or `<type>/<ticket-id>-<kebab-description>` using the project's commit types. Prefer a descriptive short name; retain the tracker ID's spelling. Release-metadata branches default to `chore/release-<version>`; optional maintenance lines use `release/<MAJOR>.<MINOR>` as described in [Release](release.md).

Validate a literal branch name with `git check-ref-format --branch "<name>"` and check that the returned name equals the supplied name. Git can expand previous-checkout shorthand. Check project naming and ref ownership separately. See [Git Check-Ref-Format](https://git-scm.com/docs/git-check-ref-format).

## 2. Sync Rules

### Fetch the Incoming Revision

Identify the exact remote and branch, such as trunk or the remote counterpart of the topic branch. For an authorized [one-branch fetch](https://git-scm.com/docs/git-fetch#configured-remote-tracking-branches) that leaves tracking refs in place, use `git fetch --no-tags --no-prune --no-recurse-submodules --refmap= <remote> refs/heads/<branch>`. After a successful fetch, verify and record the incoming commit with `git rev-parse --verify "FETCH_HEAD^{commit}"` before another fetch can replace it. For a fetch-only request, report that commit and stop before integration.

### Select the Integration Method

Use an owned checkout with a clean tracked worktree and index for integration. Inspect the starting tip, incoming changes, active operation and effective merge or rebase options. Compare untracked and ignored paths with paths the operation can write, including file and directory collisions.

A divergent merge can overwrite ignored files even with `--no-overwrite-ignore` on some Git versions. If valuable data overlaps or its safety is uncertain, prepare the integration in an authorized isolated worktree on a distinct branch starting at the verified tip. Keep the original checkout and branch in place until the resulting change can be applied safely and within authority.

Check ancestry with `git merge-base --is-ancestor <possible-ancestor> <other-commit>`. Exit 0 confirms ancestry and 1 means the first commit is not an ancestor. Investigate other errors, missing history or no shared base before choosing a path. See [Git Merge Base](https://git-scm.com/docs/git-merge-base).

| Relationship or Condition                                                                                                                  | Action                                                                                                                                                             |
| ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Incoming revision is an ancestor of HEAD                                                                                                   | Report that it is already integrated.                                                                                                                              |
| HEAD is an ancestor of the incoming revision                                                                                               | Fast-forward with `git merge --ff-only --no-autostash --no-overwrite-ignore <incoming-sha>` if authorized.                                                         |
| Diverged topic branch, integrating trunk, and all branch-only commits are agent-authored, confirmed unpublished and authorized for rewrite | Use `git rebase --no-autostash --no-update-refs <incoming-sha>` when consistent with project policy.                                                               |
| Other diverged topic branch                                                                                                                | Under merge authority, use `git merge --no-ff --no-commit --no-autostash --no-overwrite-ignore <incoming-sha>` to verify the combined candidate before any commit. |
| Diverged local trunk                                                                                                                       | Keep it in place and report the divergence.                                                                                                                        |

A missing upstream does not prove unpublished history. If the installed Git lacks an option shown above, confirm equivalent [rebase](https://git-scm.com/docs/git-rebase#Documentation/git-rebase.txt---update-refs) or [merge](https://git-scm.com/docs/git-merge) behavior, including protection from configured autostash and rebase updates to other branches. For a rebase that includes merge commits, check whether flattening that history is within scope.

## 3. Branch Lifecycle

Stages describe eligibility, not automatic execution. Resume an explicitly owned existing branch when appropriate rather than recreating it from trunk.

| Stage             | Preconditions and Action                                                                                                                                                                                                                                                 | Observable Result                                                                       |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| Create / Resume   | Inspect ownership, base, operation state and working changes. For a new branch in the current checkout use `git checkout --no-track --no-overwrite-ignore --no-recurse-submodules -b <name> <base-sha>` or use the [worktree equivalent](worktrees.md#create-or-resume). | Intended branch/worktree at the verified base, with existing changes preserved          |
| Develop           | Execute verified local increments using the caller's commit cadence                                                                                                                                                                                                      | Checked candidate or authorized commits; no implied push                                |
| Publish           | Exact candidate/ref and publication actions authorized; checks current                                                                                                                                                                                                   | Push the explicit branch, then read remote head; create/update only the requested PR    |
| Review            | Inspect actual feedback and candidate                                                                                                                                                                                                                                    | Findings or approved feedback changes, new verification and authorized publication      |
| Merge             | [Exact Authorized Merge](#6-exact-authorized-merge) applies                                                                                                                                                                                                              | Confirmed merge, or explicitly pending/blocked result                                   |
| Cleanup / Abandon | Confirmed merge or exact abandonment disposition, owned resources and authorized cleanup                                                                                                                                                                                 | Only selected safe refs/worktrees removed, or preserved with an explicit pending action |

Before deletion, record the relevant local or remote tip, verify integration or approved abandonment, and check divergent work, retention and pending follow-up. For a local branch, inspect `git worktree list` and keep any checked-out branch. After a squash or rebase merge, use the hosting tool's merge record and inspect the integrated content to account for rewritten commit IDs.

Use [Worktree Cleanup](worktrees.md#cleanup) before removing a checkout. Run `git branch -d -- <name>` from an owned checkout where the topic branch is no longer checked out.

Git's [branch deletion options](https://git-scm.com/docs/git-branch#_options) check merging relative to the upstream, or HEAD when no upstream is set. Use the integration evidence above to decide eligibility. If Git refuses deletion after confirmed squash integration, keep the branch unless [R4](command-policy.md#3-restricted-operations) applies.

For remote deletion, apply [R6](command-policy.md#3-restricted-operations) and the [push endpoint checks](#push-and-read-back-a-ref). Check that each actual remote tip matches the verified merged or abandoned revision. An already absent ref needs no deletion, and a closed PR alone does not establish abandonment.

Coordinate with other writers if the branch can still advance, and defer deletion if its tip cannot be kept stable. For a remote with one verified endpoint, use `git push --no-follow-tags --recurse-submodules=no --delete <remote> refs/heads/<name>`. With multiple endpoints, target only the verified endpoints where the ref still exists.

Verify absence with `git ls-remote --exit-code <verified-endpoint> refs/heads/<name>` on each relevant endpoint. Exit status 2 confirms no matching ref, while a transport or authentication failure leaves the result unknown. After an uncertain deletion, read back each endpoint before retrying.

## 4. Pull Request Rules

### Push and Read Back a Ref

1. Resolve the full candidate object ID and full destination ref. Verify effective push endpoints using `git remote get-url --push --all <remote>` without exposing embedded credentials. Check mirror and other settings that can add effects, including recursive submodule pushes. Proceed only when the effective endpoints and effects are authorized.
2. For a single branch update, use `git push --no-follow-tags --recurse-submodules=no <remote> <candidate-sha>:refs/heads/<name>`. For a tag, use the exact annotated tag object and destination in [Tag and Naming](release.md#5-tag-and-naming). Avoid setting an upstream unless the task calls for that local configuration change.
3. Query the exact ref on every authorized push endpoint with `git ls-remote --exit-code <verified-endpoint> refs/heads/<name>` for a branch. Check the full returned ref name and object ID. A remote nickname can read from a different fetch endpoint. A mismatch or unreachable endpoint leaves that publication unconfirmed and calls for reconciliation before a retry.

See [Git Push](https://git-scm.com/docs/git-push), [Git Remote](https://git-scm.com/docs/git-remote) and [Git Ls-Remote](https://git-scm.com/docs/git-ls-remote).

### Create or Update a Pull Request

1. Verify the project's hosting tool can act on the intended repository with the required permissions. If unavailable, use the [Pull Request Template](#5-pull-request-template) to prepare the requested title and body and report that the write is pending.
2. Verify the source and target repositories and branches, including cross-repository PRs, and confirm the source commit. Look up the matching PR before creating or retrying a write, and reuse it when present.
3. Use the [Pull Request Template](#5-pull-request-template) for the title and body. Check issue-link behavior and keep issues open unless closure is intended and authorized. After local checks, present the exact scope and proposed write if the caller requires it.
4. Perform the authorized create or update and read back the PR identifier, source, target and changed fields. Confirm uncertain outcomes before retrying.

## 5. Pull Request Template

Use the project's title convention and PR template when provided. Otherwise use a specific Conventional Commit title and fill in the body below with the actual change and evidence. Include **Summary** and **Verification** in the default body and omit **Impact and Follow-Up** when it does not apply.

```markdown
## Summary

<what changed, why it matters, and related issue or contract links when useful>

## Verification

<tested revision or tree, checks run and their results, plus any pending checks or gaps>

## Impact and Follow-Up

<applicable compatibility or rollout risks, migration or rollback steps, and follow-up work>
```

Add screenshots or reviewer focus when they clarify the change. Record actual check and review states, and leave unchecked items open.

## 6. Exact Authorized Merge

1. **Confirm authority.** Match the open PR, repository, target branch and source commit to explicit merge approval. Reuse approval while those details hold. Review, passing checks and publication approval do not grant merge authority.
2. **Verify readiness.** Check the project's merge method, protections, dependencies, required reviews and target drift. Reverify material changes and renew affected approval.
   - **Direct merge.** Confirm required checks passed on the final candidate.
   - **Merge queue.** Confirm submission requirements are met and the hosting tool can enqueue the approved commit without enabling unrequested auto-merge. Track checks that run only on the queued integration revision.
3. **Guard the write.** Use a server-side precondition that rejects the action if the approved source commit changes. A prior read leaves a race. If the tool cannot enforce that precondition for the requested action, report the blocker.
4. **Read back the result.** Report queue submission as pending. Confirm completed integration from the merged state, required check results and resulting commit on the target branch, accounting for the merge method. Reconcile uncertain outcomes before retrying. Release and cleanup require separate authority.
