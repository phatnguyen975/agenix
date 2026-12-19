# Dependency Rules

## Define the Dependency Model

Choose the relation the rule constrains, such as source references, declared build dependencies, or runtime interactions. State what nodes and arrows mean in each view. For source or build edges, `A → B` means that `A` depends on `B`.

| Dimension  | What to Define                                                                                                |
| ---------- | ------------------------------------------------------------------------------------------------------------- |
| Nodes      | Modules, targets, or release units and the mapping from source artifacts to each                              |
| Edges      | Imports, type references, declared build edges, or another named relation                                     |
| Reach      | Direct edges or paths through transitive dependencies                                                         |
| Coverage   | Included production and test sources, generated artifacts, dynamic references, and other material limitations |
| Visibility | Intended interfaces, internal access, and explicitly allowed exceptions                                       |

Keep observed edges and allowed edges identifiable. An allowed edge need not exist. Use separate views when graph types or intended and observed states would otherwise be confused. Report unmapped code or unavailable edges that limit the conclusion.

## Specify Dependency Rules

Use the [dependency model](#define-the-dependency-model) to define which consumers may access which interface and who can approve exceptions. Prefer intentional public access for cross-module use and state restrictions that matter to the project. Identify documented dependency rules using the project's stable identifiers or `DR-xx` and link them to applicable [enforcement](structural-enforcement.md#select-an-enforcement-mechanism). Record each rule once with its scope, using a binding module allowlist as the authoritative representation where it suffices.

Make exceptions precise enough to verify. Record the affected rule, proposed or approved scope, reason, owner, decision authority, and revisit or expiry condition. An approved exception changes what the rule permits. A [baseline of existing violations](structural-enforcement.md#manage-existing-violations) records debt for a check to track.

## Resolve Static Cycles

Map dependencies at the architectural level before checking cycles. Two modules can depend on each other through different source files even if no file-level import path returns to its starting file. Use strongly connected components to locate groups of mutually dependent modules when the graph warrants it. Trace representative edges to the source or manifests that establish them.

Locate the responsibility that creates the cycle. Consider moving it to its owner, extracting a genuinely shared abstraction, inverting one edge with a consumer-owned port, coordinating from a third module, or merging responsibilities that should change together. Verify the resulting edges using the same graph definition.

For example, suppose Orders imports Notifications to send a receipt, and Notifications imports Orders persistence to get receipt data. If sending belongs to the application flow, move coordination to a module that imports both public interfaces and passes receipt data through the Notifications interface. Verify that the coordinator imports both public interfaces and that Orders and Notifications now have no static edges to each other or to the coordinator. If one participant still imports a public event type from the other, count that edge when the graph includes type references and verify that the reverse edge is gone.

## Assign Ownership for Shared Code

Share code when a coherent responsibility or invariant needs one owner and the benefits justify coordination between consumers. Keep code local when its apparent duplication represents decisions that can evolve independently. Within one release unit, a module-level interface can suffice. Across independent releases, choose a supported artifact or contract path.

For a shared package, identify purpose, permitted content, owner, consumers, public access, dependency direction, and verification. Include release or compatibility policy where consumers can move independently. Define cross-unit contract ownership even when the interaction uses a protocol and needs no shared source package.

## Protect Consumer Compatibility

Identify the supported consumers and the behaviors, types, symbols, paths, or artifacts they rely on. For an independently evolving contract, record the owner, source of truth, published or discovery path, compatibility period or policy, and who verifies each supported combination. Coordinate release changes according to whether consumers can move together.

Use the project's actual release policy. For public packages that adopt SemVer, follow its declared public API, version increments, and immutable release rules. Treat `0.y.z` according to the specification and any stronger project promises. Evaluate protocol compatibility against the supported versions and directions of communication. [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html#semantic-versioning-specification-semver)

Select evidence that reflects how consumers use the boundary. A library may need public-interface checks and downstream builds. A consumer-driven protocol contract needs verification by the relevant provider as well as the consumer-side assertions. Report the interactions and versions covered. [Pact Provider Verification](https://docs.pact.io/getting_started/how_pact_works#provider-verification)

When support must overlap across releases, describe the coexistence and removal criteria in [Plan the Transition](review-and-restructuring.md#plan-the-transition). If relevant consumers cannot be inventoried, establish the supported set or leave consumer-impacting decisions provisional.
