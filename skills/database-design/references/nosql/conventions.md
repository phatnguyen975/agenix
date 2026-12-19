# Document Conventions

## Define Names and Identity

Follow the project's naming convention. For a new convention, use stable domain terms, such as plural collection names and consistent `camelCase` field paths in MongoDB. Avoid characters with special field-path semantics unless the target engine and tooling explicitly support their intended use. Use names that distinguish units, reference roles, calendar dates, and instants. [MongoDB Field Name Restrictions](https://www.mongodb.com/docs/manual/core/document/#field-name-restrictions)

Choose identifier types and generation points from the required scope and interoperability. An ordinary MongoDB collection uses an immutable `_id`, and a driver or server can supply an `ObjectId` when the writer omits it. A UUID or a stable domain key can suit application-assigned identity where its generation and serialization are defined. Keep the type consistent across stored references and interfaces, and check [Uniqueness and Identity](sharding.md#uniqueness-and-identity) when the collection is sharded. [MongoDB Documents](https://www.mongodb.com/docs/manual/core/document/)

## Represent Domain Values

Use the target engine's actual types and its driver's serialization rules. Preserve units, precision and the meaning of null or absence. These MongoDB examples use BSON type names or domain representations. [MongoDB BSON Types](https://www.mongodb.com/docs/manual/reference/bson-types/)

| Meaning                   | Representation and Decision                                                                                                                                                                                             |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Text and Closed Values    | Use strings with documented normalization and comparison rules. Use a stable value set or a discriminator when variants share a collection.                                                                             |
| Number or Money           | Select BSON `int` (32-bit), `long` (64-bit), `double` for approximate values, or `decimal` (Decimal128) for exact decimal representation. Use exact representations for money and specify currency, scale and rounding. |
| Boolean                   | Use BSON `bool` for independent yes-or-no facts. Use explicit domain states for mutually exclusive lifecycle stages.                                                                                                    |
| Instant and Calendar Date | Use BSON `date` for instants. For date-only values use a canonical representation such as `YYYY-MM-DD`. Store local schedules with their time and IANA timezone when local-time rules matter.                           |
| Nested Values             | Use objects for one structured value and arrays for ordered or repeated values, with documented growth bounds and consistent types.                                                                                     |
| Binary or Geospatial      | Use `binData` for suitably sized binary content and the target's supported geometry format, such as GeoJSON for MongoDB.                                                                                                |

Define when a field is required, conditionally present, missing, explicitly null, or empty. In MongoDB, a field-exists check includes a field whose value is null. Test missing and null behavior against actual selectors, [validation rules](validation.md#validate-shape-and-values), and [unique indexes](indexing.md#check-uniqueness-and-array-semantics). [MongoDB Field Existence](https://www.mongodb.com/docs/manual/reference/operator/query/exists/)

For a representative document, use synthetic values in a named serialization, such as Extended JSON or shell syntax. Make stored types explicit where a plain JSON value would lose the distinction, such as an ObjectId or the difference between a BSON `int` and `long`. Check how the caller's driver writes and reads each required type. [MongoDB Extended JSON](https://www.mongodb.com/docs/manual/reference/mongodb-extended-json/)
