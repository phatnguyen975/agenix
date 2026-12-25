# Baseline Evidence and Reconciliation

## Baseline Evidence

Match each claim to evidence for the relevant revision, environment, and scope. A feature branch or working copy can describe the proposed change. Verify integration separately against the target revision.

| Question                                  | Evidence to Inspect                                                                                                         |
| ----------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| What rules and ownership apply?           | Approved requirements, designs, and decisions with their assumptions and scope.                                             |
| What structure has been integrated?       | The toolchain's maintained schema and migration history at the pinned revision, or a verified snapshot derived from it.     |
| What is deployed or applied?              | Environment-specific release and migration records or authorized observations, with the target and observation time.        |
| What values or structures actually exist? | Observations scoped to the relevant environment and population. State sampling limits and avoid exposing sensitive records. |

When sources disagree, compare their revisions, scope, and the toolchain's rules for deriving the schema. If inspection is inconclusive, request a verified snapshot or the result of replaying the pinned history on an isolated store. Compare the disputed definitions directly before relying on them. A successful replay establishes what the history produces, while a claim about a deployed store requires evidence from that environment.

## Parallel Changes

Compare affected objects, operations, and rules across the baseline, proposed change, and overlapping work. Look for competing definitions, renames, removals, conflicting constraints, or backfills that assume different starting values. A clean merge alone cannot establish that the combined migrations work in the required order.

- Confirm one owning change for each shared prerequisite. Record dependent changes, the required order, and the integrated definition or migration that would satisfy each dependency.
- Determine ordering from the project's toolchain. For example, [Flyway versioned migrations](https://documentation.red-gate.com/flyway/flyway-concepts/migrations/versioned-migrations) use version order, while [Django migrations](https://docs.djangoproject.com/en/5.2/topics/migrations/#dependencies) declare dependencies.
- Identify changes that can proceed independently within the examined scope. When the target advances, recheck affected assumptions, order, and evidence against the new revision.

## Migration Verification

Specify what implementation must demonstrate for the combined changes against the target revision. Cite actual migration paths or revisions when available. For planned work, describe the required outcome without inventing artifact names or results.

- **Clean initialization.** Define the expected structures, constraints, and required reference data after the supported initialization sequence on an empty disposable store.
- **Upgrade.** Specify representative prior states with data, including legacy and boundary values. Require separate evidence for migration order, preserved identities and relationships, transformed values, and behavior through supported read and write paths. Successful initialization alone cannot establish upgrade safety.
- **Failure and recovery.** Identify interruption points, the expected state after failure, and how to verify safe retry or recovery.
