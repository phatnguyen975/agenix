# SQL Security

## Assign Roles and Access

Identify principals, trusted application components, and the objects and operations they require. Separate runtime and ownership privileges, and define distinct read, write, background, or administration roles where the access differs. Check schema, table, sequence and column grants, inherited roles, and applicable defaults. Record who may apply schema changes and which application checks remain authoritative. [PostgreSQL Privileges](https://www.postgresql.org/docs/18/ddl-priv.html)

## Verify PostgreSQL Row Policies

Use row-level security (RLS) where the design requires database enforcement on rows. Set `USING` for visibility of existing rows and `WITH CHECK` for permitted new row values according to the command and role. An enabled table with no applicable policy denies access by default. Check applicable policy combinations and grant the necessary table privileges independently. [PostgreSQL Row Security Policies](https://www.postgresql.org/docs/18/ddl-rowsecurity.html)

Use a runtime identity without table ownership, superuser privileges, or `BYPASSRLS`. Table owners normally bypass policies unless `FORCE ROW LEVEL SECURITY` applies, and superusers and roles with `BYPASSRLS` always bypass them. Test both allowed and forbidden reads and writes under the intended identity, including privileged alternate paths. For tenant context and isolation models, see [Multi-Tenancy](multi-tenancy.md). [PostgreSQL Row Security Policies](https://www.postgresql.org/docs/18/ddl-rowsecurity.html)

## Protect Sensitive Data

Choose controls from the [protection requirements](../conceptual-modeling.md#identify-access-and-protection-requirements) and the threat model. Consider the effect of encryption, restricted projections or tokenization on query predicates, joins and exported values. Identify custody, encryption in transit and at rest, backups and other deployment dependencies where they affect the database guarantee.
