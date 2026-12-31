# Finalize Contributor Instructions

## Inputs and Applicability

Run `scaffold instructions` as the final step of `scaffold` after approval of the draft PR trial. Recheck the restored PR head, current default-branch base, approved `codebase-design.md`, `docs/project/environment.yaml`, CI run results and existing team guidance, resolving any discrepancy that affects the evidence before relying on it.

## Method

### Finalize the Verified Environment

Audit and complete `docs/project/environment.yaml` against the [environment template](../assets/environment.yaml) and the full scaffold so every proven operation, service lifecycle, fixture path, scope and governing permission from `runtime`, `services`, `tests` and `ci` is accurately recorded. Confirm `enforcement` (`enforced` versus `documented`) reflects actual technical guards, `ci-jobs` matches the verified CI run names (omitted for local-only operations), inapplicable fields are omitted and no secrets or machine-specific paths remain.

### Route Contributor Guidance

Update the root [project instructions](../../../../references/project-content.md#instructions-and-settings) (`Documentation Map`, `Scope Instructions`, `Verification and Quality` and `Tools and Environment`) with `docs/project/environment.yaml`, prerequisites, verified operation IDs in execution order and safeguards. Keep the `Scope Instructions` section of root `AGENTS.md` as the sole routing index (omitting it when no child scopes exist) and verify the thin `@AGENTS.md` import in `CLAUDE.md`.

Render one `README.md` per selected module or release unit below the root using the [scope instructions template](../assets/scope-instructions-template.md), preserving existing team guidance outside managed sections. Trace a representative change through the root index and every ancestor scope, verifying for the active host and configured instruction adapters (such as `AGENTS.md` and `CLAUDE.md`) which instructions load automatically versus by link (reporting unavailable host runtime checks separately from file and link inspection).

### Reproduce the Candidate

Create a clean isolated checkout of the restored PR head, apply only the intended final changes (including new files) and confirm the resulting tree matches the candidate without inherited build outputs, private settings or local caches.

Run the documented setup, service lifecycle, build, static checks, startup and tests in dependency order using the recorded `cwd`, `env` and `argv` without shell evaluation. Verify outputs, exit status, readiness, clean `git status` (no untracked build or temp artifacts) and full teardown of disposable resources, then remove the temporary checkout; resolve any discrepancy at its owning step and repeat affected checks from a clean state.

## Outputs and Checks

1. **Validate the complete scaffold.** Compare the actual layout, packaging, test coverage, permissions, CI jobs and instructions against the approved blueprint and inspect the full diff for unintended edits, leftover files or secret exposure. Run [`validate-artifacts.py`](../../../../references/project-content.md#artifact-validation) with `--phase scaffold` and the current default-branch SHA as `--baseline` (validating `docs/project/environment.yaml` and project records), plus `--record` separately for root `AGENTS.md` and each changed scope `README.md` or blueprint Markdown file.
2. **Present for approval.** Present the combined diff, `docs/project/environment.yaml`, clean-checkout reproduction results, host instruction checks, limitations and proposed [publication actions](../../../../references/git-publication.md#candidate-publication). Obtain approval for the exact candidate and actions before publishing the final updates, recording [decision evidence](../../../../references/verification-and-evidence.md#evidence-and-decisions) on the PR and marking the draft PR ready for review.
3. **Verify integration.** Confirm `Artifacts Gate` and all required application checks pass on the final PR head and any merge group. Merge under [merge and delivery](../../../../references/git-publication.md#merge-and-delivery) with separate authorization for the exact PR head SHA before an agent merge, then verify the integrated files and required post-merge checks on the default branch.

## Next Action

After verified integration, recommend `spec <feature-id> behavior` for a feature whose [dependencies](../../../../references/work-items.md#dependency-evaluation) are verified complete. If integration fails, preserve the evidence and return to the earliest affected scaffold step for a scoped amendment.
