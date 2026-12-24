# Schema Modeling

## Dialect and References

Identify the host format and effective schema dialect before selecting keywords. [OpenAPI 3.2](openapi.md#document-and-references) uses an OAS dialect based on [JSON Schema 2020-12](https://json-schema.org/draft/2020-12) by default. Check any document-level `jsonSchemaDialect` or root Schema Object's `$schema` declaration. The [AsyncAPI 3.1 native schema](asyncapi.md#messages-and-encodings) extends draft-07, and other AsyncAPI payload schema formats follow the rules of their declared language.

| Decision                           | OpenAPI Default                                            | AsyncAPI Native                                                                             |
| ---------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| Local schema definitions           | `$defs`                                                    | `definitions`                                                                               |
| Positional arrays                  | `prefixItems` and `items`                                  | Array-valued `items` and `additionalItems`                                                  |
| Constraints beside a schema `$ref` | Evaluated with the reference                               | Draft-07 ignores sibling keywords. Put additional constraints in a separate `allOf` branch. |
| Closing a composed object          | `unevaluatedProperties: false` at the composition boundary | Declare all allowed properties together before closing                                      |
| Discriminator                      | Object containing `propertyName` and optional mapping      | String naming the discriminating property                                                   |

Keep one definition for each shared meaning and constraint set. Resolve relative references against the correct base. When using JSON Pointer, escape `~` as `~0` and `/` as `~1` within each path segment. Check the assembled contract from its entry point, including any external schemas.

## Values and Presence

- Choose types and constraints from [value semantics](../concerns/payload-conventions.md). Use `enum` for closed sets and `const` for fixed values. Declare bounds with `minimum`, `maximum`, exclusive limits or `multipleOf` where appropriate.
- For text, declare meaningful length limits and use interoperable regular expressions. Anchor `pattern` when the whole value must match. Confirm whether `format` is asserted by the chosen validator and dialect. Test decoded content independently of annotations such as `contentEncoding`, `contentMediaType` and, where supported, `contentSchema`.
- For arrays, constrain item type, count and any uniqueness requirement. For dictionaries, constrain key names, values and size. Bound depth and total encoded size separately when schema limits cannot express them.
- `required` controls whether an object member must appear. `type: [string, "null"]` permits an explicit null for that member. Document which layer, if any, applies an annotated `default`. Test omission, null, empty values and defaults with the actual serializer or client.
- Use distinct write and read models when writable or required fields differ. `readOnly` and `writeOnly` are annotations. Enforce field permissions separately. Choose whether to reject or safely ignore unknown inputs and assess the [effect of new outputs](../concerns/versioning-compatibility.md#classification).

## Composition and Examples

Use `allOf` when every branch must hold, `anyOf` for at least one match and `oneOf` for exactly one. Use `not` or conditional schemas for genuine exclusions or dependencies. A discriminator cannot make overlapping alternatives exclusive. For example, these two variants require distinct tags.

```yaml
oneOf:
  - type: object
    required: [kind, url]
    properties:
      kind: { const: link }
      url: { type: string, format: uri }
  - type: object
    required: [kind, text]
    properties:
      kind: { const: inline }
      text: { type: string, minLength: 1 }
```

- Verify each branch with valid, missing and conflicting tags. Use `required` in an `if` schema when the condition should apply only if the tested property is present. A `properties` constraint alone can succeed when that property is absent.
- Check `additionalProperties: false` against properties declared in that same schema. A closed base can reject an extension even if another branch defines its fields. See `TaxedAmount` in the [OpenAPI template](../../assets/openapi.yaml) for closure at the composed boundary.
- Validate examples against the resolved schema in the appropriate request or response context. Include boundary values, unknown fields and instances that match zero or multiple `oneOf` branches. Check serialization and business constraints separately where the schema cannot express them.
