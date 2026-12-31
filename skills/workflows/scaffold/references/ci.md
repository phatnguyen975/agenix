# Verify Application CI

## Inputs and Applicability

Run `scaffold ci` for every project after test approval. Read `docs/project/settings.yaml`, `docs/project/environment.yaml`, `docs/blueprint/test-strategy.md`, `docs/blueprint/conventions/`, existing `.github/workflows/` files and any open scaffold PR, classifying checks into pre-merge, post-merge and local-only scopes.

## Method

### Connect Operations to Jobs

Use [CI/CD Engineering](../../../capabilities/ci-cd-engineering/SKILL.md) to create or update `.github/workflows/ci-application.yml`, preserving `.github/workflows/ci-artifacts.yml` and any unrelated workflows. Map each required static, structural, build, contract, migration, test and browser check to its verified invocation, target runners, disposable services and permissions, applying [Vitest](../../../toolkits/web/vitest/SKILL.md) for Vitest options and [Web Performance](../../../toolkits/web/web-perf/SKILL.md) for performance budgets when applicable.

Trigger on PR lifecycle events (`opened`, `synchronize`, `reopened`, `ready_for_review`), default-branch pushes and `merge_group` when merge queues are enabled, without top-level `paths` filters that suppress required checks. Run jobs inline or invoke scoped reusable workflows (`workflow_call`) with change-based selection across shared inputs and reverse dependencies where justified (falling back to full coverage when uncertain), aggregating all required results into one stable gate (`if: always()`).

Configure PR concurrency cancellation, job timeouts, least-privilege permissions, full-SHA pinned actions, failure cleanup and sanitized diagnostic uploads while keeping developer credentials out of CI. Use title case for workflow, job and gate names and sentence case for step names, update `docs/project/environment.yaml` with exact `ci-jobs` names (and any CI runner permissions, omitting `ci-jobs` for local-only operations) and add optional local hooks only when approved using fast verified checks.

### Prove Failure and Recovery

1. **Prove the sequence locally.** Validate `.github/workflows/ci-application.yml` and `docs/project/environment.yaml`, then run the passing candidate. Introduce one reversible violation for a blocking check, confirm the predicted assertion or rule fails, then restore the candidate cleanly and verify it passes again.
2. **Obtain publication approval.** Present the base revision, both planned commits (failing trial and exact restoration), expected CI outcomes, local evidence and proposed draft PR actions. Obtain explicit approval for both revisions and the full sequence under [candidate publication](../../../../references/git-publication.md#candidate-publication) before publishing either one.
3. **Verify failure detection in CI.** Push the approved failing commit to the scaffold branch and open or reuse its draft PR. Confirm the PR head and base match the tested revision and that the predicted failure reaches the aggregate gate; a missing run, setup error or unrelated failure leaves the trial unproven.
4. **Verify recovery in CI.** Push the approved restoration commit forward to the same draft PR without rewriting published history and inspect the restored tree and checks. If interrupted, reconcile the remote head and run history before continuing, resolving the cause of any unexpected failure before repeating an inconclusive trial.

## Outputs and Checks

Apply [CI/CD verification](../../../capabilities/ci-cd-engineering/SKILL.md#verification) to every new or changed blocking check, recording the event, commit SHA, run URL, job, gate and outcome for both failure and recovery. Inspect branch protection and required check rules separately, reporting policy gaps without changing repository settings.

Keep the PR in draft and confirm that `Artifacts Gate` and every required application job and gate ran and passed on the restored revision, verifying any conditional exclusions against affected scope and rejecting missing, empty or stale results. Present the draft PR, failure-and-recovery CI evidence, updated `docs/project/environment.yaml`, branch-protection findings and limitations for human approval.

## Next Action

Recommend `scaffold instructions` only after the draft PR proves the intended failure and recovery and the human approves the result.
