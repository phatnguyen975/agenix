# Define Engineering Conventions

## Inputs and Applicability

Run `architecture conventions` after stack approval and completion of every applicable `data` and `ui` step. Confirm that every omitted design matches actual project ownership; if a required design is missing or stale, return to its owning step before defining dependent rules.

## Method

1. **Select applicable concerns.** Review the approved blueprint (`domain-model.md`, `tech-stack.md`, and applicable `system-design.md`, `database-design.md`, `ui-design/README.md` and ADRs) to identify only the concerns the project genuinely needs (such as `code`, `interfaces`, `security`, `data`, `ui`, `testing` and `operations`). Skip concerns that do not apply rather than creating speculative files.
2. **Derive enforceable rules.** Translate approved architectural, stack and quality decisions into concrete, verifiable rules with project-wide defaults and explicit, bounded exceptions where scopes differ, covering only applicable areas:
   - **Code:** language, typing, formatting, linting, naming, configuration, error handling and domain decoupling rules.
   - **Interfaces:** contract ownership, versioning and compatibility, input validation, error envelopes and public export or CLI consistency.
   - **Security:** authentication and authorization boundaries, secret handling, sensitive-data logging exclusions, input or output sanitization and dependency hygiene.
   - **Data** _(when owned)_: forward-only migrations, schema and query safety, transaction boundaries and separation of reference data from test fixtures.
   - **UI** _(when web interface exists)_: apply [Design System](../../../toolkits/web/design-system/SKILL.md) for token and component usage; for React or Next.js stacks, apply [Composition Patterns](../../../toolkits/web/vercel-composition-patterns/SKILL.md) for component APIs and [React Best Practices](../../../toolkits/web/vercel-react-best-practices/SKILL.md) for rendering and data fetching.
   - **Testing:** determinism, fixture and service isolation, contract-mock boundaries versus real integrations and prohibition of silent skips.
   - **Operations:** structured logging and telemetry, correlation context, health or readiness semantics, timeouts, retries and safe failure recovery.
3. **Bind enforcement and write records.** Render one [convention template](../assets/convention-template.md) per applicable concern at `docs/blueprint/conventions/<concern>.convention.md`. Give each rule a stable ID, trace it to its governing decision or ADR and assign an enforcement check and trigger — preferring automated checks (including those planned for `scaffold`), and specifying reviewer role, evidence and pass condition where manual review is required. Link `docs/blueprint/conventions/` in the root `AGENTS.md` documentation map.

## Outputs and Checks

Test every rule against a compliant example and a violation it must catch, confirming that no rule is vague, speculative or contradicted by another concern. Verify that every rule has a realistic enforcement check and trigger (noting checks still planned for `scaffold`), then present the complete convention set for approval.

## Next Action

Recommend `architecture verification` once every applicable convention set is approved with an agreed enforcement method.
