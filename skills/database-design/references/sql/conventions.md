# SQL Conventions

## Name Objects Consistently

Follow the project's naming convention. For a new convention, prefer unquoted descriptive identifiers with a consistent case and table plurality. Name foreign keys by relationship role when a table refers to the same entity more than once, such as `billing_address_id` and `shipping_address_id`. Check reserved words and identifier limits for the target engine, including PostgreSQL's default limit of 63 bytes. [PostgreSQL Identifiers](https://www.postgresql.org/docs/18/sql-syntax-lexical.html#SQL-SYNTAX-IDENTIFIERS)

## Choose Identifiers

Implement the agreed logical identity with a stable key. Use a natural or composite key where it is stable and practical, or a surrogate while preserving required business-key uniqueness. Choose an identity column for sequential generation or a UUID when callers need to generate IDs independently. PostgreSQL identity columns generate values, which can have gaps, and require a primary or unique constraint to enforce uniqueness. [PostgreSQL Identity Columns](https://www.postgresql.org/docs/18/ddl-identity-columns.html)

For UUIDs, match generation, representation and ordering to the caller's needs. PostgreSQL 18 offers time-ordered `uuidv7()` where that ordering can benefit index locality. [PostgreSQL UUID Functions](https://www.postgresql.org/docs/18/functions-uuid.html)

## Represent Domain Values

Choose types, ranges and precision from the domain, then map them to the selected engine. Confirm units, rounding and collation where they affect operations. The types below illustrate PostgreSQL representations. [PostgreSQL Data Types](https://www.postgresql.org/docs/18/datatype.html)

| Meaning                          | Representation and Decision                                                                                                                                                                                                                                     |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Text                             | Use variable text and apply a length limit where the business contract requires one. For case-insensitive keys, define the required normalization and collation before choosing an expression or collation-based index or a type such as `citext`.              |
| Whole or Approximate Number      | Select integer range or floating-point tolerance from the accepted values and arithmetic.                                                                                                                                                                       |
| Exact Decimal or Money           | Use `numeric(p,s)` or integer minor units with a defined scale and rounding. Represent currency explicitly when it can vary.                                                                                                                                    |
| Boolean or Lifecycle State       | Use a boolean for an independent yes-or-no fact. Use a state field when the values describe mutually exclusive lifecycle stages.                                                                                                                                |
| Instant, Date, or Local Schedule | Use `timestamptz` for an instant and `date` for a calendar date. For recurring wall-clock schedules, use the local schedule and the applicable IANA timezone. A PostgreSQL `timestamptz` value preserves the instant and uses the session timezone for display. |
| Duration or Range                | Define units for a numeric duration, or use `interval` when its calendar arithmetic fits. Match range type and boundary semantics to the domain.                                                                                                                |
| Enumerated Value                 | Use an engine enum or check constraint for a stable closed set. Use a lookup relation when values are managed as data, carry attributes, or have their own lifecycle.                                                                                           |
| Structured or Binary Value       | Use typed columns for stable facts that need keys, joins or constraints. Consider [Semi-Structured Columns](modeling-patterns.md#semi-structured-columns) for variable values and bound any binary payload.                                                     |
| Network Address                  | Use an engine-supported address type, such as `inet` or `cidr`, when its validation and operations fit.                                                                                                                                                         |

Where currency codes or other standard code sets matter, enforce the allowed set separately from the format. For monetary aggregation, group by currency or use a confirmed conversion rule.

## Define Absence and Defaults

State what absence means for each nullable domain fact. Distinguish absence from empty values, zero, and valid lifecycle states. Use a default only when it represents a confirmed default or a technical generation policy. For example, PostgreSQL `now()` captures the start of the current transaction, so select a different clock if later operations in the transaction need their actual event time. [PostgreSQL Date/Time Functions](https://www.postgresql.org/docs/18/functions-datetime.html#FUNCTIONS-DATETIME-CURRENT)
