# Architecture Styles

Use when drivers leave a consequential choice about overall structure, topology, or interaction. Describe candidates along the dimensions that vary: internal dependency structure, partitioning, whether participants run or release separately, how they communicate, and who owns data. Several styles or patterns can apply to different parts or dimensions of one candidate.

## Choose Structural Candidates

| Candidate                | Fits When                                                                                               | Check Before Choosing                                                           |
| ------------------------ | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Layered                  | Technical responsibilities benefit from a consistent dependency direction                               | Whether ordinary changes span many layers or circumvent boundaries              |
| Modular Monolith         | Cohesive modules can share an application release                                                       | Enforceable module interfaces, shared release and scaling, access to owned data |
| Ports and Adapters       | External integrations or delivery channels vary independently of core policy                            | Ownership of the ports and whether external semantics leak inward               |
| Clean Architecture       | Business rules and use cases need distinct boundaries insulated from technical details                  | Inward source dependencies and framework-independent boundary types             |
| Pipes and Filters        | Work naturally decomposes into stages that transform input                                              | Backpressure, ordering, retry behavior, and intermediate formats                |
| Plugin Architecture      | A stable core needs governed, independently varying extensions                                          | Extension compatibility, isolation, privileges, and lifecycle                   |
| Coarse-Grained Services  | Separate runtime or release boundaries help a few major responsibilities                                | Data authority, coordination, platform cost, and cross-service failure          |
| Event-Driven Interaction | Consumers need to react independently or at different rates                                             | Delivery guarantees, durability, ordering, duplicates, and observable failure   |
| Microservices            | Certain capabilities require independent releases and the team can operate them                         | End-to-end autonomy, contract evolution, data ownership, and incident response  |
| Space-Based Architecture | A relevant workload is constrained by a hot data path that distributed in-memory processing may relieve | Replication, recovery, memory cost, and consistency under the expected workload |

[Ports and Adapters](https://alistair.cockburn.us/hexagonal-architecture) describes how the application interacts with the outside through technology-independent ports and adapters that translate external protocols or formats. [Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) organizes business rules, use cases, and technical details around the Dependency Rule, which directs source code dependencies inward toward policy. Its layers can use ports and adapters at their boundaries. Choose the layers that support the application's responsibilities and drivers.

Layering and either pattern can organize a single application or individual services. Events can be handled in-process or via messaging. A hosting model such as function-as-a-service determines where code runs, while the design establishes business and data boundaries. See the [architecture style comparisons](https://www.oreilly.com/library/view/fundamentals-of-software/9781492043447/part02.html).

## Evaluate the Cost of Distribution

Identify the driver that benefits from a separate runtime or release boundary. Compare separation with keeping the responsibility local, using the same workload, failure, change, and consistency scenarios. Include the cost of maintaining contracts and observing, deploying, and recovering the participants.

For a distributed candidate, walk the critical dependency paths. Record timeout and partial-failure behavior, what a retry can repeat, any messaging guarantees on which the design depends, where data becomes authoritative, and how operational and trust boundaries affect the flow. Check whether independently packaged parts can release separately under the supported contracts and data evolution. Use [Partitioning and Granularity](partitioning-and-granularity.md#assess-coupling-and-release-independence) when deciding where to put that boundary.
