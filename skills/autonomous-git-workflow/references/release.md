# Release

Use for requested release preparation, publication, or backports. Identify the requested stopping point, the project's release contract, and the actions covered by [Command Policy](command-policy.md). Use [Exact Authorized Merge](branching-and-pr.md#6-exact-authorized-merge) for an agent merge.

## 1. Release Components

Follow the project's release contract, including any documented format for generated release records. Keep the version, changelog, tag and any stored version values consistent.

| Component     | Rule                                                                              | Source of Truth         |
| ------------- | --------------------------------------------------------------------------------- | ----------------------- |
| **Version**   | `<MAJOR>.<MINOR>.<PATCH>` per SemVer; bump derived from the changes (section 3)   | Tag                     |
| **Changelog** | An entry for the version, written for consumers and grouped by impact (section 4) | The project's changelog |
| **Tag**       | Annotated tag on the release commit; immutable once published (section 5)         | Git                     |

## 2. Preconditions

Verify the selected remote and target branch, normally trunk or the maintained line for an older patch. Use a clean owned checkout for release preparation. Publication requires current remote evidence, the verified target revision and passing required checks for that revision. Cached evidence can support a provisional assessment when access is unavailable.

Identify the preceding release under the project's tag convention and release-line history. `git describe --tags --abbrev=0 <target-ref>` can suggest a reachable tag. Confirm that it represents the intended release line and cutoff, since the nearest reachable tag may differ from the latest version or publication date. See [Git Describe](https://git-scm.com/docs/git-describe#_search_strategy).

## 3. Version Determination

