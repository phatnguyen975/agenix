# GraphQL

## Schema and Operations

Start with representative selections for each consumer. Model domain objects and relationships, then expose the query fields needed to reach them. Use mutations for writes and subscriptions for live results only when those interactions exist.

- Prefer specific types and input objects over unstructured JSON for known shapes. Use interfaces for shared fields and unions for distinct result shapes. Document identifier scope, including global identity if using a Node convention.
- Follow the schema's naming conventions. Common choices are PascalCase types, camelCase fields and arguments, uppercase enum values and verb-led mutations.
- Choose bounded lists or [cursor connections](../concerns/collections.md#pagination) based on traversal needs. Define typed filters and order, page limits and whether a count is affordable. Check nested lists as well as root fields.
- Group related mutation arguments when that makes evolution easier. Return enough state for the client to interpret success or a domain refusal. Root mutation fields run serially within one operation, while atomicity and [retry safety](../concerns/idempotency-retries-concurrency.md#duplicate-suppression) depend on the implementation and contract.

## Nullability and Failures

Consider an absent value, an inaccessible value and a resolver failure separately. For `[Order!]!`, one failed non-null element can invalidate the whole list and propagate up to a nullable parent. Choose the smallest acceptable failure boundary and verify [SDL input rules](../contracts/graphql-sdl.md#inputs-and-directives) separately.

- Request errors such as invalid selections prevent execution and omit `data`. Execution errors can coexist with partial `data` or make it null.
- Expose a safe `message`, relevant source locations and a response path when the error belongs to a result field. The response path uses response keys, including aliases, and zero-based list indices. Document any stable `extensions.code` values clients may interpret.
- Walk a denied nested field and an unavailable dependency. Check exactly which siblings remain readable and how clients distinguish domain outcomes from execution errors.

## Transport and Subscriptions

For HTTP, define supported methods, request encoding, response media types and status behavior. A JSON POST carries `query` and may include `operationName`, `variables` and `extensions`. Offer GET only for ordinary query requests and keep sensitive values out of URLs. Check the specific error status rules for `application/graphql-response+json` and any legacy `application/json` support in [GraphQL over HTTP September 2026](https://http-spec.graphql.org/September2026/).

For subscriptions, specify the single root field, filters, event shape and completion behavior. Name the transport and the application protocol that frames GraphQL operations and results, including operation IDs if several subscriptions share a connection. Define authentication, per-event authorization, cancellation, limits and any resume or resubscribe behavior. See [WebSocket](websocket.md#connection-and-identity) or [SSE](sse.md#event-stream) for the chosen transport.

## Access and Cost

- Authorize each protected object and field through every path, including nodes, relationships, counts and mutations. Test aliases and fragments against the same rules.
- Bound document size, depth, fan-out, aliases, batching, execution time and concurrent subscriptions as applicable. Account for page sizes and repeated expensive fields in [cost limits](../concerns/rate-limiting-quotas.md#limit-policy).
- Decide whether to expose introspection and field suggestions. If using persisted operations, distinguish lookup by identifier from enforcement of an allowlist. Check unknown identifiers and whether raw queries remain possible.
- Validate representative operations against the [assembled SDL](../contracts/graphql-sdl.md#validation-and-evolution), including existing client selections after changes.
