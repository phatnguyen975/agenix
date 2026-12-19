# Document Sharding

## Choose a Shard Key

Start from the approved topology and the distribution need for each collection. Compare candidate keys using query targeting, cardinality, value frequency, write concentration, monotonic growth, and tenant skew. High cardinality by itself may leave a hot value or range. Identify expected broadcast queries and operational limits before selecting a key. [MongoDB Choose a Shard Key](https://www.mongodb.com/docs/manual/core/sharding-choose-a-shard-key/)

| Strategy | Trade-Off                                                                                                                        |
| -------- | -------------------------------------------------------------------------------------------------------------------------------- |
| Ranged   | Can target queries using range keys. Check hot chunks when writes use monotonic values or values concentrated in a narrow range. |
| Hashed   | Can spread distinct ascending values. Check loss of range targeting and concentration on identical values.                       |

Either strategy can use a compound key, and MongoDB compound hashed keys use one hashed field. A ranged key such as `{ tenantId: 1, accountId: 1 }` is a candidate for tenant-scoped account operations. Check whether a hot tenant can still overload the range, whether common queries supply an adequate prefix, and which business keys remain enforceable. [MongoDB Hashed Sharding](https://www.mongodb.com/docs/manual/core/hashed-sharding/)

## Uniqueness and Identity

For a ranged MongoDB sharded collection, enforce cluster-wide uniqueness with a compatible index on the shard key or with the complete shard key as its prefix. Check simple collation, existing unique keys and the restriction against unique hashed indexes. If `_id` is not the shard key, the default `_id` index enforces uniqueness on each shard. Use a globally unique generation strategy or another compatible design when references depend on global identity. [MongoDB Maintain Uniqueness in Sharded Clusters](https://www.mongodb.com/docs/manual/tutorial/maintain-uniqueness-in-sharded-clusters/)

Evaluate any business key that cannot use the full shard key as a prefix. For example, with a shard key of `(tenantId, accountId)`, a unique index on `(tenantId, accountId, externalId)` would allow the same external ID in two accounts of one tenant. Choose a compatible shard key or use a separate collection that reserves the exact required key. If the rule must hold at commit, make reservation and the business write atomic, and account for retry, release, and restoration. [MongoDB Unique Constraints on Arbitrary Fields](https://www.mongodb.com/docs/manual/tutorial/unique-constraints-on-arbitrary-fields/)

Check the [partial index restrictions](indexing.md#check-partial-and-sparse-eligibility) for the shard-key index and other proposed indexes. Ensure the source of tie-breakers and reference IDs has the required scope across the shards a query can reach. For special collection types, verify [Time-Series Compatibility](time-series.md#check-compatibility) or the corresponding target documentation.
