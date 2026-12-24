# Content Negotiation and File Transfer

## Representations

Define the payload format and encoding on each side of the exchange. For messaging and framed streams, specify how peers select or identify the message type and encoding and what happens when a peer cannot decode it. Verify that the selected transport, serializer and schema agree. See [AsyncAPI message encodings](../contracts/asyncapi.md#messages-and-encodings) and [WebSocket message design](../protocols/websocket.md#messages-and-flow-control).

### HTTP Negotiation

- List the media types an operation accepts and produces. Define variant selection, defaults and what happens when the client and server cannot agree. See [HTTP negotiation](https://www.rfc-editor.org/rfc/rfc9110.html#section-12).
- `Content-Type` identifies the media type of the representation. Validate the content against that declaration. Use 415 for an unsupported input type or coding, and 406 when the response cannot meet a strictly enforced `Accept` preference.
- Define how the server selects a variant when the client sends preferences, weights or wildcards. Report the selected media type, language and coding as applicable.
- Use `Accept-Encoding` for coding preferences and `Content-Encoding` for the coding applied to the content. Check whether compression exposes secrets when responses mix sensitive and untrusted values.
- For localized content, specify supported language tags, `Accept-Language` handling and the selected `Content-Language`. Keep identifiers, time values, error codes and quantities machine-readable across locales.
- Align [cache variation](caching-and-conditional-requests.md#cache-policy) with selection headers. Verify [OpenAPI media types](../contracts/openapi.md#bodies-and-responses) with representative encoded bodies and headers.

## Uploads and Integrity

- Choose a raw body for a single representation, multipart for related parts or a staged upload for resumable transfers. Define required parts, repeated names, per-part encoding and maximum individual and total sizes.
- Scope staged access to the authorized resource, method and expiry. Treat signed URLs as credentials and verify content type and size when accepting or finalizing the upload. Define the offset or part identifier, what happens on duplicate or out-of-order chunks, and how clients finalize, cancel or resume. State when the asset becomes visible and when abandoned uploads expire.
- Check declared type, file signature and content using appropriate parsers. Bound decompression and archive expansion, sanitize filenames and paths, isolate storage and define scanning or quarantine where needed. See [OWASP file upload guidance](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html).
- For integrity checks, specify the algorithm, which bytes are covered and how the result is encoded. Use a trusted channel or signature for the expected digest when consumers also need to verify origin. For a chunked RPC, define per-message and total limits and the outcome after partial transfer. For an [import job](long-running-bulk-operations.md#job-lifecycle), identify the finalized upload it uses.

## Downloads and Ranges

Define access checks, lifetime and the payload format. For HTTP downloads, declare `Content-Type` and safe `Content-Disposition` filenames when applicable. For resumable downloads, define how a client detects a changed artifact and interprets offsets. See [RFC 9110 range requests](https://www.rfc-editor.org/rfc/rfc9110.html#section-14).

- For HTTP, advertise `Accept-Ranges: bytes` when it helps clients discover support. Ranges refer to the selected representation's bytes after any content coding has been applied. Check that intermediaries and client libraries preserve the intended range behavior.
- When honoring a single range, return 206 with `Content-Range`. For multiple parts, use `multipart/byteranges` with `Content-Range` in each part. For an unsatisfiable byte range returned as 416, include the current representation length when known, for example `Content-Range: bytes */1234`.
- A server can ignore a range and send the full representation. For `If-Range`, prefer a strong ETag and use a date only when no ETag is available and the date is a strong validator. Restart from the full body when a 200 replaces the expected 206. Verify the validator before joining ranges.
- Walk interrupted transfer, changed content, expired access, invalid ranges and authorization loss. Check how clients safely restart.
