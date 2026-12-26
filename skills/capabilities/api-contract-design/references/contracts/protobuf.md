# Protobuf

## Edition and Imports

Follow the project's supported syntax or edition for existing definitions. For a new definition targeting Edition 2026, use the [bundled template](../../assets/service.proto), which requires `protoc` 36.0 or newer. Verify compiler, plugin and runtime support with the [edition table](https://protobuf.dev/support/version-support/) and [feature settings](https://protobuf.dev/editions/features/).

- For Edition 2026, declare `edition = "2026"`, package and imports, then applicable options and definitions. Preserve package identity and import roots. Choose language-specific options only for actual generation targets.
- Check effective naming, presence, enum openness, encoding, UTF-8, JSON behavior and limits. Edition 2026 defaults include `STYLE2026`, `STRICT` visibility and `PROTO_LIMITS2026`. Verify the allowed scope before overriding any feature.
- With `STRICT` visibility, explicitly export top-level messages and enums other files need to import. Keep types local when they are used within one file. Use `import option` where supported when only the dependency's custom options are needed. Compile against the actual import roots and dependencies.
- Follow the [style guide](https://protobuf.dev/programming-guides/style/) and applicable compiler checks. Use `lower_snake_case` fields, PascalCase message and service names, and prefixed `UPPER_SNAKE_CASE` enum values where compatible with the existing schema.

## Fields and Presence

- Assign permanent field numbers. Prefer 1–15 for frequent fields when available. Never renumber or reuse a tag. Reserve removed numbers and names, for example `reserved 3;` and `reserved coupon_code;` in Editions.
- Choose integer width and signed encoding by value range and distribution. Use `string` for UTF-8, `bytes` for binary, `Timestamp` for instants and `Duration` for elapsed time. Specify units, size limits and precision.
- Explicit presence distinguishes an unset scalar from a supplied default. Repeated and map fields lack presence, so omission and an explicitly empty collection can have the same parsed value. For an update mask, define its root, allowed paths and treatment of empty and absent masks. State whether a selected path replaces, merges or clears a value, including repeated and map fields. See [Field Presence](https://protobuf.dev/programming-guides/field_presence/).
- A `oneof` permits at most one active member. Enforce a required choice separately.
- For maps, use integer, Boolean or string keys. Duplicate keys resolve to the last value in binary parsing. Use repeated records when ordering or duplicate keys matter.
- Use a neutral zero value such as `ORDER_STATUS_UNSPECIFIED` where the edition requires the first enum value to be zero. Define handling of unknown numeric values. Reserve removed enum numbers and names and check JSON spelling before introducing aliases.

## Services and Messages

Give RPCs request and response messages with independent evolution paths when their semantics differ. Reuse a type only where both directions share meaning, bounds and compatibility obligations. For [streaming](../protocols/grpc.md#service-and-method-design), put `stream` on each streaming side and document completion, cancellation and partial effects.

- Describe required values, permissions, status codes, deadlines and retry conditions at the relevant message or method. Use `idempotency_level` only when the implementation can meet the stated semantics. Describe and enforce any retry conditions, such as a required request ID, independently of the descriptor option.
- Document constraints that Protobuf cannot express and verify them in the consumer-facing service or message flow. When using [Protovalidate](https://protovalidate.com/), check imports and annotations at compilation, then exercise required presence and cross-field CEL rules with the project's runtime.
- For standalone message payloads, select the root message and its dependencies without introducing a service. Check the agreed envelope and wire encoding separately.

## Evolution and Verification

1. Compile the actual entry points and imports with the supported compiler. Inspect generated clients or descriptors for changed names, visibility, services, streaming directions and effective features.
2. Compare [binary compatibility](https://protobuf.dev/programming-guides/editions/#updating) separately from [ProtoJSON](https://protobuf.dev/programming-guides/json/), generated client source and business behavior. A field rename can preserve the tag while breaking JSON and generated accessors. A wider numeric type can lose data in old readers and changing an RPC name or streaming shape can break callers even if the messages still parse.
3. Check unknown fields and enum values, presence, defaults and new `oneof` alternatives in both directions. An older reader may treat an unknown alternative as unset. Check enum aliases, custom JSON names and the string encoding of 64-bit integers. Test read-modify-write paths for loss of unknown fields, especially across JSON intermediaries.
4. Check [rollout order](../concerns/versioning-compatibility.md#readers-and-writers), including delayed consumers. Run configured compatibility checks such as `buf breaking` against the supported revision and state which kinds of compatibility they cover.
