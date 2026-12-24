# WebSocket

## Connection and Identity

Define the endpoint, supported subprotocols and which peer initiates each exchange. Specify secure transport, version negotiation and rejection of unsupported application protocols. Check the actual path through clients, gateways and proxies.

- HTTP/1.1 uses an Upgrade handshake with status 101. HTTP/2 and HTTP/3 use Extended CONNECT with a successful response and require negotiated support along the actual path. See the [RFC 6455 handshake](https://www.rfc-editor.org/rfc/rfc6455.html#section-4), [HTTP/2 mapping](https://www.rfc-editor.org/rfc/rfc8441.html) and [HTTP/3 mapping](https://www.rfc-editor.org/rfc/rfc9220.html).
- Select one of the client's offered `Sec-WebSocket-Protocol` values when a subprotocol is required. Specify which versions can communicate and review compression extensions when secrets and untrusted content share a context.
- Browser clients cannot set arbitrary handshake headers. With cookies, validate allowed origins and protect against cross-site use. If authentication occurs by initial message, bound the time and resources allowed before authentication and reject other application traffic.
- Authorize each subscription and message. Specify renewal or closure on credential expiry and permission changes. Origin checks alone cannot establish identity.

## Messages and Flow Control

Define message direction, text or binary encoding, type discrimination and maximum reassembled size. A message may span frames. Document the [channel and operations](../contracts/asyncapi.md#channels-and-operations) when publishing an AsyncAPI contract.

- Distinguish commands, acknowledgements, results and notifications. Correlate replies and typed errors with the command identifier. For example, a `subscribe` command with `id` equal to `c1` might receive `subscribed` with `correlationId` equal to `c1` and a new subscription identifier.
- Declare ordering within each stream or subscription and the effect of concurrent processing. Across reconnects, continuity requires an application-level replay or resynchronization rule.
- Bound message rate, outstanding requests, subscriptions and buffered bytes. Specify whether a slow peer sees coalesced updates, a gap signal or closure. Transport flow control cannot bound application queues.

## Recovery and Closure

1. Specify liveness detection. Choose protocol ping/pong or application heartbeats according to client capabilities and intermediary timeouts.
2. For reconnectable failures, use bounded backoff with jitter. Decide whether to resubscribe, resume from a scoped cursor or fetch a snapshot. Define how clients detect retention gaps and handle duplicates.
3. Distinguish rejection of an application message from closure of the connection. Document which peer can send each application close code and the expected client action. Limit a Close reason to 123 UTF-8 bytes when a two-byte code is present and omit internal details.
4. Use standard close codes for standard conditions, for example 1000 for normal closure, 1008 for a policy violation, 1009 for an oversized message and 1011 for an unexpected server condition. Use 4000–4999 for private application codes and keep 1005, 1006 and 1015 out of Close frames. Check [close code semantics](https://www.rfc-editor.org/rfc/rfc6455.html#section-7.4) and the [control-frame limit](https://www.rfc-editor.org/rfc/rfc6455.html#section-5.5) against the chosen sender and condition.
5. Walk a rejected subscription, a lost acknowledgement and a slow consumer. Confirm that a reconnect cannot silently repeat a side effect or restore revoked access.
