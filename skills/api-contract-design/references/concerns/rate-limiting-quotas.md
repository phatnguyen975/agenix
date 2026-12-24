# Rate Limiting and Quotas

## Limit Policy

Identify the constrained resource and the unit a caller consumes, such as requests, bytes or weighted work. Distinguish burst limits, sustained rates, quotas over a longer period, concurrency and per-request size. Choose the scope for each limit, such as client, identity, tenant or operation, and account for shared addresses and workloads.

- Define the window or replenishment rule, which attempts count, any burst allowance and how concurrent work releases capacity. Explain how limits combine and whether retries, failures and batch items consume units.
- Weight expensive operations by measured work where request counts are misleading. For GraphQL consider fan-out and aliases. For streams bound concurrent sessions, subscriptions and message rate. For messaging consider producer throughput and consumer backlog.
- Specify how clients distinguish exhausted allocation from temporary overload, when to defer or stop, and how to reduce cost. Disclose policy details consumers need and describe remaining capacity as an estimate of what the policy may admit.

## HTTP Signals

Use 429 for a caller exceeding an applicable rate limit and 503 for temporary service unavailability. Either may carry `Retry-After` as an HTTP date or delay in seconds. Honor the delay before retrying an eligible operation, or stop or defer when it would exceed the deadline. See [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.html#section-4) and [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3).

For APIs adopting [RateLimit draft revision 12](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-ratelimit-headers-12), identify the profile and document quota units and policy names. This example illustrates an exhausted request quota and a suggested delay. In `RateLimit-Policy`, `q` sets the quota and `w` the policy window in seconds. In `RateLimit`, `a` reports available units and `w` the effective window in seconds.

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 30
RateLimit-Policy: "basic";q=100;w=60
RateLimit: "basic";a=0;w=30
```

- Treat advertised capacity as advisory and avoid assuming the full quota resets when the effective window ends. Give `Retry-After` precedence over RateLimit hints when both appear. If hints are absent, stale or malformed, follow the documented [retry policy](idempotency-retries-concurrency.md#retry-decisions).
- For existing vendor headers, document units and reset semantics. Check that shared caches cannot disclose another caller's quota.

## Limits Across Interactions

- Map gRPC limits to [appropriate status and details](../protocols/grpc.md#status-and-recovery). For GraphQL, distinguish HTTP admission failures from operation or field failures, and document any budget metadata in response extensions.
- Distinguish refusal at stream establishment from throttling or closure during a session. Specify the resume behavior or the backoff the client should use before reconnecting. For webhooks, set outbound limits per recipient. For messaging, state whether capacity limits block, reject or defer work and how the producer learns which messages were accepted.
- Walk a short burst, exhausted quota, an unavailable dependency and a reconnect storm. Check client recovery without immediate retry loops.
