# Commit Convention

Use the project's commit convention from its instructions, lint configuration or established history. The defaults here use the [Conventional Commits 1.0.0 specification](https://www.conventionalcommits.org/en/v1.0.0/#specification). Letter case, imperative wording, line length and the type choices beyond the specification are local style defaults.

## 1. Format

```
<type>[(scope)][!]: <description>

[body]

[footer(s)]
```

Use the body for rationale, behavior changes or details the caller requires. Add applicable references, breaking-change notes and contributor trailers as footers. For the default convention, see [Types](#2-types), [Format Rules](#3-format-rules) and [Examples](#4-examples).

## 2. Types

| Type                                          | Use When                                  | SemVer |
| --------------------------------------------- | ----------------------------------------- | ------ |
| `feat`                                        | A feature is added                        | MINOR  |
| `fix`                                         | A bug is fixed                            | PATCH  |
| `refactor`                                    | Code structure changes, behavior does not | —      |
| `perf`                                        | Performance improves                      | —      |
| `docs`                                        | Documentation only                        | —      |
| `test`                                        | Tests added or changed                    | —      |
| `build`                                       | Build system or dependencies              | —      |
| `ci`                                          | CI configuration                          | —      |
| `style`                                       | Formatting only, no logic change          | —      |
| `chore`                                       | Remaining maintenance                     | —      |
| `revert`                                      | A previous commit is reverted             | —      |
| any type + `!` or a `BREAKING CHANGE:` footer | Backward-incompatible change              | MAJOR  |

These are Conventional Commit defaults, not universal versioning rules. The SemVer column describes stable `1.0.0+` releases; inspect actual consumer impact and project policy, especially for `0.y.z` and pre-releases. Other types have no implicit bump under Conventional Commits. If the project defines a different set of types, use the project's set.

## 3. Format Rules

| Part            | Rule                                                                                                                                                                                                            |
| --------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Type            | Lowercase                                                                                                                                                                                                       |
| Scope           | Optional lowercase noun (kebab-case) naming the affected area; reuse scopes already present in `git log`; omit when unsure                                                                                      |
| Description     | Imperative mood ("add", not "added"/"adds"); lowercase first letter; no trailing period                                                                                                                         |
| Header length   | Target ≤ 50 characters; hard limit 72, including `type(scope):`                                                                                                                                                 |
| Body            | Separated from the header by one blank line; wrapped at 72 columns; explains **what** and **why**, with implementation details only when needed to assess the change                                            |
| Footer          | Separated from the body by one blank line; trailer-like format (`Token: value` or `Token #value`); tokens use `-` instead of spaces, except the standard special tokens `BREAKING CHANGE` and `BREAKING-CHANGE` |
| Breaking change | `!` before the colon and/or a `BREAKING CHANGE: <description>` footer (uppercase)                                                                                                                               |
| Issue reference | `Refs: #123` where supported. Follow the [issue closure rules](branching-and-pr.md#create-or-update-a-pull-request).                                                                                            |
| Language        | English unless the project uses another language                                                                                                                                                                |

For release metadata, use the version literal in [Tag and Naming](release.md#5-tag-and-naming) as the description. For a revert, use the original header as shown below.

## 4. Examples

```
fix(session): reject expired tokens on refresh
```

```
feat(search): add prefix matching to the query parser

Allow queries such as "auth*" so users can find related terms without
typing them in full.

Refs: #214
```

```
refactor!: drop support for the legacy configuration format

BREAKING CHANGE: configuration files in the v1 format are no longer read.
Convert them before upgrading.
```

## 5. Revert Format

```
revert: <header of the reverted commit>

<why the inverse is needed and what it changes>

Refs: <reverted commit ID(s)>
```

Use the relevant original header or shorten it if needed to make the revert easy to identify. Include applicable attribution and other required footers.

## 6. Atomic Commit Rules

- One logical change per commit. Separate unrelated intents; a shared logical change can include implementation, tests and necessary documentation.
- Keep unrelated refactoring, formatting, features, fixes and dependency updates separate. Do not split a tightly coupled change merely because it touches several file types.
- A bug fix and its regression test belong in the same commit.
- Keep each commit independently buildable and testable where practical. Assess size by whether each logical change can be reviewed and verified independently. Apply project limits where defined.

## 7. Staging and Pre-Commit Checks

1. Check commit authority and cadence. Inspect status, staged and unstaged diffs, and any active operation. Apply [Atomic Commit Rules](#6-atomic-commit-rules) and identify excluded changes before touching the index. For an in-progress merge, rebase, cherry-pick, or revert, use [Sync and Resolve Conflicts](workflows.md#w7-sync-and-resolve-conflicts).
2. Choose how the commit will select its contents.
   - **Entire index is in scope.** Stage the exact intended paths or confirm that every match is in scope before broad staging. For selected hunks, review a patch against the current index, run `git apply --cached --check -- "<patch>"`, then `git apply --cached -- "<patch>"`. Read the whole staged diff again before committing. An index-only patch leaves working files as they were.
   - **Some staged paths are out of scope, but the selected paths are wholly in scope.** For paths known to Git, [`git commit --only -m "<header>" -m "<body>" -- <paths>`](https://git-scm.com/docs/git-commit#_options) records their working contents, including unstaged edits or deletions, and leaves other paths staged. Use the same pathspec handling for the diff, `--dry-run` and commit.
     - **With an existing HEAD**, inspect `git diff HEAD -- <paths>`.
     - **Before the first commit**, inspect both `git diff --staged -- <paths>` and `git diff -- <paths>` to account for the empty tree, index and working contents.
   - **Out-of-scope staged entries cannot be excluded by whole path.** A selective patch adds to the current index. It cannot keep existing staged changes out of an ordinary commit. Use an authorized isolated candidate workflow that can preserve the original staged and unstaged contributions through integration, or pause the commit and report the exact overlap. Avoid resetting a mixed index to simplify staging.
3. Inspect the complete candidate diff against its intended parent, or against an empty tree for the first commit. For an index-based first commit, `git diff --staged` shows all staged content even before HEAD exists. Apply [Repository Hygiene](#10-repository-hygiene) to secrets, private environment values, generated output and unintended large files.
4. Run the applicable project checks on contents that represent the candidate. Excluded changes can mask a test failure, so use an isolated candidate when necessary. Report missing or unavailable checks.
5. Check [Identity and Attribution](#9-identity-and-attribution) and run the authorized commit with required hooks and signing. If a hook fails, inspect its effects before fixing or retrying. If a hook changes the candidate, inspect the resulting diff and rerun affected checks before relying on earlier verification.
6. Read back the resulting commit, parent, contents, identity and trailers. Compare excluded index and worktree changes to the starting state before any further action.

## 8. Amend and Fixup

Only within commit/rewrite authority, after checking [Command Policy](command-policy.md#4-bounded-local-corrections):

- **Current HEAD:** confirm it is agent-authored in this session and reliably unpublished. Use the inspection and verification steps in [Staging and Pre-Commit Checks](#7-staging-and-pre-commit-checks) to prepare an index containing only the intended amended contents, and verify the whole result against the original parent. Verify identity, then use `git commit --amend --no-edit` or provide the authorized replacement message. Read back the amended commit and confirm any unrelated changes are intact.
- **Earlier unpublished commit**
  - Confirm a verified base and rewrite authority for the range before creating a fixup for autosquash. Every rewritten commit must be agent-authored in this session and confirmed unpublished.
  - Prepare and verify only the intended staged correction, then use `git commit --fixup=<sha>`. Before `git rebase -i --autosquash --no-autostash --no-update-refs <base>`, confirm a clean tracked checkout. For unattended execution, scope a verified nonblocking sequence editor to that operation.
  - Apply the [Sync Rules](branching-and-pr.md#2-sync-rules) safeguards for rebase and verify the final range and trailers. Treat fixup commits as temporary corrections until the history is verified.
- **Published, other-authored or uncertain:** add a new commit. Missing upstream configuration is not evidence that a commit is unpublished. Never amend/rebase a published commit or use force push to repair it.

If ownership, publication status, the index or the rewrite range is uncertain, use an additive correction within authority rather than guessing.

## 9. Identity and Attribution

For a new commit authored on the human's behalf, use their intended Git identity and add `Co-authored-by: <agent name> <agent email>`. Use the attribution supplied by the agent host or project. Ask for it if it is missing or ambiguous. Include other applicable contributor trailers.

Before committing, inspect `git var GIT_AUTHOR_IDENT` and `git var GIT_COMMITTER_IDENT` in the target worktree. A rebase or cherry-pick normally carries the source commit's author and uses the current committer. Preserve the source attribution on replay and verify the expected roles.

If the identity expected from the local configuration is unclear or mismatched, ask the human to correct it. Keep the configured identity and inspect the resulting author, committer and trailers before publication. The human supplies any personal `Signed-off-by` certification.

## 10. Repository Hygiene

| Item                  | Rule                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `.gitignore`          | Inspect the project's existing ignore policy. Propose a separate `chore:` change only when required by the project and after selecting patterns appropriate to its build output, dependencies, local environment files, keys/certificates, and editor artifacts                                                                                                                                                                                                                             |
| Generated files       | Commit only when the project requires it (for example lockfiles, migrations)                                                                                                                                                                                                                                                                                                                                                                                                                |
| Secrets               | If a secret appears in a proposed diff, stop and do not commit it; tell the user. If it is in an agent-authored commit proven never pushed, correct the local commit only after verifying no pre-existing user-staged state would be changed; remove the secret from versioned changes without deleting a user-owned local file. If publication status is uncertain, ask. If pushed, tell the user to revoke/rotate it and remove it in a follow-up commit; never rewrite published history |
| Large or binary files | Do not commit unless the project's convention allows it                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Identity              | Do not change `user.name`, `user.email`, or the commit author                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Message content       | No secrets, personal machine paths, or pasted long logs                                                                                                                                                                                                                                                                                                                                                                                                                                     |
