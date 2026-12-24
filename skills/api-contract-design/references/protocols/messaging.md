# Messaging

## Participants and Channels

Identify the application described by the contract and the publisher, recipients and owner of each message. Use a command for requested work, an event for a fact and a correlated reply for an outcome. A command can target one logical handler with competing workers, while an event can have independent subscribers.

- Define the address, routing or partition key where applicable, and publish and subscribe permissions. State whether consumers share work or each receive a copy. For example, `payment.capture` requests work and `payment.captured` records a result.
- Decide whether to carry state or a reference. A reference reduces exposure but needs an authorized lookup and may return newer state. For large objects specify access, size, integrity and lifetime through the replay window.
- State the content type, encoding and schema for each payload. For payloadless control messages, define metadata and meaning. Keep routing, tracing and business identity distinct.
- For [CloudEvents](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md), set `specversion`, `source`, `id` and `type`. Preserve event identity (`source` plus `id`) across redelivery. Choose structured or binary mode and verify attribute placement against the transport binding.

## Delivery and Ordering

Derive delivery guarantees from the broker, client configuration and processing boundary. Separate publisher confirmation, broker retention, consumer acknowledgement and durable business effects. For example, [Core NATS](https://docs.nats.io/learn/core-nats/) offers at-most-once delivery, so durable replay requires another arrangement.

| Transport | Decisions That Affect Consumers                                                                      |
| --------- | ---------------------------------------------------------------------------------------------------- |
| Kafka     | Key and partition ordering, consumer group, offset commit point, retention, compaction and replay    |
| AMQP      | Protocol version, routing and queue semantics, settlement, redelivery and dead-letter behavior       |
| MQTT      | Topic filters, negotiated QoS, retained messages, session expiry and reconnect behavior              |
| NATS      | Core or JetStream, subjects, queue groups and any configured persistence, acknowledgement and replay |

- Specify the ordering scope and what can reorder delivery or effects, including retries, partition changes and parallel workers. Define how consumers detect gaps or stale versions. For replay, check retention time, size limits, deletion or compaction, access and the earliest recoverable position.
- For duplicate-capable delivery, define [duplicate suppression](../concerns/idempotency-retries-concurrency.md#duplicate-suppression). Coordinate acknowledgement or offset commits with durable processing or handoff and specify recovery if a worker fails between those steps. For any exactly-once claim, name the operations and stores covered by the atomic boundary, including how external effects are handled. See Message Delivery Semantics in the [Kafka design guide](https://kafka.apache.org/41/design/design/).
- For coupled database changes and publication, verify how the promised consistency survives a partial failure. A transactional outbox is one possible implementation. Keep storage mechanics in the owning design.
- For request-reply, specify the authorized reply destination, correlation key, deadline and treatment of late, duplicate or missing replies. A timeout leaves the outcome uncertain unless the protocol provides stronger evidence.

## Failure and Evolution

Bound prefetch, concurrency, message size and backlog. Distinguish temporary processing failures from invalid messages and define retry limits, quarantine or dead-letter behavior, redaction and authorized replay. Specify any failure signal visible to the producer after broker acceptance.

- When using AsyncAPI, check [direction and replies](../contracts/asyncapi.md#channels-and-operations) from the described application's perspective. Verify that the combination of address, key, envelope and payload identifies one allowed message.
- Check [reader and writer compatibility](../concerns/versioning-compatibility.md#readers-and-writers) against deployed consumers and retained messages. Record any schema registry subject, compatibility mode and versions compared.
- Walk offline consumption, redelivery after a crash, poison messages and replay after a schema change. Check how operators or consumers detect lag and recover without duplicating effects.
