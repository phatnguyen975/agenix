# Long-Running and Bulk Operations

## Job Lifecycle

Use a job when work may outlast the request deadline or needs independent tracking. Define its owner, stable identifier, states, allowed transitions and terminal outcomes. Make clear which response confirms acceptance and which reports completion.

1. **Start.** Document which checks can reject the initial request and which run after acceptance. For example, `POST /exports` can return 202 with `Location: /operations/op_7` as a status URI. Define [duplicate handling](idempotency-retries-concurrency.md#duplicate-suppression) so a lost response can be reconciled without unintentionally starting another job.
2. **Observe.** Define polling intervals or notification behavior, how a consumer recognizes a terminal state and whether progress is approximate. A successful status request can report a failed job. Correlate stream events, messages or callbacks by job ID and define how to recover after missed updates.
3. **Cancel.** Specify who may request cancellation, when it takes effect and what happens if completion wins the race. Describe any committed work, compensation and the final visible state.
4. **Finish.** State the result or error shape, timeout policy and permissions to inspect the job and fetch the result. For imports, identify the finalized input and explain any partial failures. For exports, specify [download access and expiry](content-negotiation-and-file-transfer.md#downloads-and-ranges).
5. **Expire.** Set retention for the status record, result and retry key separately. Define the response for a missing or expired record, whether results can be recovered and when resubmission starts a new job.

For GraphQL a mutation can return a job queried by ID. For gRPC, consider the [long-running operation pattern](https://google.aip.dev/151) when clients need durable tracking beyond one call. For messaging, distinguish delivery acknowledgement from job acceptance and completion. Correlate business outcomes with the originating command and define how to recover if a notification is lost.

## Batch Results

- Specify item and byte limits, ordering, handling of duplicate items and authorization per item. Define whether a failure rejects the entire batch or permits partial completion. A batch of individually valid requests can still violate a shared invariant.
- In an atomic batch, describe validation failures and the effects of an abort. In a partial batch, associate each outcome with a stable client identifier or documented index. Distinguish rejected, committed and unprocessed items from rejection of the batch request itself.
- Define the scope of [deduplication](idempotency-retries-concurrency.md#duplicate-suppression) for batch and item retries. For example, after `a1` succeeds and `a2` is rejected, specify whether callers correct and submit `a2` separately or replay the original batch to retrieve its recorded result.
- Verify an oversized batch, mixed permissions, a failure after partial commitment and a lost response. Check the observable result and duplicate protection at both batch and item level.
