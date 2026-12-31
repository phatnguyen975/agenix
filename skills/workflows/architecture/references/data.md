# Design Shared Persistence

## Inputs and Applicability

Run `architecture data` after stack approval whenever the repository controls persistent storage, including owned browser storage. Read approved ownership boundaries, access patterns, technology choices and quality constraints; require `architecture ui` first only when shared UI interactions determine what must persist. Skip this step when all persistence belongs to external providers.

## Method

1. **Define the initial scope.** Identify each owned store, its authority, shared constraints, consistency guarantees and only the minimal shared structures required for startup, migration proof and planned parallel work. Defer feature-specific structures to `spec data` and their implementation to a single delivery owner.
2. **Choose the model.** Apply [Database Design](../../../capabilities/database-design/SKILL.md) for relational and document stores, adapting the [SQL](../../../capabilities/database-design/assets/database-design-sql.md) or [document store](../../../capabilities/database-design/assets/database-design-nosql.md) template to the shared structures in scope. For other stores (such as key-value, file or browser storage), specify keys, formats, access patterns, retention, quotas and failure behavior directly.
3. **Plan evolution.** Render one `docs/blueprint/database-design.md` with shared rules and store-specific sections. Distinguish the approved persistence design from observed integrated schemas, preserve applied migrations via forward-only corrections, stage incompatible rollouts and define recovery from irreversible changes.

## Outputs and Checks

Apply [database design verification](../../../capabilities/database-design/SKILL.md#verification) where applicable and trace representative reads, writes, conflicts and failure recovery through the design. Define how `scaffold` will test clean initialization, upgrades with representative data and safe reversal where required, keeping reference data separate from test fixtures and noting any engine guarantees awaiting verification. Present `docs/blueprint/database-design.md` for approval.

## Next Action

After approval, recommend `architecture ui` if web interface design is still pending. Otherwise recommend `architecture conventions`.
