# Versioning and Compatibility

## Readers and Writers

Identify the supported baseline by version or revision and list the participants that can upgrade independently. Compare the proposal with the resolved definitions and documented behavior before editing. Include affected operations, generated clients and retained messages. If the baseline or consumer policy is missing, identify which conclusions remain uncertain.

| Direction                    | Question                                                                                                          |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Old client to new provider   | Are all supported requests still accepted with the same effects?                                                  |
| New provider to old client   | Can existing clients interpret results, failures and additional data?                                             |
| New client with old provider | During rollout or rollback, does the provider understand new requests and can the client interpret old responses? |
| Old writer to new reader     | Can the new reader process retained records or old responses?                                                     |
| New writer to old reader     | Can the old reader process new records, including unexpected values?                                              |

With Confluent Schema Registry terminology, backward checks a new reader against old data, forward checks an old reader against new data and full checks both. Confirm the subject, schema format, compatibility mode and versions covered. A check against the previous version can miss failures with older retained data. See [Schema Evolution and Compatibility](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html).

## Classification

A change breaks compatibility when a supported consumer can fail or lose a prior guarantee while still honoring the prior contract. Classify each change by direction and evidence, distinguishing compatible additions, other compatible changes, breaks and unresolved risks. Treat uncertainty as a potential break for rollout and approval and identify the evidence needed to resolve it.

| Change                                                                 | Check                                                                                                                                                                                   |
| ---------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| New optional input                                                     | Check that omission preserves existing behavior and that old servers handle the new input without silently losing intent.                                                               |
| Required input or narrower validation                                  | Replay previously valid omissions, ranges, encodings and combinations. Rejection of a supported request is breaking.                                                                    |
| New output field, enum value, variant or event                         | Check closed schemas, generated deserializers, exhaustive switches, subscription filters and unknown-value policy. Check that the new reader still accepts older payloads or responses. |
| Removed or renamed field, method, address or identifier                | Check callers, generated names, routing, historical payloads and replacements. A stable wire shape can still break source users.                                                        |
| Different type, units, meaning, nullability, default or precision      | Check accepted inputs and promised outputs separately, including behavior on missing data.                                                                                              |
| Changed status, error, scope, ordering, pagination, delivery or timing | Check automated recovery, access, traversal, duplicate effects and commitments to existing consumers.                                                                                   |

Check three kinds of impact where applicable. Verify the wire shape and encoding, the public types and symbols used by generated clients, and observable behavior such as defaults, errors and side effects. Resolve references and inherited rules before comparing, and supplement automated checks with representative calls or messages across supported versions. See the format guidance for [Protobuf](../contracts/protobuf.md#evolution-and-verification), [GraphQL](../contracts/graphql-sdl.md#validation-and-evolution), [OpenAPI](../contracts/openapi.md#operations-and-parameters) and [AsyncAPI](../contracts/asyncapi.md#channels-and-operations).

## Release and Retirement

1. Prefer an additive alternative or explicit opt-in. If a break is needed, propose the replacement, migration steps, affected parties and approval required by the [workflow](../../SKILL.md#workflow). Keep the supported definition intact pending approval.
2. Follow the surface's version policy. Options include an HTTP path or media type, a new RPC package, a distinct event schema or channel, a negotiated subprotocol or staged GraphQL deprecation. Apply semantic versioning only where adopted. Keep the format version independent.
3. Plan deployment order, coexistence, consumer migration and rollback. For example, verify that deployed readers tolerate a new event variant before emitting it, and check that a rolled-back reader can process events already written. Check queued records and replay windows before retirement.
4. Mark deprecated elements using the format's supported mechanism and document the replacement, support window and migration guidance. For HTTP, `Deprecation` signals when a resource became or becomes deprecated using a Structured Field Date such as `@1788220800`. `Sunset` expresses expected unavailability using an HTTP date. See [RFC 9745](https://www.rfc-editor.org/rfc/rfc9745.html) and [RFC 8594](https://www.rfc-editor.org/rfc/rfc8594.html).
5. Confirm consumer readiness and retirement authority. Track actual usage where possible and escalate remaining consumers or missing evidence. Compare the delivered change and migration instructions with the approved plan.
