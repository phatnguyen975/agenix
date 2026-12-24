# Payload Conventions

## Meaning and Identity

Use the project's established vocabulary and representation for each surface. Keep meaning and units consistent across interactions, accounting for native protocol encodings. Document transformations at gateways when equivalent concepts have different names or shapes.

- Name fields by business meaning. Prefer positive booleans for genuine two-state decisions and explicit modes for larger state spaces. Follow the interface's casing conventions and preserve standard header names.
- Define identifier scope, lifetime, reuse and comparison rules. Preserve opaque values exactly, including leading zeros. Use strings for numeric-looking identifiers when round-tripping as a number would alter them. Apply [authorization](authentication-authorization.md#access-decisions) to all identifiers, including UUIDs.
- For enums, distinguish closed choices from a growing catalog. Specify handling of unrecognized values separately on input and output. Preserve enum numbers in Protobuf and check enum names separately when going through ProtoJSON. See [Protobuf evolution and verification](../contracts/protobuf.md#evolution-and-verification).

## Representation Choices

| Value                  | Define                                                                                                                                                                                                                                                                                    |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Instant                | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html) timestamp with an offset, for example `2026-03-01T09:30:00Z`, or a native timestamp                                                                                                                                               |
| Local date or schedule | Calendar date, local time, relevant IANA zone and policy for ambiguous or skipped times                                                                                                                                                                                                   |
| Duration               | Explicit unit such as `timeoutSeconds`, an agreed duration string or a native duration                                                                                                                                                                                                    |
| Money                  | Currency and integer minor units, or a decimal string with explicit scale and rounding. State whether negatives are allowed. For EUR, 1250 minor units represents 12.50.                                                                                                                  |
| Large integer or ratio | Range, precision and scale. For exact JSON interchange with binary64 readers, use a lossless encoding such as a decimal string for integers outside the safe range from `-9007199254740991` to `9007199254740991`. See [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html#section-6). |
| Text                   | Encoding, normalization, trimming, case sensitivity, size unit and meaningful limits. Distinguish code points from bytes.                                                                                                                                                                 |
| Binary                 | Media type, decoded size and encoding such as [Base64](https://www.rfc-editor.org/rfc/rfc4648.html). For large values assess [file transfer](content-negotiation-and-file-transfer.md#uploads-and-integrity).                                                                             |

## Presence and Structure

Define whether each value is required, nullable or allowed to be empty. Record when defaults are applied and what omission means on reads, creates and updates. For example, in a [merge patch](../protocols/rest.md#writes-and-partial-updates) omitting `note` preserves it, `null` removes it and `""` sets an empty string. Check that serializers and gateways preserve these distinctions.

- Choose an object envelope for sibling metadata, links or related values. An array or scalar can fit a stable single-purpose representation. Bound expansion, nesting and total size according to actual constraints.
- Separate writable, derived and conditionally visible fields. Explain whether omitted response data was unselected, inaccessible or unavailable when consumers need the distinction.
- State how unknown fields are handled in each direction and check [compatibility when adding fields](versioning-compatibility.md#classification). For JSON, use unique object member names and define how to handle duplicate names if encountered. Round-trip relevant cases through the actual encodings and gateways, including omitted values, explicit nulls, unknown enum values and large numbers.
