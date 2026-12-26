# Worktrees

A linked worktree provides another working directory and index in the same repository. Use it for parallel work, isolated reviews, bisect or an experiment that must not touch an existing checkout. A dirty tree alone does not require creating one if the task can safely proceed in its explicitly handed-over scope.

## Ownership and Shared State

Coordinate one active writer for each working directory and index, and keep Git's safeguard against checking out a branch twice in place. Each linked worktree has its own HEAD, index and files, while objects, ordinary branch and tag refs, remotes, common configuration and stashes are [shared](https://git-scm.com/docs/git-worktree#_details). Coordinate shared ref writes and check worktree-specific configuration when it affects the task.

An existing worktree can be handed over by the human with a defined task and write scope. Record its identity, branch and existing changes. Read-only review can inspect an available checkout without taking write ownership. Editing permission does not imply removal, abandoning its branch or changing unrelated content.

## Create or Resume

1. Inspect `git worktree list --porcelain`, ownership and the intended base. Resume the matching authorized checkout if one exists; avoid duplicate branches/worktrees.
2. Use an authorized, unused path outside the main checkout or in a project-designated ignored directory. For a new branch use `git worktree add --no-track -b <name> -- "<path>" <base-sha>` after [validating its name](branching-and-pr.md#1-branch-naming). For an existing branch verify it is owned and available, then use `git worktree add --no-guess-remote -- "<path>" <local-branch>`. For an isolated read, test, or bisect at a known revision, use `git worktree add --detach -- "<path>" <sha>` when checkout creation is in scope.
3. Verify list output, `git -C "<path>" branch --show-current` and `git -C "<path>" rev-parse HEAD`. An empty branch name means the checkout is detached. Run the selected procedure there and prepare only the environment it needs using authorized inputs. Local files and secrets from another checkout do not transfer with the branch.
4. If maintenance requires protecting an intermittently available worktree, use `git worktree lock --reason "<reason>" -- "<path>"` within authority. The lock guards against pruning, moving and removal. Coordinate editing separately.

## Cleanup

Before removing a worktree, verify its registered path, checkout type, tip, active operations, ownership and removal authority. Check `git -C "<path>" status --short --untracked-files=all --ignored` and inspect any listed ignored directory or submodule with local data. Preserve valuable content. If branch deletion is also requested, check it separately under [Branch Lifecycle](branching-and-pr.md#3-branch-lifecycle).

Normal `git worktree remove -- "<path>"` can delete ignored contents. The main worktree cannot be removed this way. If normal removal refuses, recheck the cause. Forced removal requires [R9](command-policy.md#3-restricted-operations).

Check both `git worktree list --porcelain` and the filesystem path to confirm removal. If removal fails, inspect the registration and remaining files before retrying. Pruning is a repository-wide metadata operation. Use `git worktree prune -n -v` to preview entries under the intended expiry and apply [R10](command-policy.md#3-restricted-operations) before pruning.
