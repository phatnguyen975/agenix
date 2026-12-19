# Code Organization Strategies

## Choose a Primary Grouping

Choose the structure that makes common changes easy to locate and ownership easy to understand. Consider how code is found and changed, how entry points are discovered, and how language, framework, and build constraints affect placement. Compare the existing or simplest viable grouping against alternatives, and vary the approach by unit where the drivers differ.

| Grouping              | Fits When                                                              | Check Before Choosing                                                  |
| --------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| Capability or Feature | Changes cluster around product responsibilities                        | Shared rules have an owner, and folders have deliberate access paths   |
| Component             | Consumers need an explicit boundary around a cohesive implementation   | The interface hides useful details without turning into a pass-through |
| Technical Layer       | Technical roles guide navigation, or framework roots shape placement   | A routine feature change remains traceable across those locations      |
| Use Case or Operation | Operations evolve at different rates or need different implementations | Repeated invariants and policy still have one authoritative owner      |

The groupings can overlap. A capability can be a component with public exports and contain operation folders. Likewise, a module can use several framework-required locations while owning one responsibility. Show those paths together in the design and identify which interfaces connect them.

## Choose Module-Internal Patterns

Keep a cohesive module simple, and add internal separation where it helps isolate a decision, state transition, I/O integration, or transformation that changes independently. Explain the benefit in the affected module and the cost in extra interfaces, navigation, or coordination. Record how the chosen pattern affects real paths and imports.

| Pattern                       | Use When                                                                                  | Specify                                                                       |
| ----------------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Simple Module                 | The module owns a cohesive responsibility with little need for internal separation        | Supported entry points, when exposed, and private implementation              |
| Layered                       | Separating technical responsibilities helps maintenance or follows framework organization | Responsibilities, allowed access between layers, and static direction         |
| Ports and Adapters            | The application needs independent testing or separation from external technologies        | Purposeful ports, adapter ownership, and composition                          |
| Vertical Slice                | An operation's entry, validation, and coordination usually change together                | Slice entry, shared invariant owner, and permitted cross-slice access         |
| Pipes and Filters             | Transformations can be understood and tested as stages                                    | Stage inputs, outputs, error handling, shared state, and ordering constraints |
| Presentation-State Separation | Complex state or interactions make view code hard to reason about                         | State owner, update path, lifecycle, and view binding                         |

In a layered design, decide whether a caller may bypass intermediate layers and separately specify source dependencies. Inversion can let a concrete adapter import a core-owned abstraction while runtime control flows from core to adapter. Document both relations if contributors need them to understand an extension.

In ports and adapters, incoming adapters invoke purposeful application interactions and outgoing adapters connect the application to external capabilities. A public use-case entry can serve as an incoming port. Introduce an outbound abstraction that represents a real application need when isolation is valuable, and wire concrete implementations at a composition point supported by the project. [Cockburn's Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture)

In a pipeline, use each stage's behavioral preconditions and side effects to establish the order. Verify both before changing how stages are composed.

For stateful interactions, decide where input coordination, state transitions, and presentation belong. Keep them together where changes stay local. Separate them when the parts change independently, have distinct consumers, or need their own verification. Expose the update path and ownership without adding shared state unless the interaction requires it.

## Walk Through a Representative Change

Trace a likely extension through its owning module, the files it affects, the interfaces it uses, and the checks that protect them. Verify that contributors can follow this route from the layout or local instructions, and that the design concentrates changes that belong together.

For example, an Orders module might place a new cancellation operation under `orders/cancel-order/`, with tests beside the operation under the project's test convention. If cancellation needs an external refund, the operation can use an Orders-owned payment port implemented by a provider adapter. Check the cancellation behavior at the module level and exercise the provider interaction at the adapter boundary when it changes. Confirm that the Orders operation depends on the port and that provider-specific code stays with the adapter.
