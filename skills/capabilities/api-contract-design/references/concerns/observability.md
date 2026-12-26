# Observability

## Correlation Across Boundaries

Decide what consumers need to correlate requests, results, events and support reports. Define who generates each identifier, where it travels and whether it is preserved across retries, reconnects or redelivery. Keep identifiers for tracing and support distinct from authorization, durable resource identity and [deduplication](idempotency-retries-concurrency.md#duplicate-suppression).

- Validate `traceparent` and any `tracestate` at ingress when using W3C Trace Context. Define what is propagated, dropped or restarted at each trust boundary and how malformed context is handled. See [W3C Trace Context](https://www.w3.org/TR/trace-context/).
- Specify the agreed carrier, such as HTTP headers, gRPC metadata or application message metadata. Define how traces correlate across queues, batches and redelivery where applicable. For GraphQL, a documented response extension can carry a support reference.
- When clients need a support identifier, return a bounded opaque reference and say where to find it on success and failure. Validate or replace caller-supplied references and keep support usable when distributed traces are sampled or unavailable.
- For streams, distinguish connection and subscription IDs from the resume cursor. For repeated webhook deliveries, preserve event identity while distinguishing delivery attempts.

## Measurement and Audit

- Link [service objectives](performance-and-reliability.md#service-objectives) to observable measurements such as latency, errors, disconnects, lag and delivery delay. Use bounded metric labels such as operation name and status class. Keep per-request identifiers and unbounded caller values out of labels.
- Keep secrets, personal data and unrestricted payloads out of diagnostics, baggage and trace state. Define redaction, access and retention rules for sensitive identifiers.
- For an audit contract, identify the actor, action, target, time, outcome and relevant authorization context. Check access, integrity, ordering and retention of any audit feed. Make required audit events independent of diagnostic trace sampling.
- Trace a failure across a retry or reconnect. Check that the consumer can use the documented identifiers to correlate results or request support, including when diagnostic traces are unavailable. Keep dashboard and instrumentation choices outside the consumer contract.
