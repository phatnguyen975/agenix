# Structural Conventions

## Define Structural Conventions

Write a convention when contributors need a repeatable decision about a source boundary. State its scope, the expected action, the accountable owner when known, and any allowed exception. Cite the existing authority or state that it is proposed. Use the project's stable identifiers or `CV-xx` for documented boundary conventions and shared-code policies.

Use the project's vocabulary and toolchain idioms. Keep specific module choices in the design, import constraints in the [dependency rules](dependency-rules.md#specify-dependency-rules), and detailed behavior in its owning contract. Link each convention to a [check or review criterion](structural-enforcement.md#select-an-enforcement-mechanism) and state any gap.

For example, a rule for checked-in generated clients can require edits to the contract source and regeneration of the client. The check compares regenerated output with the tracked artifacts. For a naming convention, identify the terms to use and the person or check that reviews new names.

## Choose Conventions That Affect Boundaries

| Area                       | Decision to Record                                                                             |
| -------------------------- | ---------------------------------------------------------------------------------------------- |
| Names and Placement        | How new contributors identify the owner, intended path, and public entry point                 |
| Public Surface Maintenance | Which paths or exports are supported and how changes to their consumer guarantees are reviewed |
| Error Ownership            | Which boundary translates failures and which caller has the context to recover or report them  |
| Dependency Composition     | Where concrete implementations are selected and how initialization is controlled               |
| Configuration              | Who owns settings and how validated configuration reaches the owning code                      |
| Observability              | Which boundary emits useful failure or correlation information and how it passes context       |
| State                      | Who may update shared mutable state, through which operations, and at what lifetime            |
| Assets and Generated Files | Who owns the source of truth, where derived files belong, and how regeneration is checked      |

For naming and placement, give enough detail to distinguish an intended entry point from a private implementation and to recognize when a path is already consumed. Use the toolchain's actual visibility and discovery mechanisms. A local placement rule can delegate to the [repository layout](repository-layout.md#place-files-and-directories) and link to module-specific locations.

For errors and observability, define consumer-facing categories where callers can act differently on them. Translate external failures at the appropriate boundary and assign recovery to the caller that can decide on it. Keep sensitive values out of telemetry using the applicable project policy. Scope these conventions to the interfaces or flows that need consistent handling.

For composition, settings, and state, define explicit owners and initialization points when they matter across modules. Use framework-supported composition where appropriate, and identify settings or mutable operations that must pass through a particular interface. Document import-time effects if consumers depend on initialization order. A library may expose construction options for its callers to wire.

For assets and generated code, identify the authoritative input and its owner, along with the derived locations and when regeneration runs. Keep ordinary contribution changes at the source of truth. Where generated outputs are checked in, define a reproducibility or freshness check if the tooling can support it.
