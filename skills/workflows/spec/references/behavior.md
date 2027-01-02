# Specify Feature Behavior

## Inputs and Applicability

Run `spec <feature-id> behavior` first for every feature. Read `docs/project/settings.yaml`, `docs/features/<feature-id>/feature.yaml`, cited PRD requirements, journeys, quality goals, exclusions, applicable blueprint decisions, conventions and affected scope instructions. Check `codebase-design.md`, `test-strategy.md`, `docs/project/environment.yaml` and any prerequisite feature specs for participating release units, handoffs and integration boundaries.

## Method

1. **Define observable behavior.** Apply [Spec Writing](../../../capabilities/spec-writing/SKILL.md) to specify actors, preconditions, main flows, business rules, state transitions and observable outcomes, covering relevant alternatives, permission denials, failures, concurrency and recovery. Resolve open feature behavior choices with the human rather than guessing, leaving contract payloads to `interfaces`, storage details to `data` and UI presentation to `ui`.
2. **Resolve domain and scope conflicts.** Use [Domain Modeling](../../../capabilities/domain-modeling/SKILL.md) when business rules or terms conflict. Route changes to shared domain meaning, architecture or product scope back to their owning workflow and pause only affected decisions until the amendment merges.
3. **Define acceptance and integrations.** Assign stable IDs (`AC-*`, plus explicit integration check IDs when tracked separately) to every measurable acceptance criterion and required real integration check that `plan` must cover. Allocate applicable quality goals to affected paths with thresholds, conditions and assessment methods, distinguishing required real integrations from interactions where contract-based mocks suffice during ticket development.
4. **Set the exposure boundary.** Specify how unfinished behavior stays inaccessible as individual tickets merge and how that isolation is verified. Identify whether exposing the completed feature requires a separate release, deployment or activation decision matching any configured `release-operations` in `docs/project/settings.yaml`.
5. **Write the specification.** Render `docs/features/<feature-id>/spec.md` from the [spec template](../../../capabilities/spec-writing/assets/spec-template.md#document-structure), including the integration boundaries and exposure boundary alongside the template sections. Link every authoritative source at its owning path or revision.

## Outputs and Checks

Apply [spec verification](../../../capabilities/spec-writing/SKILL.md#verification), tracing requirements, journeys, quality goals, business rules and criteria in both directions. Confirm that participating release units agree on outcomes and that excluded work stays outside the feature.

Present `docs/features/<feature-id>/spec.md` together with the proposed `feature.yaml` updates. On first approval, populate `acceptance` with the exact criterion and required integration check IDs from `spec.md`, add `spec.md` to `references` and set `status` to `in-progress` under the [feature lifecycle](../../../../references/work-items.md#lifecycle-and-live-status), then revalidate both files with `--record`. Preserve approved IDs and lifecycle progress on revisions.

## Next Action

State which remaining steps (`interfaces`, `data`, `ui`) apply to this feature's scope and recommend `spec <feature-id> interfaces` when applicable, or `spec <feature-id> data` / `spec <feature-id> ui` according to dependencies. If `behavior` is the only applicable step, complete the [final applicable step](../SKILL.md#final-applicable-step).
