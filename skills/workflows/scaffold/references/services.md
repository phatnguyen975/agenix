# Provision Disposable Services

## Inputs and Applicability

Run `scaffold services` after runtime approval when startup or verification requires disposable dependencies; skip this step and recommend `scaffold tests` when none are required. Read the deferred runtime checks, `docs/blueprint/codebase-design.md`, `docs/blueprint/tech-stack.md`, `docs/blueprint/test-strategy.md` and applicable `system-design.md`, `database-design.md` and `conventions/` records to determine required services, pinned versions or images, initial state and safe teardown boundaries.

## Method

1. **Isolate and pin each service.** Pin approved container images (by tag or digest) or local service versions from `tech-stack.md` and place service definitions, migrations and reference data under the locations defined in `codebase-design.md`. Give each run distinct resource identities, ephemeral storage, ports and connection settings so parallel runs and worktrees never collide, updating `.env.example` with safe placeholders only. Verify target ownership and permissions before provisioning, migrating, resetting or removing anything, and stop if isolation is uncertain.
2. **Implement the lifecycle.** Build portable, repeatable `start`, `cleanup` and explicit `ready` (unless verified by `start`) operations using project tooling so related commands target the same isolated instance and wait for readiness through a real interface with a timeout. Add `init`, `migrate` and `reset` operations where applicable, keeping shared reference data strictly separate from test fixtures.
3. **Limit shared data changes.** Inspect the actual schema and migration history first, preserve applied migrations and add only forward changes required for startup, verification or parallel work. Exercise clean initialization and applicable upgrades with representative data, verifying failure recovery and any required safe reversal while leaving feature migrations to `build implement`.
4. **Exercise dependent entry points.** Run every deferred startup and web shell check from [Runtime](runtime.md#outputs-and-checks) against ready services (storing any browser evidence under `.agenix/evidence/scaffold-services/` and stopping local servers afterward). Verify observable failure behavior when a required dependency is unavailable and clean recovery once restored.

## Outputs and Checks

Verify concurrent-run isolation so parallel instances cannot affect each other's data, ports or endpoints, and for stateful services modify disposable state, run `reset` and confirm the expected baseline returns. Exercise `cleanup` after both success and partial failure, confirming only the current run's resources were removed before repeating from a fresh start; report any leftover resources and reconcile actual state before retrying.

Confirm [test-first evidence](../../../capabilities/tdd/SKILL.md#verification) for executable service, migration or startup behavior, update `docs/project/environment.yaml` with the verified `services`, `service`/`migration`/`start` operations and governing `permissions`, and revalidate it. Present the candidate, lifecycle evidence and limitations for human approval.

## Next Action

Recommend `scaffold tests` after the required service lifecycles and dependent startup checks pass and the human approves the result.
