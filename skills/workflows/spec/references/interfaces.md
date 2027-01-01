# Define Public Interfaces

## Inputs and Applicability

Run `spec <feature-id> interfaces` after behavior approval when a scenario defines, changes or consumes a public interface (network, messaging, library export, CLI command or infrastructure interface). Read `docs/features/<feature-id>/spec.md`, the approved protocols, interface and security conventions, `codebase-design.md`, `docs/project/environment.yaml` and existing definitions under `docs/contracts/`. Identify providers, consumers and supported versions, including interfaces the feature consumes unchanged.

## Method

1. **Establish ownership.** Locate each authoritative definition and confirm its owner and path follow project conventions, routing conflicting conventions through a [shared amendment](../../../../references/work-items.md#changes-to-approved-work) before editing affected contracts. Reuse compatible definitions unchanged, and keep externally owned contracts read-only by pinning their revision and recording provider assumptions and unresolved gaps.
2. **Specify network and messaging contracts.** Apply [API Contract Design](../../../capabilities/api-contract-design/SKILL.md) with the matching [OpenAPI](../../../capabilities/api-contract-design/assets/openapi.yaml), [AsyncAPI](../../../capabilities/api-contract-design/assets/asyncapi.yaml), [GraphQL](../../../capabilities/api-contract-design/assets/schema.graphql) or [Protobuf](../../../capabilities/api-contract-design/assets/service.proto) template where applicable. Use YAML for OpenAPI and AsyncAPI, covering access, inputs, outcomes, errors and delivery guarantees required by the scenarios.
3. **Specify exports, commands and infrastructure directly.** Use the ecosystem's native notation for library public symbols, signatures, types and errors. Define CLI arguments, defaults, standard streams, exit codes and side effects, and define infrastructure interface inputs, outputs, defaults and invariants in native notation.
4. **Connect contracts to behavior.** Store owned definitions, entry points, synthetic canonical examples (reusable for contract-based mocks and UI fixtures) and verification procedures under `docs/contracts/`, updating root `AGENTS.md`'s documentation map if `docs/contracts/` is newly created. Link exact definitions from `spec.md` (preserving approved behavior and IDs) and `references` in `feature.yaml`, and map conformance cases to `AC-*` IDs. Add `docs/features/<feature-id>/api-contract.md` only for feature-specific semantics that supplement a shared contract.

## Outputs and Checks

Apply [API contract verification](../../../capabilities/api-contract-design/SKILL.md#verification) to network and messaging contracts and check native exports, commands and infrastructure interfaces against representative consumer calls. Assess compatibility with existing consumers and obtain explicit approval for any breaking change or transition before modifying an approved contract.

Run native format validators where available (reporting unavailable tools and manual checks separately) to check references, schemas and examples independently, including rejection of deliberately invalid fixtures kept separate from canonical examples. Record which runtime conformance checks remain for implementation and keep approval pending for unresolved required checks or provider decisions.

## Next Action

Recommend `spec <feature-id> data` or `spec <feature-id> ui` according to scope and dependencies. If neither remains, complete the [final applicable step](../SKILL.md#final-applicable-step).
