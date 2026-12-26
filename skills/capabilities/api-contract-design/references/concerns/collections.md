# Collections

## Pagination

Apply visibility rules before exposing items, counts or continuation signals. Choose a bounded result or pagination based on collection growth and how clients navigate. Document the default and maximum page size, behavior above the limit and the signal for the end of the collection.

| Need                                                | Option                            | Trade-off                                                                                                  |
| --------------------------------------------------- | --------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Page numbers or random access on a small stable set | Offset and limit                  | Deep scans can be costly. Concurrent edits can shift positions.                                            |
| Sequential traversal of a large or changing set     | Cursor over a stable ordering key | Efficient seeking needs a suitable access path. Changes to ordering fields can still skip or repeat items. |
| Reproducible traversal for an export or audit       | Snapshot or version-bound cursor  | Define retention, cost, expiry and restart behavior.                                                       |

- Use a deterministic order with a unique tie-breaker, for example descending creation time then ID. Define how nulls and ties sort and whether traversal reflects live or frozen data.
- Bind opaque cursors to the relevant filters, ordering, snapshot and visibility scope. Specify which arguments may change on later pages, such as page size. Verify token integrity and recheck authorization on every request, including snapshot reads. Define how clients recover from invalid or expired tokens. See [AIP-158](https://google.aip.dev/158) for one pagination convention.
- For HTTP, document parameters, continuation field or [Link](https://www.rfc-editor.org/rfc/rfc8288.html) relations. For example, `GET /orders?limit=20` could return `items` and `nextCursor` with null at the end. Clients should rely on the continuation signal even when a page is short.
- For GraphQL, consider [Relay connections](https://relay.dev/graphql/connections.htm) with opaque cursors for edges and `pageInfo` to signal continuation. For gRPC, a common pairing is `page_size` and `page_token` with `next_page_token`. For streams and messaging, use the protocol's replay position and retention rules. See [SSE reconnect](../protocols/sse.md#reconnect-and-completion) and [broker delivery](../protocols/messaging.md#delivery-and-ordering).

## Selection and Ordering

- Allowlist filter fields, types and operators. Specify repeated parameters, AND/OR behavior, range inclusivity and handling of unknown keys. Bound expression length, nesting and cost. Check actual query feasibility.
- Declare supported sort keys, direction syntax, default order, collation and limits on combined keys. For example, `sort=-createdAt,id` can mean newest first with ascending ID as the tie-breaker.
- For text search, define searchable fields, normalization, ranking and result stability. Use an appropriate [body-bearing search](../protocols/rest.md#methods-and-outcomes) for large or sensitive expressions.
- Define projection and expansion defaults, maximum depth and per-field permissions. Limit expensive counts and facets. State whether counts are exact, approximate or unavailable.
- Walk empty and short pages, ties at a boundary, inserts or updates during traversal, and invalid or expired cursors. Change the filters and visibility scope between requests. Verify that items, counts and links reflect the same authorized set.
