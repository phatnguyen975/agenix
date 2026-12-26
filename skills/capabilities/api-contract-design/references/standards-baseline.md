# Standards Baseline

## Format Selection

Follow the project's agreed format and edition for existing contracts. For a new contract with no established choice, start with the bundled edition below and verify the features the contract needs with the project's validators, generators and consumers, as applicable. If a required feature is unsupported, record the constraint and resolve the format, edition or design before relying on that feature.

| Format      | Bundled Edition                                                       | Support to Check                                                           |
| ----------- | --------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| OpenAPI     | [3.2.1](https://spec.openapis.org/oas/v3.2.1.html)                    | Schema dialect, reference resolution, operations and media types           |
| AsyncAPI    | [3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) | Channel and reply support, message schema formats and protocol bindings    |
| GraphQL SDL | [September 2026](https://spec.graphql.org/September2026/)             | Schema and operation validation, directives and generated client types     |
| Protobuf    | [Edition 2026](https://protobuf.dev/support/version-support/)         | Edition and feature support in the compiler, plugins and consumer runtimes |

## Standards and Profiles

Track the contract format, API release, payload schema dialect, transport, binding and application profile separately wherever they affect interoperability. For example, an AsyncAPI document version does not determine its Kafka binding version or payload schema dialect. Record the exact versions or revisions in use, their authoritative sources and any support that remains unverified. See the [Kafka binding specification](https://github.com/asyncapi/bindings/blob/master/kafka/README.md).

Check the publication status before adopting a rule and distinguish published specifications, drafts and ecosystem conventions. Verify the options actually implemented by the participants when interoperability depends on them.

- **HTTP.** Check the applicable semantics, caching rules and extensions. For draft fields, record the adopted revision and the exact syntax and behavior clients depend on. See [HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html), [Idempotency-Key](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) and [RateLimit](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/).
- **Security.** Check current guidance for the selected protocol. Record the applicable profile and deployment constraints. See [OAuth 2.0 Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700.html) and [TLS recommendations](https://www.rfc-editor.org/rfc/rfc9325.html).
- **Ecosystem conventions.** Confirm project adoption and peer support before making a convention part of the contract. Specify the parts that affect interoperability. Examples include [Relay connections](https://relay.dev/graphql/connections.htm), [CloudEvents](https://github.com/cloudevents/spec), [Standard Webhooks](https://www.standardwebhooks.com/) and [Google API Improvement Proposals](https://google.aip.dev/).
