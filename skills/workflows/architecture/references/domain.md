# Define the Domain Model

## Inputs and Applicability

Run `architecture domain` first for every project. Read the merged `AGENTS.md`, `docs/project/settings.yaml`, `docs/PRD.md`, `docs/features/catalog.yaml` and indexed `docs/features/<feature-id>/feature.yaml` records; if any required input is missing or unmerged, stop and identify the owning setup or product step.

## Method

1. **Find the shared language.** Apply [Domain Modeling](../../../capabilities/domain-modeling/SKILL.md) across all active journeys and feature outcomes, including blocked features. Separate concepts and decisions owned by the repository from inputs supplied by users, consumers or external systems.
2. **Resolve the rules.** Trace each material rule to its PRD or feature source, identifying who owns state changes and what invariants must hold. Use representative cases to expose conflicting meanings, apply [Grilling](../../../capabilities/grilling/SKILL.md) if several consequential business choices remain open and route changes to approved obligations back to `product requirements` (or `product features` if feature scope changes).
3. **Write the model.** Render `docs/blueprint/domain-model.md` with the [domain model template](../../../capabilities/domain-modeling/assets/domain-model-template.md). Keep the model independent of technology choices and include only distinctions that affect observable behavior or ownership.

## Outputs and Checks

Apply [domain model verification](../../../capabilities/domain-modeling/SKILL.md#verification) and walk representative success, rejection and recovery cases through the model. Confirm that participants, decisions, state changes and outcomes agree with the PRD and feature records, then present the draft model and any unresolved business decisions for approval.

## Next Action

After approval, recommend `architecture system` for `backend` or `full-stack` projects and whenever the repository owns system-level boundaries, runtime interactions or deployment. Otherwise recommend `architecture stack`.