Use the target and preceding tag identified in [Preconditions](#2-preconditions). Analyze `git log <last-tag>..<target-ref>` for the selected release line, or review the target history for a first release. Assess consumer impact under [Semantic Versioning](https://semver.org/#semantic-versioning-specification-semver) when applicable.

| Change Signal / Impact                                                                                    | Default Handling for Projects Using SemVer and Conventional Commits                                                                                                                                                               |
| --------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Confirmed breaking change (`!` in the header or a breaking-change footer when using Conventional Commits) | MAJOR for stable versions `1.0.0` and later, subject to the project's release policy                                                                                                                                              |
| `feat` with new backward-compatible functionality                                                         | MINOR for stable versions `1.0.0` and later                                                                                                                                                                                       |
| `fix` with a backward-compatible bug fix                                                                  | PATCH for stable versions `1.0.0` and later                                                                                                                                                                                       |
| Other types (`perf`, `security`, `refactor`, `build`, `docs`, etc.)                                       | Conventional Commits assigns no implicit SemVer bump to these types. Inspect the actual change and the project's release policy; classify consumer impact rather than treating the type alone as proof that no release is needed. |

Select the highest applicable impact after inspecting the changes, and use the project's rules for `0.y.z`, prereleases and custom versions. When those rules are missing, propose a version for confirmation.

If the project has no prior tag, use a starting version confirmed by the user. If history does not follow Conventional Commits, inspect the changes and ask the user to confirm the proposed bump unless it is already approved. Resolve material uncertainty about consumer impact before choosing a final version.

## 4. Changelog

| Item             | Rule                                                                                                                                                                                                                                                              |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Format           | Follow the project's existing changelog. If the release scope calls for a changelog and there is no existing format, use `CHANGELOG.md` with newest versions first and the applicable groups `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed` and `Security`. |
| Content          | Identify the release version and date when known, and describe the changes by their impact on consumers.                                                                                                                                                          |
| When to write    | Where the project maintains the changelog by hand: add the entry under `Unreleased` in the same PR as the consumer-facing change. At release time, rename `Unreleased` to the version with its date                                                               |
| Source           | The commit log is only input for drafting missing entries; edit by impact afterwards                                                                                                                                                                              |
| Breaking changes | Include migration instructions and the deprecation window the project planned                                                                                                                                                                                     |

For a separately requested release note, prefer the project's format and use its changelog or verified release changes as the source. Identify the version, user-facing changes, applicable upgrade requirements, and relevant verified tag or artifact links. Keep publication state in the completion report.

## 5. Tag and Naming

Before tag creation, verify the release target and applicable [Preconditions](#2-preconditions). Confirm authorization to create the local tag and apply [R7](command-policy.md#3-restricted-operations) separately before publishing it.

| Item             | Rule                                                                                                                                                                                                                                                                                                                                                                                                    |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Type             | Annotated: `git tag -a -m "Release <version>" <tag> <sha>`. Use the project's required signing method if applicable.                                                                                                                                                                                                                                                                                    |
| Format           | `v<MAJOR>.<MINOR>.<PATCH>` — always three components, even when `PATCH` is 0; follow the project's format if it already uses another                                                                                                                                                                                                                                                                    |
| Target           | The actual commit on the target branch that contains the final release version/changelog after merge (or the corresponding commit on the release branch for a patch release). Resolve the SHA after the PR merge method has completed; verify it is reachable from the target branch and that the release files match the tag. Do not tag the pre-merge PR head or assume the target is the branch tip. |
| Publish          | After [push endpoint checks](branching-and-pr.md#push-and-read-back-a-ref), use `git push --no-follow-tags --recurse-submodules=no <remote> <tag-object-id>:refs/tags/<tag>` for the authorized tag only.                                                                                                                                                                                               |
| Immutability     | A published tag is never moved or deleted                                                                                                                                                                                                                                                                                                                                                               |
| Version in files | If the project derives its version from the tag, edit no file. If it stores the version in files, update every location in the release commit so each value matches the tag                                                                                                                                                                                                                             |

**Naming for release-related objects:** For stable releases, `<version>` is the full `<MAJOR>.<MINOR>.<PATCH>` version without the leading `v`. A release maintenance branch identifies a version line, not a specific release version.

| Object                                            | Format                      | Example                 | Meaning                                                                                                                                       |
| ------------------------------------------------- | --------------------------- | ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Stable version                                    | `<MAJOR>.<MINOR>.<PATCH>`   | `1.4.0`                 | Identifies one specific stable release.                                                                                                       |
| Git tag                                           | `v<version>`                | `v1.4.0`                | Identifies the released commit. A published tag is immutable.                                                                                 |
| Release PR branch (short-lived)                   | `chore/release-<version>`   | `chore/release-1.4.0`   | One branch per release-metadata PR. Targets trunk for a standard release or the corresponding release maintenance branch for a patch release. |
| Release commit and PR title                       | `chore(release): <version>` | `chore(release): 1.4.0` | The release-specific exception documented in `commit-convention.md`.                                                                          |
| Release maintenance branch (long-lived, optional) | `release/<MAJOR>.<MINOR>`   | `release/1.4`           | Maintains the corresponding version line, such as `1.4.x`, across multiple patch releases.                                                    |
| Patch release tag                                 | `v<version>`                | `v1.4.1`                | Identifies a specific patch release on the corresponding release maintenance branch.                                                          |

These are the default naming conventions for stable releases. If the project supports pre-release versions or uses a different versioning convention, follow the project's existing convention consistently across version files, branches, tags, commits, and release PRs.

Before creating a tag, check for an existing local tag, verifying its object with `git rev-parse --verify "refs/tags/<tag>^{tag}"` and its target with `git rev-parse --verify "refs/tags/<tag>^{commit}"`. Inspect the annotation and any required signature. Before publication, compare against any tag already present at the authorized push endpoint. Reuse an exact match and report a conflict without replacing the tag.

After publishing, query both `"refs/tags/<tag>"` and `"refs/tags/<tag>^{}"` with `git ls-remote --exit-code <verified-endpoint> <patterns>`. Compare the full returned ref names and both object IDs with the verified tag object and target commit. Omit `--refs` for this query so Git can show the peeled tag. See [Git Tag](https://git-scm.com/docs/git-tag) and [Git Ls-Remote](https://git-scm.com/docs/git-ls-remote).

## 6. Release Flow

1. Check the [Release Components](#1-release-components) and [Preconditions](#2-preconditions). Use [Version Determination](#3-version-determination) to choose the proposed version and identify consumer-facing changes. Resolve any ambiguity before dependent writes and reuse approval for an unchanged version.
2. If release metadata still needs changes, use an owned `chore/release-<version>` branch based on the verified target. Prepare the required [Changelog](#4-changelog) and stored versions, or follow the project's release automation where it owns those steps. If the intended metadata is already integrated or no change is needed, proceed to target verification.
3. Verify the metadata change and use [Staging and Pre-Commit Checks](commit-convention.md#7-staging-and-pre-commit-checks) for an authorized `chore(release): <version>` commit. Explain scope and reason in the body. Use [Push and Prepare a Pull Request](workflows.md#w8-push-and-prepare-a-pull-request) for authorized publication, and stop at the requested stage for preparation-only work.
4. For a metadata PR, verify integration through the hosting tool before selecting a tag target. If authorized to merge, use [Exact Authorized Merge](branching-and-pr.md#6-exact-authorized-merge).
5. Refresh and resolve the actual resulting target commit, accounting for squash/rebase/merge mapping. Verify reachability from the target branch, content/version/changelog agreement and required checks on the release candidate; do not assume the PR head survived or the current target tip is the right release.
6. Apply [Tag and Naming](#5-tag-and-naming) to verify or create a local tag when authorized.
7. Publish and read back that tag only within [R7 authority](command-policy.md#3-restricted-operations).
8. Follow the project's procedure and authority for releasing artifacts, publishing release records or exposing the release. Use [Changelog](#4-changelog) for notes. Report the version, verified target commit, tag and check results where applicable, then tell the caller which stages were confirmed, including local tag creation, tag publication and release publication.

## 7. Release Maintenance Branch and Patch Release

Check the maintenance-line rules before starting the [Patch-Release Sequence](#patch-release-sequence).

| Item            | Rule                                                                                                                                                                                                                                                                                                                                                                                          |
| --------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| When            | Use only when the project maintains a supported release line or explicitly requires patching an older version while trunk has moved on. Do not create a release maintenance branch automatically for every release.                                                                                                                                                                           |
| Create          | `release/<MAJOR>.<MINOR>` from the exact released tag or commit (for example, `release/1.4` from `v1.4.0`). A human creates and pushes the maintenance branch; the agent prepares the commands.                                                                                                                                                                                               |
| Fix source      | Implement and test the fix on a normal `fix/<description>` branch from trunk, then merge it into trunk through a PR. After that, create a distinct, unused backport branch such as `fix/<description>-release-<MAJOR>.<MINOR>` from the release maintenance branch, run `git cherry-pick -x <sha>` for the verified trunk fix commit, and open a PR targeting the release maintenance branch. |
| Merge direction | Trunk → release branch by cherry-pick only. A release branch is never merged back into trunk                                                                                                                                                                                                                                                                                                  |
| Direct commits  | No direct commits or pushes to shared trunk/release branches. Prepare the backport and release-metadata commits on short-lived branches and merge them by PR                                                                                                                                                                                                                                  |
| Tag             | After the backport PR and the release-metadata PR have both been merged, create the next patch tag (for example `v1.4.1`) on the verified post-merge commit, per section 5                                                                                                                                                                                                                    |
| Changelog       | Update the patch entry to the released version on the release branch. Reflect the released patch on trunk through a separate PR/new commit according to project policy, never by reverse-cherry-picking the release branch                                                                                                                                                                    |
| Lifecycle       | A human deletes the branch when releases are no longer made from it                                                                                                                                                                                                                                                                                                                           |

### Patch-Release Sequence

1. Prepare the fix on trunk through the normal topic/PR flow and verify its resulting integrated trunk commit. Agent merge requires exact authority; otherwise wait for confirmed human integration.
2. Create a distinct backport branch from `release/<MAJOR>.<MINOR>`. Inspect the integrated fix before [`git cherry-pick -x <sha>`](https://git-scm.com/docs/git-cherry-pick#_options). A squash commit may include unrelated work, and a merge commit needs a verified mainline parent number for `-m <parent-number>`. Select only the intended fix and dependencies and confirm commit authority before running the command.
3. Verify source attribution in the final commit message, and include it in the approved message if a conflict prevents Git from adding it. Verify the result on the older line before [publication](workflows.md#w8-push-and-prepare-a-pull-request).
4. After the backport PR is confirmed merged, fetch and confirm the fix is present on the release branch.
5. Create `chore/release-<version>` from the updated release branch. Update the release branch's changelog entry and any version-storing files, verify and commit `chore(release): <version>` with a meaningful body, then push and open a second PR targeting the release branch when those actions are authorized.
6. After the release-metadata PR is confirmed merged, fetch and verify the actual post-merge release-branch commit contains the fix, version, and changelog. When R7 authority covers it, create the annotated tag on that SHA and push exactly that tag ref. Never tag the pre-merge PR head.
7. When in the requested scope, reflect the patch release in trunk through a separate PR/new commit following the project's changelog/version policy. Do not reverse-cherry-pick the release branch into trunk.
