# AsyncAPI

## Application and Servers

Describe the contract from one application's perspective. Identify who sends, receives and replies before choosing operations. The guidance below follows the [AsyncAPI 3.1.0 specification](https://www.asyncapi.com/docs/reference/specification/v3.1.0). For an existing contract, verify its declared version and applicable transport bindings.

- Declare `asyncapi` for the specification version and `info.version` for the application API version, alongside `info.title`. Use `info.description` for shared context and attach channel and message obligations to the relevant elements.
- Keep short `description` values as plain text. Use CommonMark in supported description fields when lists, inline code or links improve readability. In YAML, use a literal block (`|`) for multiline Markdown and preview it in the target documentation tool. [Operation Object](https://www.asyncapi.com/docs/reference/specification/v3.1.0#operationObject)
- Set server `host` and `protocol`, plus `pathname`, variables, protocol version and security when applicable. Verify the resulting connection target and environment. Define an effective message content type through `defaultContentType` or a message override.
- When creating from the [AsyncAPI 3.1.0 template](../../assets/asyncapi.yaml), select `liveOrders` and its two operations for a WebSocket session. For a broker event, start with `publishOrderPlaced`. For request-reply, start with `requestQuote`. Keep only the referenced servers, messages, traits, schemas and bindings.

## Channels and Operations

1. Give each channel a stable reference key. Put the actual topic, queue or path in `address` and declare template parameters. For a dynamically resolved address, document the resolution mechanism. Restrict the channel to its applicable servers.
2. List allowed messages under the channel. Reference shared definitions from `components.messages`. Make schemas and discriminators specific enough that a received message matches exactly one permitted message.
3. Define `action: send` when this application sends and `action: receive` when it receives. Reference a root channel from a root operation. Omitting `messages` selects all channel messages while an empty array selects none. For a subset, point to entries within the selected channel, such as `#/channels/liveOrders/messages/subscribe`.
4. In `reply`, reference the reply channel and select messages through that channel. If `reply.address` is dynamic, leave the referenced channel's `address` absent or set it to `null`. Check the runtime expression against the request example and confirm that the reply carries the documented correlation value.
5. Describe [delivery and ordering](../protocols/messaging.md#delivery-and-ordering) or [session behavior](../protocols/websocket.md#messages-and-flow-control) on the channel or operation. Include the relevant timeout, recovery and failure path.

## Messages and Encodings

- Use a stable message name. Declare application headers as a key-value map schema and describe protocol headers through the appropriate binding. Check `correlationId.location` against a real header or payload path such as `$message.header#/correlationId`.
- Use the [native schema dialect](schema-modeling.md#dialect-and-references) when it can express the payload. For another schema language, use a Multi Format Schema Object with a supported `schemaFormat` and `schema`. Specify the message's wire `contentType` separately. Verify actual encoding, framing and reader support.
- For Avro, see `AvroOrderPlaced` in the template. Check record names, defaults, unions and reader/writer resolution with the project's tooling. Verify the Avro schema dialect separately from the payload encoding and any registry framing.
- For binary Protobuf, check the declared payload [media type and framing](https://protobuf.dev/reference/protobuf/mime-types/) against actual wire encoding. The [AsyncAPI 3.1 multi-format table](https://www.asyncapi.com/docs/reference/specification/v3.1.0#schema-formats-table) lists Protobuf versions 2 and 3. For Editions, verify a supported schema identifier with the actual parser before inlining the schema as a string.
- For a Kafka event carrying a Protobuf message, identify its fully qualified type and verify the registry subject or schema reference, framing and key encoding. If the parser lacks support, link the authoritative `.proto` and record the validation gap. Check [field definitions](protobuf.md#fields-and-presence) and imports separately.
- Validate examples of headers and payloads against the effective message. Apply traits in order and preserve the target's own properties, then validate the merged object. For a message without a payload, specify what signals the action.

## Bindings and Access

- Use [transport bindings](https://github.com/asyncapi/bindings) at the supported server, channel, operation or message level. Pin each applicable `bindingVersion` independently of the AsyncAPI document version. Check the fields used, such as Kafka key schema, AMQP routing, MQTT QoS or WebSocket handshake parameters.
- Server and operation `security` arrays contain Security Scheme Objects or references to them. Within each array one alternative must be satisfied. When both levels apply, satisfy both levels. Verify effective scopes, publish and subscribe permissions and any message-level identity.
- Validate the document, then separately check binding fields, channel references, parameter substitutions, effective security and encoded examples. Verify that the documented application can produce and consume exactly the intended messages.
