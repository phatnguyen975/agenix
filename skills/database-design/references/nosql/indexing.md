# Document Indexing

## Evaluate the Access Path

Use material filters, sort, result shape, joins and pagination, as well as uniqueness and lifecycle requirements. Compare the expected selectivity and cardinality with collection size, write cost and competing indexes. A scan can be acceptable when a collection is small or a large portion of it must be returned. For a paginated list, use a stable tie-breaker when the chosen cursor order can have duplicates.

For MongoDB compound indexes, start with equality fields and test the consequences of putting sort fields before or after a selective range field. An index with a usable leading prefix can serve several operations, subject to actual sort, collation and filter requirements. A candidate for a tenant-scoped list sorted newest first is `(tenantId, status, createdAt DESC, _id DESC)` when it filters for one status and `_id` gives a stable order among ties. Justify any additional prefix index by a difference in coverage, options, or measured benefit. [MongoDB Equality, Sort, Range Guideline](https://www.mongodb.com/docs/manual/tutorial/equality-sort-range-guideline/)

For a lookup, check the foreign collection's index and which predicates the actual pipeline can use. In MongoDB, an equality `$lookup` can benefit from a supporting foreign-field index, and pipeline expressions have additional eligibility restrictions. [MongoDB Lookup Performance](https://www.mongodb.com/docs/manual/reference/operator/aggregation/lookup/#performance-considerations)

## Check Uniqueness and Array Semantics

Define the scope of the key, including tenant, state, collation, null, and missing fields. A non-sparse MongoDB single-field unique index represents null and missing as the same index key. Compound keys enforce uniqueness of the full indexed combination, while a partial unique index applies only to the documents selected by its filter. See [Sharded Uniqueness and Identity](sharding.md#uniqueness-and-identity) when a collection is sharded. [MongoDB Unique Indexes](https://www.mongodb.com/docs/manual/core/index-unique/)

A unique multikey index enforces uniqueness across separate documents and may allow repeated keys inside an individual document. For uniqueness within an embedded array, use [document validation or an atomic write](validation.md#validate-shape-and-values) to enforce the intended key. [MongoDB Multikey Indexes](https://www.mongodb.com/docs/manual/core/indexes/index-types/index-multikey/)

## Match Fields in Arrays

A MongoDB compound multikey index cannot include two independent array fields in one document. Several indexed paths can share the same array of embedded documents. For example, to find orders containing an item with a given SKU and minimum quantity on that same item, use `$elemMatch` on `items` and check index bounds for `items.sku` and `items.quantity`. Verify the query against a document where one element matches the SKU and another matches the quantity. [MongoDB Multikey Indexes](https://www.mongodb.com/docs/manual/core/indexes/index-types/index-multikey/) · [MongoDB Multikey Bounds](https://www.mongodb.com/docs/manual/core/indexes/index-types/index-multikey/multikey-index-bounds/)

## Check Partial and Sparse Eligibility

For a partial index, verify that the query implies its filter and consider missing fields and explicit nulls separately. For an optional scalar business key, use shape validation to keep the key scalar and a compatible filter to select the documents that should reserve it. For an active-only key, check whether restoring an archived document can conflict. MongoDB `_id` and shard-key indexes cannot be partial. [MongoDB Partial Indexes](https://www.mongodb.com/docs/manual/core/index-partial/)

A MongoDB single-field sparse index skips documents missing the field and includes documents explicitly set to null. Check the actual field-presence rule and index behavior before choosing sparse or partial uniqueness. [MongoDB Sparse Indexes](https://www.mongodb.com/docs/manual/core/index-sparse/)

## Select Specialized Indexes

| Kind                   | Decision                                                                                                                                                                                                  |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| TTL                    | Use supported date and expiry rules when asynchronous expiry fits. See [Expire Documents](data-lifecycle.md#expire-documents).                                                                            |
| Geospatial             | Match the target's geometry and operator support. MongoDB GeoJSON uses longitude, then latitude.                                                                                                          |
| Hashed                 | Consider it for supported equality or sharding cases. Inspect trade-offs with range access and uniqueness.                                                                                                |
| Text, Search or Vector | Verify the capability, service tier and supported query operations. For vector search, confirm dimensions, distance metric and filters. MongoDB text indexes and MongoDB Search have different contracts. |

For a specialized collection, check whether the selected key and index properties are supported. Use [Time-Series Compatibility](time-series.md#check-compatibility) for native time series and [Sharding](sharding.md) for a sharded target. [MongoDB Index Types](https://www.mongodb.com/docs/manual/core/indexes/index-types/)

## Validate Index Benefits

Record keys and options, supported operations or rules, expected effect, and cost. For a performance result, compare execution plans or measurements using representative data. In MongoDB, use execution statistics such as documents and keys examined, results returned, and sort stages to assess an access path. [MongoDB Explain Results](https://www.mongodb.com/docs/manual/reference/explain-results/)
