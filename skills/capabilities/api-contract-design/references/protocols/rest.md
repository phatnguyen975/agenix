# REST

## Resources and Identifiers

Model resources from consumer tasks and lifecycle rules. Give each resource a stable URI and define the scope and lifetime of its identifier. Use a collection and item pair such as `/orders` and `/orders/{orderId}` when consumers can address individual members.

- Follow existing URI and property conventions. For a new surface, plural collection nouns and lowercase hyphenated segments work well. Keep trailing slash handling consistent.
- Nest resources when their identity or lifecycle depends on the parent. Prefer a direct link for independently addressable resources and enforce authorization regardless of URI shape. Represent membership as a resource when clients manage it directly, as in `PUT /groups/{id}/members/{userId}`.
- Express a business transition explicitly. For example, `POST /orders/{id}/cancellation` can record a cancellation while keeping the order readable. Define allowed source states, refusal and the effect of repetition.
- Use [collection controls](../concerns/collections.md) for selection and traversal. Keep sensitive filters and credentials out of URIs.

## Methods and Outcomes

Choose the method by its [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2). A safe request asks for no state change, even if processing produces incidental effects such as logging. Idempotency concerns the intended effect of repeating an identical request. The response can change between attempts.

| Method                                                | Intended Use                                                              | Safe | Idempotent by Definition |
| ----------------------------------------------------- | ------------------------------------------------------------------------- | ---- | ------------------------ |
| GET, HEAD                                             | Retrieve a representation or its metadata                                 | Yes  | Yes                      |
| OPTIONS                                               | Discover communication options, including browser preflight               | Yes  | Yes                      |
| [QUERY](https://www.rfc-editor.org/rfc/rfc10008.html) | Read with a request body when supported end to end                        | Yes  | Yes                      |
| PUT                                                   | Create or replace at the target URI                                       | No   | Yes                      |
| DELETE                                                | Remove the association between the URI and its current functionality      | No   | Yes                      |
| POST                                                  | Process a submission, create within a collection or initiate a transition | No   | No                       |
| PATCH                                                 | Apply a patch document atomically                                         | No   | No                       |

- Keep GET inputs in the URI within client and intermediary limits. When a read needs a body and QUERY is unavailable end to end, define a POST search with read-only application behavior and explicit retry and freshness rules.
- Use 200 for a successful response with a representation, 201 for creation and 204 for success without content. Identify a newly created resource with `Location` when its URI differs from the request target. HEAD carries no response content even when the corresponding GET does.
- Use 202 for accepted work whose outcome is pending. Provide a way to observe [completion](../concerns/long-running-bulk-operations.md#job-lifecycle). Distinguish a completed batch containing per-item failures from failure of the request itself.
- Check applicable [HTTP errors](../concerns/errors.md#http-failures), [representation selection](../concerns/content-negotiation-and-file-transfer.md#representations) and [revalidation](../concerns/caching-and-conditional-requests.md#revalidation).

## Writes and Partial Updates

For PUT, define the replacement state, including the effect of omission, defaults and server-managed fields. Make explicit whether an absent resource may be created at the target URI. For writes, define [retry safety](../concerns/idempotency-retries-concurrency.md#duplicate-suppression) separately from [stale write protection](../concerns/caching-and-conditional-requests.md#conditional-writes).

- For PATCH, declare supported media types and how clients discover them, for example through `Accept-Patch`. Authorize each affected path and apply the whole patch atomically. See [RFC 5789](https://www.rfc-editor.org/rfc/rfc5789.html#section-2).
- [JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396.html#section-2) uses `application/merge-patch+json`. In an object patch, `{"note":null}` removes the member and `{}` preserves existing object members. Arrays and other non-object patches replace the target as a whole. Constrain the accepted shape when replacement would be unsafe.
- [JSON Patch](https://www.rfc-editor.org/rfc/rfc6902.html#section-4) uses `application/json-patch+json`. Use ordered `add`, `remove`, `replace`, `move`, `copy` and `test` operations for precise edits. Check source as well as destination permissions. Repeating an array append can duplicate data.
- Send a validator on a successful PUT only if the representation data was saved unchanged and the validator reflects that representation. When the server transforms the content, document how the client obtains the new representation and its validator. See [PUT semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.4).
- Check the contract against the actual method, URI, encoding and outcomes. When using OpenAPI, check the [effective operation](../contracts/openapi.md#operations-and-parameters). Walk a legal update, a forbidden field, a stale version and a retry after a lost response where applicable.
