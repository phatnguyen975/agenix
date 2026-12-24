# Webhooks and Callbacks

## Destination and Ownership

Identify who initiates delivery, who hosts the endpoint and how its address is established. Distinguish a callback tied to one operation from notifications configured independently. For a machine-readable definition, document [OpenAPI provider requests](../contracts/openapi.md#streams-and-provider-requests) or use the project's [AsyncAPI perspective](../contracts/asyncapi.md#channels-and-operations) with a supported HTTP binding.

- For a supplied callback URL, bind it to the authorized request and define when it expires. Identify how the receiver obtains verification credentials and what happens if delivery is optional. Apply [destination controls](../concerns/api-security.md#outbound-requests) when accepting and using the URL.
- For managed subscriptions, define permitted event filters, endpoint verification, lifecycle, secret distribution, rotation and revocation. State who may inspect delivery history, test an endpoint, redeliver or re-enable it. A fixed integration can configure these out of band.
- Define event type, stable identity, schema version, creation time and payload. Choose a state snapshot when the receiver needs the original values, or a reference when it can retrieve current state. Use a sequence or resource version when ordering matters.

## Authenticity and Replay

Choose an agreed authentication profile over HTTPS. Document the exact signed bytes, algorithm, key selection, timestamp units and tolerance, signature encoding and rotation overlap. Keep keys isolated per trust relationship and exclude them from URLs, examples and delivery logs.

For the [Standard Webhooks](https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md) symmetric profile, use the following checks. Apply the provider's own verified profile when it differs.

1. Preserve the original request body bytes. Read `webhook-id`, `webhook-timestamp` in Unix seconds and `webhook-signature`. The timestamp is for the delivery attempt and the message ID stays stable across retries.
2. Use a maintained verifier that checks the timestamp against the agreed window and validates the signature for the exact sequence of ID, period, timestamp, period and raw body. The symmetric profile uses HMAC-SHA256 with the Base64-decoded bytes after `whsec_`. Verify supported `v1,` Base64 signatures in constant time against active keys. During rotation, document overlap and whether the sender includes multiple signatures.
3. After verification, validate the payload and subscription scope. Use the stable message ID with the sender or subscription scope where needed for [duplicate suppression](../concerns/idempotency-retries-concurrency.md#duplicate-suppression). Size the deduplication window for the delivery or replay period the contract promises.

## Acknowledgement and Recovery

Define the method, media type, maximum body, response deadline and acknowledgement statuses. If processing is asynchronous, acknowledge after durable acceptance, including a duplicate the receiver already accepted. Define retryable failures and an expiry or attempt limit, and honor any agreed [backoff hints](../concerns/rate-limiting-quotas.md#http-signals). Report permanent failures such as invalid payloads or rejected signatures through the agreed channel.

- Account for lost acknowledgements, repeated deliveries and out-of-order events. Distinguish message identity from attempt metadata. Specify the receiver's reconciliation path when delivery or replay is incomplete.
- Isolate slow subscribers, bound delivery rate and backoff, and define notification and recovery for disabled endpoints when applicable. State whether redirects are rejected.
- Walk an invalid signature, a delayed retry during key rotation and a duplicate after successful processing. Check that an acknowledged event survives worker failure and that new event types follow the agreed [evolution policy](../concerns/versioning-compatibility.md#classification).
