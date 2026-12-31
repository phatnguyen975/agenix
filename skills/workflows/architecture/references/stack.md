# Select the Technology Stack

## Inputs and Applicability

Run `architecture stack` for every project after approval of `docs/blueprint/domain-model.md` and any applicable `docs/blueprint/system-design.md` (required for `backend`, `full-stack` or repositories owning system-level boundaries). Read supported targets, integration constraints, quality goals and verification needs before selecting tools.

## Method

1. **Settle client architecture.** For web clients, define runtime and rendering, routing, state ownership, client storage, security boundaries and external integrations first (completing the full client design here for frontend-only projects where `system` was skipped). Respect external provider contracts and record their revisions and assumptions.
2. **Select compatible tools.** Derive the smallest coherent set of languages, runtimes, frameworks, build or packaging tools, service engines and verification tools covering the approved design. Verify version compatibility, support windows and target availability against current primary sources, distinguishing verified facts from assumptions awaiting a trial in `scaffold`.
3. **Resolve trade-offs.** Use [Evolutionary Architecture Design](../../../capabilities/evolutionary-architecture-design/SKILL.md) for consequential alternatives and record major choices as ADRs under `docs/blueprint/decisions/` with the [ADR template](../../../capabilities/evolutionary-architecture-design/assets/adr-template.md). After selecting React or Next.js, apply [React Best Practices](../../../toolkits/web/vercel-react-best-practices/SKILL.md) to rendering and data-fetching decisions.
4. **Write the selection.** Render `docs/blueprint/tech-stack.md` with the [technology stack template](../assets/tech-stack-template.md), omitting inapplicable sections such as client architecture or runtime hosting. Leave installation, lockfiles and executable setup commands to `scaffold`.

## Outputs and Checks

Verify every chosen version combination against documented support across target platforms, CI and test tooling, resolving uncertainties that could invalidate a choice before seeking approval. Clearly separate verified support from installation and runtime trials deferred to `scaffold`, then present `docs/blueprint/tech-stack.md` and any ADRs for approval.

## Next Action

Recommend `architecture data` when the repository owns persistent storage and `architecture ui` when it owns a web interface, stating any dependency that determines their order. If neither applies, recommend `architecture conventions`.
