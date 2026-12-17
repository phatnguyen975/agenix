# Incremental Change Patterns

Use when evolving a system whose data, consumers, or operating guarantees must survive the transition. Compare the target and the transition separately. A useful target can be infeasible to reach under the current migration constraints.

## Classify the Change

Identify the consumers, data, release units, and guarantees that must continue across versions. A compatible change lets the supported parties continue without coordinated modification while their guarantees hold. Check mixed revisions, long-lived clients, published contracts, schema and data semantics, and operating expectations where affected.

If a supported consumer must change in lockstep or loses a guarantee, the change is breaking for that consumer. A phased transition may preserve compatibility until the legacy contract is deliberately retired. Where compatibility is infeasible, give the accountable owner the affected parties, practical options, and impact before finalizing the design.

## Select a Transition Pattern

| Change Boundary                                       | Pattern                                                                                                      | What to Design                                                                                                                                        |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Replace exposed behavior by slices                    | [Strangler Fig](https://martinfowler.com/bliki/StranglerFigApplication.html)                                 | Route slices at a stable entry point. Confirm routing ownership, shared state, fallback, and retirement.                                              |
| Replace a deeply used internal supplier               | [Branch by Abstraction](https://martinfowler.com/bliki/BranchByAbstraction.html)                             | Introduce a seam, move callers behind it, coexist, switch, and remove obsolete code or indirection.                                                   |
| Change a published contract across staggered releases | [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html)                                        | Expand while preserving old support, migrate parties and data, then contract with retirement evidence.                                                |
| Separate activation from deployment                   | [Feature Toggle](https://martinfowler.com/articles/feature-toggles.html)                                     | Define the default and failure states, exposure authority, owner, and removal condition. Preserve existing authorization controls.                    |
| Compare outcomes before switching authority           | [Parallel Run](https://www.thoughtworks.com/en-us/radar/techniques/parallel-run-with-reconciliation)         | Isolate duplicate side effects and define tolerances for timing, nondeterminism, and allowed differences. Identify the authoritative path throughout. |
| Bridge incompatible models or meanings                | [Anti-Corruption Layer](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer) | Translate the boundary's semantics. Define mapping failures, ownership, and whether the translation should survive the migration.                     |

Patterns can be combined when they solve different transition problems. Prefer the fewest temporary mechanisms needed to preserve the guarantees and obtain evidence.

## Plan Transition States

1. **Set scope and order.** Identify the current and target elements, driver, dependencies, who moves at each step, and what remains supported. Choose increments that can be verified before proceeding.
2. **Assign state and authority.** Identify the authoritative source and permitted writers in each state. If data must be copied or backfilled, account for changes during the copy and verify completeness, lag, ordering, and reconciliation as relevant. If multiple writers are permitted, define ownership and, where writes can overlap, how to recover from partial writes and resolve conflicts.
3. **Define progression and cutover.** Specify evidence for advancing or pausing, such as contract checks, traffic observations, data reconciliation, or a recovery rehearsal. State who can authorize irreversible or externally consequential steps. Preserve compatibility during the agreed overlap.
4. **Design recovery.** Describe what can be reversed at each step. Treat traffic routing, software versions, and persisted data as distinct recovery problems. If reverting becomes unsafe after writes or conversion, design forward recovery and state what data and guarantees it can restore.
5. **Retire the old path.** Identify evidence that supported consumers migrated, state reconciled, and temporary flags, adapters, permissions, and copies can be removed. If consumers are unknown, document detection limits and obtain a decision on the remaining exposure.

For example, after backfilling a new store, shadow reads can compare results while the old store remains authoritative. Before switching writes, verify that background jobs and other writers have moved or are fenced. Reversing traffic after the switch requires a separate account of how the old path could read or recover newly written data. [Evolutionary Database Design](https://martinfowler.com/articles/evodb.html)
