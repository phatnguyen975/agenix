# GitHub Actions

## Events and Revisions

Inspect the workflow definition, event filters, and rules for the target branch. Use GitHub's [event reference](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) to distinguish the revisions used for [change selection](selection-and-gates.md#candidate-and-comparison) from the commit actually checked out.

- **Pull requests.** For an open, mergeable pull request, the default checkout on `pull_request` normally tests the synthetic merge commit. Record the base and head SHAs and verify any explicit checkout override.
- **Merge queue.** Include `merge_group` with `checks_requested` when Actions supplies required checks for queued changes. Verify that the checks report against the group SHA.
- **Pushes.** Check the intended branch or tag filters. For branch updates, use the event's before and after SHAs and verify that the comparison history is available.

## Required Checks

Match the ruleset or branch protection requirement to the actual check name, expected source app where configured, event, revision, and run attempt. Keep names unambiguous across workflows. Coordinate changes to required names with the rule owner so protection remains effective throughout the transition.

GitHub can leave a [filtered workflow pending or report a skipped job as successful](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks). Ensure the workflow providing a required check starts on each applicable event. Place conditional selection inside the workflow and enforce the [gate decision](selection-and-gates.md#gate-evaluation) explicitly.

- **Dependencies.** List every job whose result the gate reads in `needs`, including the selection job. The [needs context](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#needs-context) only exposes direct dependencies. Validate selection outputs before accepting skips.
- **Conditions.** For a final gate, use a job condition such as `if: ${{ always() }}` to evaluate upstream failures and skips. Limit this job to bounded result evaluation. Avoid operations that can hang during [cancellation](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions#always).
- **Results.** Check [expression availability](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#context-availability) for each field. Use `cancelled()` in job or step conditions and pass dependency results through `env` when needed. Reject cancellation, missing results, and required failures masked by `continue-on-error`.
- **Matrices.** Match distinct results to the expected variants when each must pass. A single [reusable workflow output](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows#using-outputs-from-a-reusable-workflow) from a matrix cannot prove that every variant ran.
- **Reusable workflows.** Use `workflow_call` when the result belongs in the caller's job graph. Verify inputs, permissions, secret forwarding, and outputs. Correlate independent runs separately with the intended candidate.

## Permissions and Validation

Review [trust boundaries](pipeline-security.md#trust-boundaries) for each event. Check [secret availability](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets) and effective `GITHUB_TOKEN` permissions for external contributions. Keep untrusted code out of privileged `pull_request_target` execution and verify artifacts from other runs before use.

Set explicit job permissions and pin external actions to verified full commit SHAs following GitHub's [secure use guidance](https://docs.github.com/en/actions/reference/security/secure-use). Verify that the intended [environment protections](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) are available and applied. For [OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect), limit `id-token: write` to the requesting job and verify the provider's trust policy.

Validate workflow syntax, expressions, and dependencies with Actions-aware tools. Where authorized, use [controlled failures](pipeline-design.md#enforcement-probes) to verify check reporting and enforcement. Confirm actual trigger delivery, runner access, and protection rules before claiming hosted verification.
