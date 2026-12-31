# Design the System

## Inputs and Applicability

Run `architecture system` after domain approval for `backend` and `full-stack` projects or any repository that owns system-level boundaries, runtime interactions or deployment decisions. When the repository owns only client, library or CLI internals with no system architecture, skip this step and recommend `architecture stack`. Read the approved `docs/blueprint/domain-model.md`, feature boundaries, quality goals and verified external constraints.

## Method

1. **Choose boundaries.** Apply [Evolutionary Architecture Design](../../../capabilities/evolutionary-architecture-design/SKILL.md) to compare options against the same quality goals and operating constraints. Assign component responsibilities, data authority, trust boundaries and architectural fitness functions independently of deployment topology.
2. **Trace interactions.** Walk representative requests, events and failure paths through the proposed runtime and deployment units. Use [API Contract Design](../../../capabilities/api-contract-design/SKILL.md) only to select network or messaging protocols, identifying providers, consumers, pinned external contract revisions and provider assumptions while leaving owned interface definitions to `spec interfaces`.
3. **Record the design.** Render `docs/blueprint/system-design.md` with the [system design template](../../../capabilities/evolutionary-architecture-design/assets/system-design-template.md). Record significant architectural decisions under `docs/blueprint/decisions/` using the [ADR template](../../../capabilities/evolutionary-architecture-design/assets/adr-template.md), preserving accepted records when superseding them.

## Outputs and Checks

Apply [architecture verification](../../../capabilities/evolutionary-architecture-design/SKILL.md#verification), checking interactions, deployment, ownership and failure recovery against the domain model and quality goals. Document what could invalidate the design and how to verify those assumptions, then present `docs/blueprint/system-design.md` and related ADRs together for approval.

## Next Action

Recommend `architecture stack` once system decisions are approved. If a domain conflict surfaces, resolve it in `architecture domain` before revisiting the affected system design.
