# Protocol Selection

## Decision Criteria

Start with one exchange and its participants. Identify who initiates it, who must be online and how the initiator learns the outcome. Determine whether the exchange needs a synchronous result, continuous updates or delivery after the original connection ends.

1. Check established contracts, architecture decisions, consumer capabilities and operational support. Reuse a settled choice unless a new constraint calls it into question.
2. Eliminate options that cannot meet mandatory constraints. Check the full client and intermediary path, the trust boundaries and any guarantees for latency, fan-out, ordering, durability or recovery after disconnect.
3. Compare viable choices on request cost, caching, schema evolution, failure handling and operational ownership. Prefer the simplest supported option and record which trade-off decided it. If no option meets a mandatory constraint, surface the gap before designing the affected exchange.

## Interaction Patterns

| Need                                                            | Candidate                             | Check Before Selecting                                                                |
| --------------------------------------------------------------- | ------------------------------------- | ------------------------------------------------------------------------------------- |
| Addressable resources, broad client support or HTTP caching     | [REST](rest.md)                       | Number of round trips and cost of overfetching                                        |
| Clients need different projections of related objects           | [GraphQL](graphql.md)                 | Field authorization, execution cost and transport support                             |
| Typed calls or streams between cooperating clients and services | [gRPC](grpc.md)                       | Generated clients, native HTTP/2 path and gateway support for the required call shape |
| Server updates an online client over HTTP                       | [SSE](sse.md)                         | Client authentication, proxy buffering and gap recovery                               |
| Both peers send independent messages during a session           | [WebSocket](websocket.md)             | Session state, flow control and reconnect complexity                                  |
| Provider calls a consumer's HTTP endpoint                       | [Webhooks and Callbacks](webhooks.md) | Endpoint reachability, verification, redelivery and receiver ownership                |
| Decoupled production, fan-out or durable processing             | [Messaging](messaging.md)             | Broker access, actual retention, acknowledgement and replay guarantees                |

## Combined Interactions

Separate command acceptance from business completion. An HTTP request can return a [job reference](../concerns/long-running-bulk-operations.md#job-lifecycle), while a client polls or follows progress on an SSE stream. A backend event serving independent consumers can have a different delivery and retention policy.

- Give each boundary a provider, consumer, contract and failure path. Trace the business identifier and correlation data across boundaries. For a layered exchange such as GraphQL subscriptions over WebSocket, select the application protocol and transport that clients support together.
- For parallel representations of the same operation, compare permissions, value ranges, error meaning and retry behavior. Record any intentional differences and identify the authoritative definition.
- Return the choice, constraints, material trade-offs and unresolved decisions.
