---
name: api-contract-design
description: Design, revise or review API contracts for network and messaging interfaces. Use when choosing a protocol, specifying what consumers can rely on, or assessing compatibility with existing clients and integrations.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# API Contract Design

## Purpose and Scope

Define what consumers can send, receive and rely on across a network or messaging boundary. The scope includes protocol selection, contract authoring and focused review. Implementation, test generation and internal design without an API effect are outside its scope.

## Inputs

Start with the requirement, proposed change or review question. Identify the affected consumers, providers and contract owners, along with any agreed behavior, protocols, formats and delivery constraints. For a revision or review, gather the relevant contract versions, referenced definitions, examples and available validation tools. Keep the supported baseline, proposed changes and observed behavior distinct.

## Workflow

1. **Set the Scope.** Identify the interactions, the requested deliverable and whether edits are in scope. For a contract owned by another party, record the authoritative source and, when available, the exact version or revision. Compare consumer expectations with documented guarantees and report any gaps. Keep proposed changes separate from the provider definition.
2. **Select Guidance.** Check the project's supported protocols and formats. Follow the [routing guidance](#routing) for each affected interaction. Resolve material questions from project evidence where possible. Ask the relevant owner about remaining decisions and keep the affected work provisional while continuing with the rest.
3. **Model the Exchange.** Trace who initiates it, which data crosses each trust boundary, what changes and how each party recognizes success, failure or an uncertain outcome. Specify applicable inputs, outputs, permissions, limits, ordering and recovery. Derive these rules from confirmed requirements or project evidence and label proposals and open decisions explicitly. For a focused question, follow only the affected behavior and dependencies.
4. **Assess Compatibility.** When a change can affect an existing participant, compare the definition and behavior with the supported baseline. Record any missing baseline or consumer evidence and the conclusions it prevents. Obtain explicit approval before applying a breaking change. Use [Versioning and Compatibility](references/concerns/versioning-compatibility.md) for classification, alternatives and migration.
5. **Prepare the Result.** When edits are in scope, encode the applicable rules in the selected format and document behavior the format cannot express in the relevant description or linked consumer documentation. Preserve unrelated content and keep one editable source for each definition. For an assessment, report findings and recommendations. Apply [Verification](#verification) before delivery.

## Routing

Start with the route that answers the immediate question. For a complete design or review, use the interaction table to find the protocol and format guidance, then select the relevant concerns. Follow additional links only when their subject affects the task.

- **Focused review.** Inspect the affected definition first. For change impact use [Classification](references/concerns/versioning-compatibility.md#classification). For a specific concern, use its row in the second table.
- **Protocol undecided or under review.** Use [Protocol Selection](references/protocols/protocol-selection.md). For a selection-only request, verify feasibility against the requirements and return the recommendation and its trade-offs.
- **Edition, profile, binding or standard in question.** Check what the project's tools and consumers support before adopting a feature. See [Standards Baseline](references/standards-baseline.md).
- **Machine-readable contract.** Follow the project's format and edition, or use the table's default for a new contract. Use a matching template fragment and its dependencies when creating, substantially restructuring or providing a requested example. Replace sample policies and data and remove template instructions. For an unlisted format, use its authoritative definitions and the applicable behavior and concern guidance. Record unsupported or unverified features.

| Interaction and Behavior                                                                                                                                 | Default Format                                     | Template                                |
| -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- | --------------------------------------- |
| [Resource-oriented HTTP](references/protocols/rest.md), [SSE](references/protocols/sse.md) or [webhooks and callbacks](references/protocols/webhooks.md) | [OpenAPI](references/contracts/openapi.md)         | [openapi.yaml](assets/openapi.yaml)     |
| [WebSocket](references/protocols/websocket.md) or [brokered messages](references/protocols/messaging.md)                                                 | [AsyncAPI](references/contracts/asyncapi.md)       | [asyncapi.yaml](assets/asyncapi.yaml)   |
| [gRPC](references/protocols/grpc.md)                                                                                                                     | [Protobuf](references/contracts/protobuf.md)       | [service.proto](assets/service.proto)   |
| [GraphQL](references/protocols/graphql.md)                                                                                                               | [GraphQL SDL](references/contracts/graphql-sdl.md) | [schema.graphql](assets/schema.graphql) |

Use [Schema Modeling](references/contracts/schema-modeling.md) for native OpenAPI and AsyncAPI schemas. For layered interactions, select guidance by the responsibility of each part.

- **GraphQL subscriptions.** Use [GraphQL transport guidance](references/protocols/graphql.md#transport-and-subscriptions) with the chosen [WebSocket](references/protocols/websocket.md#connection-and-identity) or [SSE](references/protocols/sse.md#event-stream) guidance. Load the transport's format guide only if a separate contract for that transport is in scope.
- **Brokered payloads.** Use [AsyncAPI message encodings](references/contracts/asyncapi.md#messages-and-encodings) for the broker contract, then the payload's format guidance. For Protobuf use [standalone message definitions](references/contracts/protobuf.md#services-and-messages). Load gRPC guidance when the interface also has RPCs.
- **Provider-initiated HTTP and gateways.** For webhooks or callbacks in an existing AsyncAPI contract, use [AsyncAPI channels and operations](references/contracts/asyncapi.md#channels-and-operations) and its HTTP binding. For a gRPC gateway, check the native RPC and the [HTTP mapping](references/protocols/grpc.md#streams-and-deployment-boundaries). Load [OpenAPI](references/contracts/openapi.md) for an HTTP contract in that format.

| Decision or Risk                                                             | Guidance                                                                                              |
| ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Value meaning, units, names, presence or precision                           | [Payload Conventions](references/concerns/payload-conventions.md)                                     |
| Failure representation, partial success or client recovery                   | [Errors](references/concerns/errors.md)                                                               |
| Identity, permissions, tenants or credential lifetime                        | [Authentication and Authorization](references/concerns/authentication-authorization.md)               |
| Exposure, untrusted data, sensitive operations, browser or third-party risks | [API Security](references/concerns/api-security.md)                                                   |
| Lists, pagination, search, filtering, sorting or expansion                   | [Collections](references/concerns/collections.md)                                                     |
| Side effects, duplicate delivery, retries or concurrent changes              | [Idempotency, Retries and Concurrency](references/concerns/idempotency-retries-concurrency.md)        |
| Cache reuse, revalidation or HTTP write preconditions                        | [Caching and Conditional Requests](references/concerns/caching-and-conditional-requests.md)           |
| Media types, localization, compression, uploads or downloads                 | [Content Negotiation and File Transfer](references/concerns/content-negotiation-and-file-transfer.md) |
| Jobs, import, export, batches or partial completion                          | [Long-Running and Bulk Operations](references/concerns/long-running-bulk-operations.md)               |
| Shared capacity, abuse, quotas or throttling                                 | [Rate Limiting and Quotas](references/concerns/rate-limiting-quotas.md)                               |
| Latency, size, deadlines, availability or degraded service                   | [Performance and Reliability](references/concerns/performance-and-reliability.md)                     |
| Correlation, tracing, audit or telemetry                                     | [Observability](references/concerns/observability.md)                                                 |
| Change impact, versioning, deprecation or retirement                         | [Versioning and Compatibility](references/concerns/versioning-compatibility.md)                       |

## Outputs

Return the decision, assessment or contract in the response by default, using the requested format and language. For file delivery, use the requested destination, existing contract path or project convention. When creating a contract with a clear project root and no path convention, use a descriptive path under `docs/api-contracts/`. Confirm that any existing file at the destination is the intended revision target before writing, then read back the saved file.

Summarize relevant contract paths or external revisions, design choices and their rationale, consumer impact, verification results and open decisions. For reviews, state the scope even when there are no findings. For each finding, give its severity, location, evidence, impact and a concrete recommendation.

## Verification

- Scale checks to the requested deliverable. Trace applicable success, denial, failure and recovery cases against the requirements. Check effective access, including public exceptions, and confirm that bounds and guarantees have an agreed basis.
- Resolve affected references and imports. When authoring, include representative examples of inputs and outcomes where supported. Check examples against the schema and documented behavior of the relevant operations or messages. Use synthetic data and omit secrets, sensitive personal data and private infrastructure details.
- Run the project's applicable parsers, validators, linters and compatibility checks. When editing, confirm that the diff matches the assessed changes and check affected dependent contracts. Correct issues within the authorized scope and repeat the relevant checks.
- Report commands and outcomes, manual checks, warnings and gaps separately. Where tools are unavailable, walk the relevant reference checks and identify what remains unverified. Keep the result provisional when a required check or material decision is unresolved. Parsing alone cannot establish conformance, and contract checks cannot establish runtime behavior.
