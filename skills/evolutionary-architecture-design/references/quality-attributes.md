# Quality Attributes

Use quality scenarios to turn a stakeholder concern into something a design can address and a team can evaluate. The [ISO/IEC 25010:2023 product quality model](https://www.iso.org/standard/78176.html) offers a vocabulary when consistent classification is useful. Keep the project's language for concerns such as observability, operational cost, or compliance, and give each concern a concrete meaning for the affected boundary.

## Write a Quality Scenario

Use the six scenario elements in section 2.1 of the [SEI report](https://www.sei.cmu.edu/library/deriving-architectural-tactics-a-step-toward-methodical-architectural-design/) to make the expected behavior observable. Projects can express the elements in prose or in a structured entry.

| Element          | What to Record                                                 |
| ---------------- | -------------------------------------------------------------- |
| Stimulus Source  | Who or what initiates the event or change                      |
| Stimulus         | The request, fault, or change the system must handle           |
| Environment      | The conditions, workload, or system state when it occurs       |
| Artifact         | The system, capability, or element that responds               |
| Response         | The required observable outcome                                |
| Response Measure | The criterion that determines whether the response is adequate |

Give the requirement's source separately from the source of the stimulus. Define units, covered population, exclusions, and observation window where they affect interpretation. Distinguish the measured baseline from the desired target. If the target is unconfirmed, identify the decision or evidence needed to set it and limit conclusions to the evidence available.

**Illustrative Scenarios**

- **Latency.** During a five-minute peak at 250 checkout requests per second, a customer submits an order. The checkout endpoint returns acceptance or a business rejection. End-to-end latency for those outcomes is at most 300 ms at p95 over the five-minute window. Count infrastructure failures separately.
- **Recovery.** A storage host fails during ordinary production operation. Order persistence restores processing within five minutes, recovering to a point no more than one minute before the failure. That recovery point allows the loss of writes acknowledged in the final minute. A representative exercise checks both recovery time and recovered data.
- **Modifiability.** The product team requests another payment provider during routine development. The payment integration boundary accommodates the addition. A representative change demonstrates that it can be made without changing checkout policy or existing adapters.

## Select Tactics and Assess Side Effects

Locate the mechanism that produces the desired response or prevents it. Choose tactics at the affected element and follow their effects through the scenario. The same tactic may improve one driver and put another at risk.

| Concern                         | Consider When Choosing a Tactic                                                                                                                                                   |
| ------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Performance and Capacity        | Identify the limiting work, contention, or queue. Assess caching against freshness and invalidation, and buffering against durability, backpressure, and what consumers are told. |
| Availability and Recovery       | Distinguish detection, isolation, degraded operation, and restoration. State fault scope and evaluate failover and recovery under a representative fault.                         |
| Modifiability and Testability   | Locate changes behind cohesive responsibilities and stable contracts. Inspect dependencies, representative changes, controllable state, and observable outcomes.                  |
| Security and Accountability     | Identify assets, actors, authorization ownership, and trust crossings. Define observable allowed and denied outcomes and relevant audit behavior.                                 |
| Compatibility and Deployability | Check actual version overlap, coordination, and rollback. Reference the governed consumers and guarantees.                                                                        |
| Observability                   | Choose diagnostic signals based on failures operators need to distinguish. Determine whether the evidence is sufficient to localize the problem.                                  |

For distributed availability and consistency trade-offs, name the fault and the operations affected. In CAP's model, when a network partition can prevent nodes from communicating, an implementation cannot guarantee both atomic consistency (linearizability) and availability for all requests to non-failing nodes. State which operations can continue and their guarantees under the scenario. Service availability as measured against an SLO is a different quantity. [Gilbert and Lynch](https://groups.csail.mit.edu/tds/papers/Gilbert/Brewer2.pdf)

Assess the evidence against the original scenario before crediting a tactic. A dependency count, uptime figure for one component, or test pass may support a claim within its scope. For recurring regression checks, use [Fitness Functions](fitness-functions.md#define-the-check).
