# Assess Data Impact

## Inputs and Applicability

Run `spec <feature-id> data` when the feature reads, writes or otherwise affects data the project owns (including owned client storage), even if the schema may stay unchanged. Require approved behavior, applicable interfaces and any UI decision that determines what must persist. Read `docs/features/<feature-id>/spec.md`, `docs/blueprint/database-design.md`, data and security conventions, `docs/project/environment.yaml` and relevant contracts.

## Method

1. **Establish the integrated baseline.** Use [Data Impact Analysis](../../../capabilities/data-impact-analysis/SKILL.md) to inspect the schema and migration history at the current default-branch revision, distinguishing integrated structures from proposed designs and deployed state. If the resulting schema is unclear, replay existing migrations on an isolated store using [verified operations](../../../../references/verification-and-evidence.md#verification-methods) and tear it down afterward.
2. **Trace impact.** Map scenarios and `AC-*` IDs to data owners, reads, writes, transitions, derived values and consumers. Check where each rule is enforced across the interface, application and store. Assess integrity under concurrent writes, access, retention and partial failures, and compare in-flight changes for overlapping ownership or ordering conflicts.
3. **Design the smallest change.** Explain when existing structures suffice, and apply [Database Design](../../../capabilities/database-design/SKILL.md) for new relational or document structures. Preserve applied migrations through forward changes, route changes to shared persistence policy or ownership to `architecture data` and define compatibility across supported versions, staged rollout order, recovery and irreversible effects.
4. **Plan verification.** Specify representative data (keeping reference data separate from fixtures), checks and pass conditions for clean initialization, applicable upgrades, compatibility, recovery and reversal where safe and required. Assign each proposed change one owner and identify prerequisites for planning, leaving schema and migration implementation to `build implement`.

## Outputs and Checks

Render `docs/features/<feature-id>/data-impact.md` from the [data impact template](../../../capabilities/data-impact-analysis/assets/data-impact-template.md#document-structure). Record the examined baseline revision, evidence, affected consumers and required checks, separating observed baseline results from planned tests.

Apply [data impact verification](../../../capabilities/data-impact-analysis/SKILL.md#verification) and [database design verification](../../../capabilities/database-design/SKILL.md#verification) where applicable. Reconcile conclusions with approved scenarios, contracts and any completed UI work, and reassess affected conclusions if the integrated schema changes.

## Next Action

Recommend `spec <feature-id> ui` if the web prototype still needs approval. Otherwise complete the [final applicable step](../SKILL.md#final-applicable-step).
