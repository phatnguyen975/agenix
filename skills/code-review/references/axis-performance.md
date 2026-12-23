# Axis: Performance

Assess material changes to latency, throughput, resource use, and scalability. Tie conclusions to the target workload, project budget, or a stated basis for estimating cost. A cost established by source inspection and a measured regression are different evidence.

Report the affected path, credible workload or budget, and measured or reasoned cost. Route exhaustion enabled by inadequate controls on untrusted inputs or actions to [Security](axis-security.md#input-parsing-and-resource-limits).

## Workload and Evidence

- Applicable workloads, data volume and shape, request or job rates, concurrency, client constraints, and SLOs or budgets.
- Comparable candidate and baseline with relevant versions, environment, load, cache conditions, and measurement window.
- Measured latency distribution, throughput, CPU, memory, payload, cost, or bottleneck evidence as appropriate.
- Observed per-unit calls, allocations, or growth bounds when direct measurements are unavailable. State assumptions and unavailable evidence.

## Algorithms and CPU

- Time and space growth with input size and expected concurrency.
- Unnecessary repeated scans, conversion, parsing, sorting, copying, allocations, and invariant work on hot paths.
- Cost of large intermediate objects, oversize batches, and unbounded accumulation. Consider bounded streaming or batching where the change depends on them.
- CPU-bound work blocking latency-sensitive threads, and unnecessary worker startup, communication, or scheduling cost.

## Database and Data Access

- Per-item queries, remote round trips, and N+1 growth. Check pagination, field selection, filtering, deduplication, streaming, and practical bulk access.
- Index fit for actual filter, join, order, and selectivity. Account for write amplification, storage, version-specific semantics, and overlapping indexes.
- Representative plans or measurements for material query changes, including row counts, estimates, sort, spills, and scan cost. [PostgreSQL EXPLAIN ANALYZE](https://www.postgresql.org/docs/current/using-explain.html#USING-EXPLAIN-ANALYZE) executes the statement.
- Production-scale contention, lock duration, long transactions, migration batching, and effects on replication or downstream capacity.

## I/O, Latency, and Capacity

- Blocking I/O, unnecessary serial requests, and expensive serialization or transfer along the critical path.
- Tail latency and saturation under representative load, including bursts and uneven workloads where relevant. Account for time spent connecting, waiting, processing, and transferring.
- Queue depth, bounded concurrency and fan-out, backpressure, cancellation, deadlines, retry amplification, and overload behavior.
- Connection and worker pool reuse, acquisition waits, and total capacity across replicas, processes, and autoscaling.
- Limits for buffers, payloads, workers, disk, descriptors, and downstream dependencies. Confirm scaling signals track the actual bottleneck.
- Cold start, build or deployment artifact size affecting startup, protocol choice, compression, and connection reuse when material.

## Caching and Retained Resources

- Cache value relative to extra hops and read/write ratio. Check layer, cardinality, entry size, eviction, memory ceilings, and hit or miss telemetry.
- Invalidation, bounded staleness, expiry behavior, negative caching, stampedes, and origin fallback.
- Write-behind durability, replay, ordering, and recovery. Refer broken functional freshness to [Implementation](axis-implementation.md#correctness-and-data).
- Retained listeners, tasks, buffers, sessions, files, references, and other resources that accumulate across requests or lifecycle transitions.
- Cross-user or tenant cache exposure belongs to [Security](axis-security.md#a01-broken-access-control).

## Browser and Client Performance

- Initial and interaction-critical JavaScript, route splitting, deferred features, third-party scripts, and dependency size on supported devices and networks.
- Rendering, long lists, layout thrashing, forced layout, expensive paint, and main-thread [long tasks](https://web.dev/articles/optimize-long-tasks) that exceed 50 ms.
- Largest Contentful Paint image discovery and priority, responsive media, dimensions, decoding, and lazy loading of noncritical content. See [Optimize LCP](https://web.dev/articles/optimize-lcp).
- Font requests, preload, fallback metrics, asset caching, navigation lifecycle, and connection hints grounded in the actual critical path.
- Field and lab evidence kept distinct. For [Core Web Vitals](https://web.dev/articles/vitals), the good field thresholds are LCP at most 2.5 s, INP at most 200 ms, and CLS at most 0.1 at the 75th percentile, assessed by device class.
- Browser or runtime details needed to attribute cost, including representative hardware, network, journeys, long-task attribution, field metrics, and bundle analysis.
