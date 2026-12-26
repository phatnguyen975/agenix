# Document Security

## Assign Access and Write Authority

Determine which roles can read, change, administer, export, or decrypt the data. Separate runtime, reporting, maintenance, and administrative responsibilities where they need different actions. Use the narrowest applicable database grants and keep credentials and key custody outside the document model. [MongoDB Role-Based Access Control](https://www.mongodb.com/docs/manual/core/authorization/)

Derive the document and tenant authorization context from the authenticated principal. Restrict client-supplied selectors and mutations to allowed fields and operations, and apply the same authorization boundary to alternate write paths. For shared-collection access and isolation decisions, see [Multi-Tenancy](multi-tenancy.md).

## Protect Sensitive Fields

Choose controls from the [protection requirements](../conceptual-modeling.md#identify-access-and-protection-requirements) and the supported access paths. For MongoDB client-side field-level or queryable encryption, check the exact operations, indexes, collection types, drivers, and validator behavior for the selected mode. Document key ownership and the handling of backups, logs and exports where they affect protection. [MongoDB In-Use Encryption](https://www.mongodb.com/docs/manual/core/security-in-use-encryption/) · [Validation with Encrypted Fields](https://www.mongodb.com/docs/manual/core/schema-validation/specify-json-schema/json-schema-tips/#validation-with-encrypted-fields)
