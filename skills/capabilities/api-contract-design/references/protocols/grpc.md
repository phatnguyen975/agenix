# gRPC

## Service and Method Design

Group related methods by capability and choose stable service and method names. Follow established conventions for package versions and resource methods such as `GetOrder` or `ListOrders`. Give each request and result the fields its role needs. For Protobuf definitions, follow [Services and Messages](../contracts/protobuf.md#services-and-messages).

| Shape            | Fit                                 | Define                                                          |
| ---------------- | ----------------------------------- | --------------------------------------------------------------- |
| Unary            | One request and one result          | Completion, refusal and ambiguous timeout                       |
| Server streaming | Watch, feed or progressive download | Initial snapshot, order, gaps and final status                  |
| Client streaming | Upload or aggregation               | Item identity, partial processing, half-close and final reply   |
| Bidirectional    | Independent sequences on one call   | Correlation, per-direction order and termination by either side |

## Status and Recovery

Select a [gRPC status](https://grpc.io/docs/guides/status-codes/) that tells the caller how to recover. Document relevant method outcomes and safe details. Use the [richer error model](https://grpc.io/docs/guides/error/) only when clients and intermediaries preserve it.

| Situation                               | Typical Code and Action                                                    |
| --------------------------------------- | -------------------------------------------------------------------------- |
| Invalid regardless of state             | `INVALID_ARGUMENT`, correct the request                                    |
| Outside the current range               | `OUT_OF_RANGE`, check bounds or end traversal                              |
| State must change before retry          | `FAILED_PRECONDITION`, resolve the condition                               |
| Concurrent conflict                     | `ABORTED`, restart the larger operation with fresh state                   |
| Missing resource or duplicate creation  | `NOT_FOUND` or `ALREADY_EXISTS`, reconcile identity                        |
| Invalid identity or insufficient rights | `UNAUTHENTICATED` or `PERMISSION_DENIED`, check credentials or permissions |
| Capacity or quota                       | `RESOURCE_EXHAUSTED`, inspect limits and any retry delay                   |
| Transient unavailability                | `UNAVAILABLE`, retry only when safe                                        |
| Cancelled or timed out                  | `CANCELLED` or `DEADLINE_EXCEEDED`, reconcile possible committed effects   |

- For rich errors, select appropriate `google.rpc.Status` details such as `ErrorInfo` for stable reason and domain, `BadRequest` for field violations, or `RetryInfo` and `QuotaFailure` for limits. Keep details bounded and check trailer support.
- Set a realistic deadline and verify propagation of the remaining time to downstream calls. Define which work stops on cancellation and how clients reconcile effects that may already have committed. See [Deadlines](https://grpc.io/docs/guides/deadlines/) and [Cancellation](https://grpc.io/docs/guides/cancellation/).
- Verify retryable codes, attempt limits, backoff and throttling. Receipt of response headers commits the RPC for gRPC retry purposes and ends automatic retry attempts. Define the business commit point separately and use [operation identity](../concerns/idempotency-retries-concurrency.md#duplicate-suppression) where needed. See the [gRPC retry guide](https://grpc.io/docs/guides/retry/).

## Streams and Deployment Boundaries

- Specify ordering within each direction, maximum message sizes across all hops and the slow-peer policy. Define which messages may already have taken effect when a stream ends with a non-OK final status. For client streaming or bidirectional calls, specify what a client half-close means and when the server may still send results.
- Keep keepalive policy separate from the call deadline and application progress. If a stream supports resume, define token scope, expiry, replay and duplicate handling. Walk a cancellation during processing and a disconnect after partial delivery.
- Define caller identity, method and resource permissions, transport security and permitted metadata such as authorization, trace context and locale. Document consumer-visible policies in RPC comments or linked service documentation.
- For browser clients, check gRPC-Web or gateway support for the selected call shape. For transcoding, compare HTTP bindings, field paths, JSON mapping, error translation and authorization with the native contract.
- Document reflection access, graceful drain and [health checks](https://grpc.io/docs/guides/health-checking/) when consumers or routing depend on them. For the standard health service identify service names and applicable `Check` or `Watch` behavior.
