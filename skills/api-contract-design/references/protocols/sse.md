# Server-Sent Events

## Event Stream

Use SSE for server-to-client updates over HTTP. Send commands through a separate interaction. Check [EventSource processing](https://html.spec.whatwg.org/multipage/server-sent-events.html) when client behavior affects the design.

- Open with HTTP 200 and `text/event-stream` encoded as UTF-8. Define accepted origins, credentials and cache policy. Check proxy buffering and compression latency.
- End each event with a blank line. Multiple `data` lines join with newlines and events without an explicit type use `message`. A disconnect before the final blank line discards an incomplete event. Specify the payload encoding per type and give application failures a distinct event name when clients need to distinguish them from connection errors.
- Use comment lines beginning with `:` for heartbeats where needed. Set the interval below relevant idle timeouts. Bound message size, concurrent streams and slow-client queues, with an explicit drop or close policy.
- When describing the endpoint in OpenAPI, use its [stream guidance](../contracts/openapi.md#streams-and-provider-requests). In this example the `data` field carries a JSON object encoded as text.

```text
id: 41
event: order.updated
data: {"orderId":"ord_1","status":"PAID"}
retry: 5000

```

## Reconnect and Completion

Native browser `EventSource` uses GET and offers a credentials option without arbitrary request headers. Use a compatible cookie policy or a fetch-based client when authorization headers are required. For a fetch-based client, specify how it parses events, persists the last event ID and reconnects. Recheck permissions on reconnect and define how revocation ends a live stream.

- Native clients can reconnect after a disconnect. A `retry` value consisting only of ASCII digits sets a reconnection interval in milliseconds. An empty `id` resets the stored last event ID. When nonempty, that ID is sent as `Last-Event-ID` on reconnect.
- Define whether resume is supported. For replay, specify cursor scope, retention, ordering and duplicate handling. When a cursor expires, state whether a fresh snapshot is sufficient or every subsequent change must be delivered. To avoid gaps after the snapshot, return a position that identifies exactly which changes it includes and resume after that position. Verify how the client recognizes expiry. Native `EventSource` exposes a connection error without the HTTP status.
- For finite streams, define a terminal event and when clients call `close()`. Simply ending a successful response can trigger reconnect. A 204 response tells EventSource to stop reconnecting.
- Walk the initial HTTP failure, a mid-event disconnect, reconnect with an expired cursor and terminal completion. Ensure the selected client can observe and act on each outcome.
