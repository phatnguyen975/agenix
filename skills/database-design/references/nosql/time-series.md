# Document Time Series

## Evaluate the Collection Type

Consider native time series for append-oriented measurements read in time ranges and grouped by stable metadata. Compare it with an ordinary collection or a [bounded bucket pattern](design-patterns.md#bound-large-related-sets). Required operations decide suitability. If the modeled behavior depends on a feature the specialized collection lacks, use a supported representation or redesign the operation with the caller's agreement. [MongoDB Time-Series Best Practices](https://www.mongodb.com/docs/manual/core/timeseries/timeseries-best-practices/)

## Define the Collection Options

For MongoDB, record the `timeField` as a BSON date, optional `metaField`, and suitable granularity or bucket span. Include the time precision, late-arrival behavior, metadata stability, and expected group cardinality. MongoDB sets the time and metadata field names at creation and allows the configured bucket span to increase, subject to version rules. Verify the selected settings against the target documentation. [MongoDB Time-Series Limitations](https://www.mongodb.com/docs/manual/core/timeseries/timeseries-limitations/)

MongoDB time-series expiration uses the bucket's upper time boundary and runs asynchronously. Set collection-level retention from the confirmed policy, and use a logical visibility check if older measurements must disappear from reads at an exact threshold. From MongoDB 7.0, the `timeField` can have a partial TTL index with a filter on the `metaField`, subject to the target version. When both apply, the shorter applicable retention wins. [MongoDB Time-Series Automatic Removal](https://www.mongodb.com/docs/manual/core/timeseries/timeseries-automatic-removal/) · [MongoDB TTL Indexes](https://www.mongodb.com/docs/manual/core/index-ttl/)

## Check Compatibility

Check the target version for the following MongoDB restrictions before committing to the collection type. A write-path validation strategy must cover the same inputs when the engine cannot supply the intended shape guarantee. [MongoDB Time-Series Limitations](https://www.mongodb.com/docs/manual/core/timeseries/timeseries-limitations/)

| Concern                    | Constraint to Check                                                                                                                                                                                                                                        |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Document Bound             | Time-series collections have a 4 MB document limit. Bound each measurement and distinguish document size from server bucket limits.                                                                                                                        |
| Validation and Integration | Schema validation, change streams, and client-side field-level encryption are unsupported. `$merge` can use time series as a source but cannot write into one. Check supported alternatives where the design requires these capabilities.                  |
| Writes and Transactions    | Multi-document transactions can read the collection but cannot write it. Ordinary updates can only match and modify `metaField`, use update operators and multi-update behavior, and cannot upsert.                                                        |
| Indexes                    | There is no default `_id` index, unique indexes are unsupported, and some index types require metadata or have other limits.                                                                                                                               |
| Sharding                   | Eligible key fields are restricted to metadata or its subfields and, in supported versions, the time field. MongoDB deprecates the time field in the shard key starting in 8.0. Check administration support and account for the absence of zone sharding. |
