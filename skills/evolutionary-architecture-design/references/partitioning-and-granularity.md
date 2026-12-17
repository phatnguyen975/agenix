# Partitioning and Granularity

Use to assign architectural responsibilities and decide what should share a module, data boundary, runtime, or release. Assess each boundary at the level that matters to the driver.

## Assign Responsibilities and Interfaces

Start with related behavior and expected change. Group responsibilities by business capability or coherent technical purpose. Use business vocabulary and invariants to find boundaries and identify where translations are necessary. A bounded context gives a domain model a scope of meaning and can span or share technical units.

For each candidate boundary, identify what it owns, what other elements can access, and which contracts they may depend on. Keep policy and data authority with a clear owner. Check allowed dependency direction and who must coordinate changes to contracts. Team communication and ownership can inform the design. [Conway's original discussion](https://www.melconway.com/Home/Conways_Law.html)

## Assess Coupling and Release Independence

| Coupling | Question                                                                                              |
| -------- | ----------------------------------------------------------------------------------------------------- |
| Static   | Which build, schema, configuration, or platform dependencies require participants to evolve together? |
| Runtime  | What must be available or respond within the same interaction, and what happens when it cannot?       |
| Release  | Can each part release or recover independently under the supported contract and data states?          |

Consider splitting where release cadence, scale, trust, ownership, or fault isolation differs materially. Consider grouping where transaction invariants, frequent coordinated changes, or operational capacity dominate. Assess coupling using the planned change path or actual release evidence.

A synchronous dependency can couple latency and availability during an interaction. An asynchronous link may reduce temporal coupling while preserving schema, operational, or broker dependencies. Inspect actual version and release dependencies before drawing conclusions from shared infrastructure.

For independent-deployability analysis, an **architecture quantum** is a cohesive, independently deployable unit whose required elements are tightly coupled. The lens considers static dependencies and synchronous runtime coupling, including coupling between units during distributed workflows. Use it when it clarifies release and operating boundaries. A C4 container labels a logical application or data store, while a release unit describes what is versioned and deployed together. [Software Architecture: The Hard Parts](https://www.oreilly.com/library/view/software-architecture-the/9781492086888/ch02.html)

## Establish Data Authority and Consistency

Identify the authority for each consequential fact or invariant, the actors allowed to change it, and how other elements read or update it. A shared physical store can host privately owned schemas or tables. A shared mutable schema can force coordination when several elements depend on its representation or write behavior.

For a replicated or derived view, define freshness, reconciliation, and deletion behavior when material. If an invariant crosses distinct write boundaries, specify the guarantee during normal and degraded operation. Evaluate local transactions, orchestration or compensation, or looser consistency according to the scenario, including duplicate and out-of-order observations where applicable. For temporary changes in authority during coexistence, use [Plan Transition States](incremental-change-patterns.md#plan-transition-states).

## Check the Proposed Boundaries

Walk a representative change and failure through the boundaries. Inspect dependency cycles, access to private data or internals, and coordinated release steps. Static dependency counts may identify places to investigate. Evidence about change propagation or release coordination is more direct when the driver concerns independent change.

For example, Catalog and Ordering can have different owners and public interfaces while releasing one application. Conversely, separately packaged services that both write the same tables can require coordinated schema changes. When a boundary needs continuous protection, choose a [fitness function](fitness-functions.md#select-the-method-and-placement) that checks the actual obligation.
