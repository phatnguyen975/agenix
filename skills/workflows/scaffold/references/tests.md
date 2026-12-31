# Verify the Test Harnesses

## Inputs and Applicability

Run `scaffold tests` for every project after approval of the runtime and any required services. Read `docs/blueprint/test-strategy.md`, `docs/blueprint/codebase-design.md`, `docs/blueprint/conventions/` and `docs/project/environment.yaml`, mapping every approved test level, target, mode and quality threshold to its test locations and public interfaces while reusing checks already written during `runtime` and `services`.

## Method

1. **Configure harnesses and discovery.** Set up each approved test runner, dependencies, selectors, timeouts, coverage or diagnostic reporting and strict non-empty discovery rules (disabling silent skips and pass-on-zero-tests behavior). Exercise real foundation boundaries through each applicable harness (such as config loading, health routes, CLI entry points, public exports, service round-trips or the web shell) rather than trivial stubs, recording checks that await feature behavior as pending coverage.
2. **Control state and doubles.** Place deterministic fixtures, setup, reset and cleanup hooks in the locations defined by `codebase-design.md`, keeping test fixtures separate from reference data and isolating deliberately invalid fixtures. Keep contract-based doubles strictly out of production code, validate their payloads against shared contracts and separate `offline` runs, `isolated` disposable services and real non-production `integrated` checks.
3. **Wire web verification.** For web interfaces, use [React Testing](../../../toolkits/web/react-testing/SKILL.md) for React component or hook harnesses and [Vitest](../../../toolkits/web/vitest/SKILL.md) for Vitest configuration. For browser coverage, replay the running frontend with [Playwright CLI](../../../toolkits/web/playwright-cli/SKILL.md) or an approved alternative (stopping local servers when finished and storing raw browser artifacts under `.agenix/evidence/scaffold-tests/`), applying [Accessibility](../../../toolkits/web/accessibility/SKILL.md) to affected interactions and keeping repeatable checks in the project harness; if the approved browser tool is not yet installed locally, request approval to install it or record browser verification as a pending trial rather than substituting an unapproved tool.

## Outputs and Checks

For each harness, confirm expected cases execute and that empty or missing discovery fails with a non-zero exit status. Introduce one reversible assertion mismatch, observe the intended assertion failure and non-zero exit code (resolving any discovery, dependency or configuration error before repeating), then restore only the trial change and rerun the exact command to confirm recovery.

Run the combined suite from a reset state, confirming counts, exit status, isolation, repeatability, parallel execution where supported and full teardown of services and temporary artifacts. Update `docs/project/environment.yaml` with the verified `test` operations and revalidate it, listing manual judgments and pending feature coverage separately before presenting the harnesses, trial evidence and limitations for human approval.

## Next Action

Recommend `scaffold ci` after approval of the harnesses and their failure and recovery evidence.
