# Document Multi-Tenancy

## Choose an Isolation Model

Base isolation on the tenant population, access model, growth and skew, data residency, and recovery and administration needs. Evaluate namespace, privilege and deployment isolation independently. [MongoDB Atlas Multi-Tenant Architecture](https://www.mongodb.com/docs/atlas/build-multi-tenant-arch/)

| Model                 | Design Trade-Off                                                                                                                                      |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Shared Collections    | Low provisioning overhead. Tenant scope must be carried and enforced on each owned document and relevant access path.                                 |
| Database per Tenant   | Distinct namespaces and grants support isolation and customization. Account for per-tenant provisioning, index overhead, connections and maintenance. |
| Dedicated Deployment  | Provides a separate resource and administrative boundary, with additional operating work.                                                             |
| Collection per Tenant | Increases namespace and index management as tenant count grows. Use only when a bounded population and concrete operational requirement justify it.   |
| Hybrid                | Use shared and separate arrangements for distinct tenant needs and define how authenticated routing selects the right store.                          |

## Secure Shared Ownership

Use one consistent, required tenant identifier on tenant-owned documents. Derive it from trusted identity and scope each read and change, including both sides of references and lookups, background jobs, and aggregates. For each business key, enforce tenant-scoped uniqueness where required and identify any global exceptions. Apply [Reference Integrity](relationships.md#define-reference-integrity) to same-tenant membership and target lifecycle.

MongoDB database roles govern privileges on resources. In shared collections, row-like tenant scoping requires a trusted application boundary or another approved level of isolation. Verify allowed and denied operations, including alternate paths such as reporting, exports and bulk jobs. See [Document Security](security.md) for protection and privileges. [MongoDB Role-Based Access Control](https://www.mongodb.com/docs/manual/core/authorization/)

## Plan Tenant Operations

Identify how onboarding, suspension, export, hold, deletion and restore affect owned data. For a hybrid arrangement, record the routing owner and how moved tenants retain the intended identity and visibility guarantees. If the store is sharded, assess how the tenant distribution affects [shard-key selection](sharding.md#choose-a-shard-key) and whether the intended unique keys remain enforceable.
