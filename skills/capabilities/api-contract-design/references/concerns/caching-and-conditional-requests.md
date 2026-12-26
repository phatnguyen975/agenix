# Caching and Conditional Requests

## Cache Policy

Decide which representations may be stored, by whom and for how long. Define freshness, invalidation and any permitted stale use for HTTP caches. Specify keys and invalidation separately for application caches. See [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html).

| Directive         | Effect on Response Reuse                                                                |
| ----------------- | --------------------------------------------------------------------------------------- |
| `max-age=N`       | Freshness lifetime in seconds for caches                                                |
| `s-maxage=N`      | Overrides `max-age` and `Expires` in shared caches and requires revalidation once stale |
| `private`         | Unqualified directive prevents shared storage                                           |
| `public`          | Explicitly permits sharing where otherwise restricted, subject to other cache rules     |
| `no-cache`        | Unqualified directive requires successful validation before reuse                       |
| `no-store`        | Instructs caches to avoid storage                                                       |
| `must-revalidate` | Prevents reuse of a stale response without successful validation                        |

- Use `private` when a personalized response may be stored by a private cache, and add `no-cache` if every reuse needs a fresh access check. Use `no-store` when storage is inappropriate. Enable shared caching of authenticated responses only with explicit permission and verified isolation. Test cache reuse after a caller or their permissions change.
- Use `Vary` for request headers that select the representation, such as `Accept`, `Accept-Encoding`, language or version headers, and for reflected origins where applicable. Verify that cache keys and strong validators distinguish representations with different encoded content.
- Identify cached collections, aggregates or related URIs affected by a write and define how they are refreshed or invalidated. HTTP invalidation of the write target alone may leave related reads stale.
- If using [stale extensions](https://www.rfc-editor.org/rfc/rfc5861.html), bound staleness during background validation or failure. Verify that clients can tolerate old values and intermediaries implement the selected policy.

## Revalidation

Return an `ETag` for the selected representation or `Last-Modified` where timestamp resolution suffices. For GET and HEAD, authorize the request and evaluate `If-None-Match` with weak comparison, giving it precedence over `If-Modified-Since`. Return 304 without content when the condition indicates an unchanged representation. Include the applicable validators and caching metadata, such as `ETag` and `Vary` from the corresponding 200 response.

## Conditional Writes

- Define which representation or version a write depends on. `If-Match` uses strong comparison, so a weak tag cannot satisfy it. For creation at a known target URI, `If-None-Match: *` prevents overwriting an existing representation at that URI. See [HTTP conditional requests](https://www.rfc-editor.org/rfc/rfc9110.html#section-13).
- For example, a client reads `ETag: "4"` and sends `If-Match: "4"` on PATCH. If another writer has advanced the version, reject the stale mutation with 412. Use 428 when the required precondition was omitted. See [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.html#section-3).
- Keep the precondition check and write atomic. For a stale write, describe how to refetch, merge and submit a new intent. For a lost reply after a possible commit, follow the [duplicate policy](idempotency-retries-concurrency.md#concurrent-writers) before advising any retry.
