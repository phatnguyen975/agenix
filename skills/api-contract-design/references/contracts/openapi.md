# OpenAPI

## Document and References

Follow the project's declared OpenAPI version, reference layout and toolchain. For a new contract targeting 3.2.1, select parts of the [bundled template](../../assets/openapi.yaml) by operation ID or component name. Check the features used against the [OpenAPI 3.2.1 specification](https://spec.openapis.org/oas/v3.2.1.html) or the project's selected version.

- Set `openapi` to the specification version and `info.version` to the document version, alongside `info.title`. In 3.2.1, include at least one of `paths`, `webhooks` or `components`. Explain the API in `info` and place specific guarantees on the operation or schema.
- Keep short `description` values as plain text. Use CommonMark in supported description fields when lists, inline code or links improve readability. In YAML, use a literal block (`|`) for multiline Markdown and preview it in the target documentation tool. OpenAPI 3.2.1 specifies CommonMark 0.27 as the baseline for tools that render rich text. [Rich Text Formatting](https://spec.openapis.org/oas/v3.2.1.html#rich-text-formatting)
- Define server URLs and variable defaults, and check overrides at path and operation level. Resolve external references from their document base and identify a target document by its `$self` URI when present. For a [Schema Object](schema-modeling.md#dialect-and-references), account for any base URI set by `$id`.
- Reuse components where the object permits references. A Reference Object accepts only its defined fields. A Path Item Object with `$ref` leaves the result undefined if a field appears locally and in the referenced object. Verify the assembled description from its entry point, including callback expressions, security names, discriminator mappings and operation links.

## Operations and Parameters

- Match the HTTP method and path. For 3.2 features such as `query` for QUERY and `additionalOperations` for extension methods, verify client and gateway support. Give operations stable, unique `operationId` values and describe preconditions and effects.
- Declare each path variable with the exact name and `required: true`. Check effective parameters by name and location after applying path-level inheritance and operation overrides. For HTTP headers, account for case-insensitive names.
- Use exactly one of `schema` or single-entry `content` per parameter. For schema-based arrays and objects, check `style` and `explode` against an encoded request, such as `?status=PAID&status=SHIPPED` for exploded form style. In 3.2, use a single `in: querystring` parameter with `content` to describe the whole query string. Keep individual query parameters out of both the operation and its path item. [Parameter Locations](https://spec.openapis.org/oas/v3.2.1.html#parameter-locations)
- Describe `Accept` and `Content-Type` through media types and `Authorization` through security schemes. Document [negotiation behavior](../concerns/content-negotiation-and-file-transfer.md#http-negotiation) where applicable. Specify body presence with `requestBody.required` independently from required properties.

## Bodies and Responses

- Define supported media types under `content` with [schemas](schema-modeling.md) and representative examples. For example, `updateOrder` accepts a merge patch whose allowed fields differ from the returned order.
- Select the actual media type for raw bytes. For multipart, define part names or positions, media types, sizes and required parts. See `putOrderAttachment` for named parts in the template.
- Use `encoding` for named parts. For positional multipart in 3.2, use `prefixEncoding` for initial parts, `itemEncoding` for repeated parts or both. Choose named or positional encoding at each level and verify tool support for nested parts. See `MultipartOrderedParts`, `MultipartStreamingImages` and `MultipartNested` in the template.
- Document successful outcomes and known [failures](../concerns/errors.md#http-failures) with descriptions. Quote status keys in YAML. Specific codes override ranges such as `2XX`, and `default` covers otherwise unspecified responses. Omit content where HTTP forbids it.
- Declare headers clients depend on, such as `Location`, `ETag` and `Retry-After`. Check that links point to real operations with compatible parameters and request bodies.
- Use `example` or named `examples` where the object permits them. In 3.2, `dataValue` represents a logical value and `serializedValue` represents its wire encoding. Verify serialization separately from value validation, including record boundaries and terminators for sequential media.

## Security Requirements

Declare mechanisms in `components.securitySchemes` and apply them with `security`. Check the effective policy from the perspective of the receiver of each request. An operation can override a root default with its own array.

- Separate array entries express alternatives. Multiple scheme names in one entry require all of them. For example, `[{OAuth2: ["orders:read"], MutualTLS: []}]` requires both schemes, assuming both are declared in `components.securitySchemes`.
- An empty array removes inherited OpenAPI security requirements. An empty requirement object permits anonymous access as an alternative. For signed webhooks and callbacks, describe signature verification separately when the scheme cannot express it.
- Verify each OAuth flow, endpoint and scope against the selected [authentication profile](../concerns/authentication-authorization.md#credential-choice). Check credential placement and 401 challenges. A scheme declaration alone cannot enforce permissions.

## Streams and Provider Requests

- For sequential media in 3.2, use `itemSchema` for individual records and `schema` when describing the complete content. In the template's `streamOrderEvents` operation, `itemSchema` describes a parsed [SSE event](../protocols/sse.md) with integer `retry` and string `data` when those fields are present. For JSON inside `data`, use `contentMediaType` and `contentSchema` and validate the decoded example. Document the resume header if supported.
- For independent [webhooks](../protocols/webhooks.md), see `orderStatusChangedWebhook`. Use top-level `webhooks` with a named Path Item for each interaction.
- For callbacks tied to an operation, see `createOrder` and `OrderShipped`. Verify the runtime expression such as `{$request.body#/callbackUrl}` against the actual exchange and state what happens if an optional URL is absent. Include how the receiver obtains verification credentials and how the sender handles rejection and redelivery.
- Check request direction, effective security, signature headers, payload, acceptance and retry semantics from the receiver's perspective. Validate the assembled document after extracting shared parts.
