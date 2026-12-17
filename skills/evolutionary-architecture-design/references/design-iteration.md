# Design Iteration

Use this guide to choose drivers for an iteration, compare candidates, or decide when a consequential choice should be made. The loop draws on the SEI's [Attribute-Driven Design](https://www.sei.cmu.edu/library/attribute-driven-design-method-collection/) method, which uses architectural drivers to select design concepts and refine the system in iterations.

## Identify and Prioritize Drivers

A driver earns architectural attention when it changes a significant decision about structure, interaction, deployment, data, or operation. A change objective can itself be a driver when an existing system must meet a deadline, maintain compatibility, or reduce a specific cost of change.

| Driver               | What to Capture                                                                                              |
| -------------------- | ------------------------------------------------------------------------------------------------------------ |
| Significant Function | Outcome and scenario that shape responsibilities or interactions                                             |
| Quality Requirement  | [Observable scenario](quality-attributes.md#write-a-quality-scenario) and its priority                       |
| Constraint           | Binding limit, its scope and source, and what would establish feasibility                                    |
| Stakeholder Concern  | Distinct concern with architectural implications, such as delivery ownership or an unresolved responsibility |

Reuse the source of each driver and any existing identifier. Resolve overlaps by referencing the owning requirement. Mark a technology preference as open unless the project's evidence establishes a mandate. Ask who can resolve conflicting priorities when the answer affects the architecture.

Prioritize by stakeholder impact, difficulty or uncertainty, timing, and dependencies between drivers. Treat a binding constraint as a feasibility condition. If binding obligations conflict, describe the conflict and seek resolution from their owners. An exception is available only where the obligation permits it and an authorized owner documents it.

## Compare and Refine Candidates

1. **Set the iteration goal.** Select the highest-impact open driver or decision and identify the affected parts of the architecture. Start from the observed baseline for an existing system.
2. **Describe candidates at comparable depth.** Specify relevant responsibilities, dependencies, data authority, and release boundaries. Include the incumbent when retaining it is plausible. If known violations leave a single candidate, identify the constraints behind each exclusion and assess the remaining candidate's consequences.
3. **Evaluate against shared scenarios.** Trace interactions and state changes through each candidate. At affected boundaries, consider faults, recovery, and the impact of a likely change. Compare operational effort, cost, consistency, isolation, and switching cost where they distinguish the candidates.
4. **Record the basis for the direction.** Trace the response to the driver and mark gaps or evidence limits. Label estimates with assumptions and use a targeted experiment when a material claim needs empirical support. Prefer the least complex feasible design with credible coverage of the priority drivers.
5. **Reassess after refinement.** Recheck prior drivers when a decision changes their paths, boundaries, or assumptions. Stop when the scoped decision is supported or a named evidence gap or stakeholder choice blocks further progress.

For example, compare one deployable application with an independently released worker only when an actual requirement such as workload isolation or release independence could justify the additional boundary. Compare both against the same failure path and consistency guarantees.

## Evaluate Architecture-Level Technologies

Identify mandated technologies, current choices to reassess, and open decisions. Trace mandates to constraints and check feasibility. For a current technology, check that its documented and observed behavior still supports the affected drivers. For an open choice, include the incumbent when plausible and compare candidates under the same workload, contracts, and failure conditions.

Verify support status, compatibility, guarantees, and relevant limits against authoritative documentation for the version or tier under consideration. Evaluate licensing, operational effort, team capabilities, cost, and exit path as relevant. A product feature or vendor benchmark may establish a capability or a hypothesis. Establish suitability under the project's conditions with representative evidence when the decision depends on it.

## Time Decisions and Manage Uncertainty

| Situation                                              | Action                                                                                           |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------------ |
| The next decision or commitment depends on this choice | Decide with the evidence available or name the blocker and keep the dependent choice provisional |
| A major uncertainty can be resolved before commitment  | Define an experiment, measurement, or stakeholder decision and explain what it will unlock       |
| A viable interim design buys time or better evidence   | Defer with an owner, a revisit trigger, and a latest safe decision point                         |

Judge reversibility by consumer coordination, contracts, migrated data, recovery, and exit cost. A deferred choice needs an interim design that satisfies current obligations and an observable trigger, such as a workload change or contract deadline. State what the owner should reassess when the trigger fires, and link a fitness function if a check evaluates the trigger. Use the [ADR Guide](adr-guide.md#decide-what-deserves-a-record) if reassessment leads to a significant decision.
