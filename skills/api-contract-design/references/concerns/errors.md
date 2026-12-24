# Errors

## Failure Contract

Document failures that change what a consumer should do. Distinguish rejection before processing, partial execution, a definitive failure and an unknown result after a disconnect or timeout. State what may have committed, how to learn the result and whether to correct, retry, reconcile or stop.

- Use the protocol status for generic handling and add a stable machine-readable identifier when recovery depends on the domain reason. Keep display text safe and localizable. Define fallback behavior for unrecognized identifiers.
- For validation, identify the affected input with a parameter location, field path or [JSON Pointer](https://www.rfc-editor.org/rfc/rfc6901.html). Return independent violations together when feasible. Bound their number and explain truncation or early termination.
- Distinguish an overall request failure from [per-item outcomes](long-running-bulk-operations.md#batch-results). Define whether the result is final and how to correlate it with the original request.

## HTTP Failures

| Condition                                                       | Typical Response                                                                              |
| --------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Malformed request or invalid parameter                          | 400                                                                                           |
| Missing or invalid credentials, denied access or hidden object  | [401, 403 or 404](authentication-authorization.md#access-decisions)                           |
| Missing resource or known permanent removal                     | 404 or 410                                                                                    |
| Method unsupported on the resource                              | 405 with `Allow`                                                                              |
| Unacceptable response or unsupported input media type or coding | 406 under strict negotiation or 415, respectively                                             |
| State conflict or concurrent operation                          | 409                                                                                           |
| Supplied precondition failed or required precondition missing   | 412 or 428. See [Conditional Writes](caching-and-conditional-requests.md#conditional-writes). |
| Content too large or unsatisfiable range                        | 413 or 416                                                                                    |
| Understood syntax and media type but unprocessable instructions | 422                                                                                           |
| Client limit or temporary service overload                      | [429 or 503](rate-limiting-quotas.md#http-signals)                                            |
| Unexpected failure, invalid gateway response or gateway timeout | 500, 502 or 504 respectively                                                                  |

For Problem Details, use `application/problem+json` and identify the problem with a stable `type` URI reference, which defaults to `about:blank`. Use `title` to summarize the problem type, `detail` for safe information about this occurrence and `instance` for its URI reference. If present, `status` matches the status sent by the origin, while clients use the actual HTTP status if an intermediary changes it. See [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html).

- Define extension members and their meaning for each problem type. For example, `errors: [{"pointer":"/items/0/quantity","code":"OUT_OF_RANGE"}]` can report which value to correct. Consumers ignore unrecognized extension members and use structured identifiers for recovery.
- Reuse the agreed error format and respect bodyless responses such as HEAD. Check the status, headers, body and recovery path together. Verify that failures disclose only details permitted by the [access policy](authentication-authorization.md#access-decisions).

## Other Failure Channels

Define failures at the layer that reports them. Where a gateway translates failures, preserve the recovery guidance and verify what the client receives through the gateway.

| Interaction                                                       | Distinction to Verify                                                        |
| ----------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| [GraphQL](../protocols/graphql.md#nullability-and-failures)       | Request rejection, partial data, null propagation and typed domain outcomes  |
| [gRPC](../protocols/grpc.md#status-and-recovery)                  | Final status, structured details and effects before cancellation             |
| [WebSocket](../protocols/websocket.md#recovery-and-closure)       | Correlated message failure versus closing the connection                     |
| [SSE](../protocols/sse.md#reconnect-and-completion)               | Initial HTTP response, application event and transport interruption          |
| [Messaging](../protocols/messaging.md#failure-and-evolution)      | Broker acceptance, processing failure, dead-letter disposition and any reply |
| [Webhooks](../protocols/webhooks.md#acknowledgement-and-recovery) | Delivery refusal, lost acknowledgement and later processing failure          |
