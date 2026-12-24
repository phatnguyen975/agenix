# Idempotency, Retries and Concurrency

## Duplicate Suppression

Identify the business effect and the failure window that could repeat it. Check whether repeating the same request preserves the intended effect or a durable business constraint prevents duplicates. When neither is true, define how the service recognizes the same logical request across attempts.

1. Specify who generates the key, its uniqueness scope, size, retention and expiry behavior. Scope stored results by authenticated party, tenant where applicable and operation. Recheck permissions before returning a stored response.
2. Define which fields, headers or normalized values determine equivalence, including omitted and defaulted values. Reject reuse with conflicting input. Treat reservation of a scoped key as an atomic operation so concurrent attempts cannot both execute.
3. Define separate outcomes for work in progress, a completed result or permanent failure, and an unknown result. Preserve the result or a stable lookup for the promised retry period. Coordinate the effect with the record of its outcome so a worker crash cannot silently cause the effect to run twice.
4. Specify when a caller should retry with the original key or query status, and how expired keys are handled. Reconcile a possible earlier commit before taking over abandoned work. A fresh key starts a new logical request.

For HTTP APIs adopting the Idempotency-Key draft, specify the exact revision and outcomes. Revision 09 uses a quoted Structured Field String on the wire, for example `Idempotency-Key: "8e03978e-40d5-43e8-bc93-6894a57f9324"`. The table illustrates a policy consistent with the draft. See the [Idempotency-Key Internet-Draft, revision 09](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-idempotency-key-header-09).

| Attempt or State                     | Observable Outcome                                                   |
| ------------------------------------ | -------------------------------------------------------------------- |
| Required key missing                 | 400 with correction guidance                                         |
| Same key and intent while processing | 409 with instructions to wait or check status                        |
| Same key and intent after completion | Replay the recorded result, including the original resource identity |
| Same key and different intent        | 422 with a stable reason                                             |
| Timeout with uncertain commit        | Reconcile or expose pending status before another execution          |

For gRPC or GraphQL, a request or mutation identifier can support deduplication when the server implements it. For messages, webhooks and replayed stream events, define a stable identity across deliveries and couple the consumer's duplicate check with the effect. Keep deduplication identity distinct from identifiers used only for [correlation or tracing](observability.md#correlation-across-boundaries).

## Retry Decisions

- Retry when the failure may be transient and repeating the request is safe for its current state. A lost response can follow a successful commit. When safety is uncertain, reconcile through a status lookup or documented recovery path.
- For HTTP, assess connection failures, 408, 429, 502, 503 or 504 against the operation's policy. Respect [server delays](rate-limiting-quotas.md#http-signals). Correct permanent input or permission errors before resubmission. For gRPC, use [status and recovery](../protocols/grpc.md#status-and-recovery).
- Assign retry ownership, cap attempts and elapsed time, and apply exponential backoff with jitter within the remaining deadline. Include automatic retries by SDKs and intermediaries in the budget.
- Walk a timeout before and after commit, simultaneous duplicates, mismatched input, expiry and recovery after worker failure. Verify that a retry cannot disclose another caller's result.

## Concurrent Writers

Identify the invariant that competing, distinct requests could violate. Choose conditional updates, an expected version, an atomic domain operation or an explicit conflict policy. Permit last-write-wins only if losing an earlier change is acceptable.

- For HTTP use [conditional writes](caching-and-conditional-requests.md#conditional-writes). For RPCs and messages, specify the expected version or sequence and a recognizable conflict outcome.
- Define how a caller obtains current state and submits a revised intent after conflict. If the API replays a completed duplicate when its original precondition has since become stale, require the same authorized scope, key and equivalent request. Treat the original precondition as part of request equivalence if it affects the write. A new write with a stale version still fails.
