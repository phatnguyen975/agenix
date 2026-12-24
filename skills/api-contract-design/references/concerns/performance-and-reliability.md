# Performance and Reliability

## Interaction Cost

Estimate calls, bytes, peak concurrency and work per consumer action. Use observed or expected volumes and payload sizes to identify fan-out, repeated lookups and likely bottlenecks. Label estimates and compare options against the consumer's latency, throughput and reliability needs.

| Evidence                           | Consider                                                                                                      | Check                                          |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| A list forces one request per item | Bounded expansion, projection or batch read                                                                   | Authorization, duplication and per-item errors |
| Results outgrow a response         | [Pagination](collections.md#pagination), streaming or [export](long-running-bulk-operations.md#job-lifecycle) | Time to first result, consistency and restart  |
| Repeated unchanged reads           | [Revalidation](caching-and-conditional-requests.md#revalidation)                                              | Freshness, shared isolation and invalidation   |
| Transfer dominates latency         | [Compression or alternate representation](content-negotiation-and-file-transfer.md#representations)           | CPU, client support, size and disclosure risk  |
| Work varies by query or subscriber | [Cost limits](rate-limiting-quotas.md#limit-policy) and bounded queues                                        | Fairness, backlog and slow-client behavior     |

## Deadlines and Failure Behavior

- Allocate the end-to-end budget to connection setup, queuing, processing, downstream calls, transfer and [retry delays](idempotency-retries-concurrency.md#retry-decisions). Use the remaining deadline for downstream work where the stack supports it. Move work that needs separate tracking to the [job lifecycle](long-running-bulk-operations.md#job-lifecycle).
- Define client timeouts, service limits and cancellation behavior. Distinguish connection idle timeout, heartbeat interval and maximum stream lifetime. For a timed-out write, document the [recovery path](idempotency-retries-concurrency.md#retry-decisions) for effects that may already have committed.
- Define what clients get under overload or dependency failure. If partial or stale data is acceptable, mark it and document which guarantees still hold. Bound buffering, define what can be rejected or dropped, and state how clients detect a gap and recover.
- Where clients depend on readiness or shutdown signals, specify refusal of new work and treatment of in-flight calls. Keep internal resilience mechanisms in the service design.

## Service Objectives

Use agreed objectives and define measurement start and end, traffic conditions, window and qualifying outcomes. For latency, choose the relevant interval, such as a complete read response, time to first stream item or elapsed time from event publication to processing. For availability, define eligible interactions and which outcomes count as successful. Distinguish measured baselines, targets and binding commitments.

Check typical load, expected peaks, slow dependencies, saturation and recovery. Identify the [signals](observability.md#measurement-and-audit) needed to verify each commitment. Record missing measurements or unresolved targets explicitly.
