# Document Validation

## Validate Shape and Values

Apply the engine's supported validation for document shape and field values. For MongoDB, use `$jsonSchema` for required fields, compatible BSON types, ranges, enums, nested shapes, and array bounds. Use closed objects only when needed and enumerate every allowed field, including the generated `_id` at the document root. Explicitly allow null where accepted and distinguish it from an absent field. [MongoDB JSON Schema Validation](https://www.mongodb.com/docs/manual/core/schema-validation/specify-json-schema/) · [JSON Schema Tips](https://www.mongodb.com/docs/manual/core/schema-validation/specify-json-schema/json-schema-tips/)

For known variants, use a discriminator and verify that a document satisfies only its intended schema when using `oneOf`. Enforce confirmed embedded array bounds with `maxItems` when applicable, and account for concurrent writes if the limit is enforced on a trusted path. Use supported query expressions such as `$expr` for same-document comparisons, for example `endAt > startAt`. Where the collection type lacks validation, specify a trusted input path and cover every writer, import and background job. [MongoDB Query Expression Validation](https://www.mongodb.com/docs/manual/core/schema-validation/specify-query-expression-rules/) · [Time-Series Compatibility](time-series.md#check-compatibility)

A whole-item uniqueness check treats embedded objects with different values as different items. When the rule is uniqueness by an element's business key, check the set of projected keys against the element count or implement an atomic write that enforces the same condition. [MongoDB Unique Indexes and Schema Validation](https://www.mongodb.com/docs/manual/tutorial/unique-indexes-schema-validation/)

## Reject Invalid Writes

For a new MongoDB collection with an enforceable shape, use `strict` validation and reject invalid writes with `error` unless a different guarantee is explicitly justified. MongoDB 8.1+ also offers `errorAndLog`, so check logging exposure and target-version support when it is selected. Review the effective privileges of every writer and reserve any validation bypass privilege for explicitly authorized paths. [MongoDB Validation Actions](https://www.mongodb.com/docs/manual/core/schema-validation/handle-invalid-documents/) · [MongoDB Validation Privileges](https://www.mongodb.com/docs/manual/core/schema-validation/bypass-document-validation/)

When reusing a collection, confirm its effective validator and whether persisted documents satisfy it. MongoDB `strict` checks inserts and updates without retroactively checking all stored documents, `moderate` can allow updates to previously invalid documents, and `warn` records violations while allowing invalid writes. Record any gap that affects the new model's assumptions. [MongoDB Validation Levels](https://www.mongodb.com/docs/manual/core/schema-validation/specify-validation-level/) · [Validation Actions](https://www.mongodb.com/docs/manual/core/schema-validation/handle-invalid-documents/)

If the policy requires a guarantee that covers all stored documents and disallows bypass, evaluate `constraint`, introduced in MongoDB 9.0. Confirm availability and compatibility settings, and use a rejecting action (`error` or `errorAndLog`). Changing validation rules later requires lowering the level first, so account for the change-management trade-off. [MongoDB Validation Levels](https://www.mongodb.com/docs/manual/core/schema-validation/specify-validation-level/)

## Route Other Guarantees

Assign a separate mechanism for any rule the validator cannot express. State which write or access would violate the rule and how the owning mechanism refuses or handles it.

| Rule                                           | Owning Design                                                      |
| ---------------------------------------------- | ------------------------------------------------------------------ |
| Uniqueness across documents                    | [Indexing](indexing.md#check-uniqueness-and-array-semantics)       |
| Reference existence and lifecycle              | [Reference Integrity](relationships.md#define-reference-integrity) |
| Prior state, concurrency or multiple documents | [Transactions](transactions.md)                                    |
| Authorization and sensitive data               | [Security](security.md)                                            |
