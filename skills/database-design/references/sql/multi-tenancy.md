# SQL Multi-Tenancy

## Choose an Isolation Model

Derive the isolation and operational boundary from tenant count and skew, residency, recovery, customization and cross-tenant access requirements. A separate namespace can simplify authorization and provisioning decisions, while resource isolation depends on the actual deployment.

| Model                | Design Trade-Off                                                                                                                              |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Shared Tables        | A uniform schema and low provisioning cost. Every tenant-owned access and relationship needs the proper scope, and workloads share resources. |
| Schema per Tenant    | Namespace and grant separation in one database. Account for catalog growth, migrations and shared resources.                                  |
| Database per Tenant  | Separate databases and independent data management. Provisioning, backup, migration and reporting take more coordination.                     |
| Dedicated Deployment | Adds a stronger resource and administrative boundary when required, with greater operating cost.                                              |

## Carry Tenant Scope Through Relationships

In shared tables, use a required tenant identifier of a consistent type for tenant-owned facts. Align business keys with their actual scope. Use a composite foreign key, such as `(tenant_id, project_id)` to `(tenant_id, id)`, when the reference must stay within the tenant and the parent key is eligible. Use [Foreign Keys](constraints.md#foreign-keys) to verify which components can be null or cleared during a lifecycle change.

Record any authorized cross-tenant relationship or global key. Choose index order from the access pattern and protect the cross-tenant and privileged paths explicitly. Include tenant deletion, retention, export and restore when they affect ownership or retention of constituent data.

## Check PostgreSQL Policy Context

Derive tenant context from authenticated server-side state. On a pooled connection, apply any context with a lifetime that prevents leakage into the next request, such as transaction-local settings. A shared runtime role that can execute SQL can generally set its own custom setting. Treat such context as an application assertion and account for that limitation in the chosen trust boundary. [PostgreSQL Customized Options](https://www.postgresql.org/docs/18/runtime-config-custom.html) · [PostgreSQL SET](https://www.postgresql.org/docs/18/sql-set.html)

When tenant enforcement must hold independently of the shared runtime assertion, consider authenticated database identities or a stronger physical boundary. Use the [RLS checks](security.md#verify-postgresql-row-policies) with the real runtime privileges and check connection reuse and absent context. Protect foreign-key scope independently of row visibility. Separate cross-tenant reporting or support into an authorized path and audit it as required.
