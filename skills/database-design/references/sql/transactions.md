# SQL Transactions

## Define the Atomic Boundary

List the writes that must commit together and any reads that inform them. Keep the transaction as small as the invariant permits and define the outcome on rejection. If a required step fails, roll back the business operation's writes together, including on engines that allow a transaction to continue after a statement error.

For a read with an explicit snapshot requirement, identify which statements must observe a consistent state. Match the isolation level to the invariant and to the target engine's actual guarantees. PostgreSQL treats Read Uncommitted as Read Committed. When operations span a primary and replicas or require durable acknowledgement, verify read freshness and commit durability separately against the deployment's routing and replication settings. [PostgreSQL Transaction Isolation](https://www.postgresql.org/docs/18/transaction-iso.html) · [PostgreSQL Commit Durability](https://www.postgresql.org/docs/18/runtime-config-wal.html#GUC-SYNCHRONOUS-COMMIT)

| PostgreSQL Level | Design Effect                                                                                                                                                              |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Read Committed   | Snapshots can change between statements. Use constraints, atomic statements, or a shared locking protocol to protect rules that depend on earlier reads.                   |
| Repeatable Read  | Reads use a stable transaction snapshot and some conflicting changes can force retry. Check write skew when writers update disjoint rows after reading the same predicate. |
| Serializable     | Concurrent transactions can abort when execution cannot follow a serial ordering. All relevant operations must uphold the protocol, including whole-transaction retry.     |

## Choose a Conflict Mechanism

Choose the smallest mechanism that guards the rule at commit. Verify that every path that can invalidate the rule, including maintenance, imports and other services, participates or is guarded by the database.

| Situation                                  | Design Mechanism                                                                                                                                                                                                                           |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Value bound or state transition on one row | Atomic conditional update and applicable row constraint. Give zero affected rows an explicit outcome.                                                                                                                                      |
| Stale editor                               | Compare the expected version in a conditional write and return the defined conflict when it fails.                                                                                                                                         |
| Unique-key creation                        | Use an enforcing constraint or unique index and handle the duplicate outcome. Select a compatible conflict arbiter for an upsert.                                                                                                          |
| Known rows change together                 | Lock the relevant rows in a consistent order or use suitable atomic updates. Consider bounded wait and contention.                                                                                                                         |
| Condition spans rows or a predicate        | Use a declarative constraint, a shared lock anchor that all relevant writers acquire, or serializable execution with retries. Walking through the conflicting interleaving must show how competing writers are ordered or one is rejected. |
| Work claiming                              | If using `SKIP LOCKED` for queue-like work, claim work transactionally and expect retries or duplicate delivery to need idempotent handling.                                                                                               |

A reservation count check followed by insert can admit two writers that both see remaining capacity. In PostgreSQL Read Committed, one viable design is for every relevant writer to lock the same parent row with `FOR UPDATE` before reading the count in a subsequent statement and to hold the lock through commit. Locking the currently matching reservations leaves concurrent inserts unguarded. With a fixed snapshot, waiting for a lock on an unchanged parent can still leave the count stale, so use a mechanism that forces a conflict, such as an atomic update of shared state, or use serializable transactions with retries. [PostgreSQL Transaction Isolation](https://www.postgresql.org/docs/18/transaction-iso.html) · [Explicit Locking](https://www.postgresql.org/docs/18/explicit-locking.html)

Choose a row lock mode that blocks the changes the operation depends on. PostgreSQL `FOR SHARE` can block relevant updates or deletes for a shared read, and `NOWAIT` can report a row-lock conflict immediately. Reserve `SKIP LOCKED` for operations such as queue claims, where an incomplete result is acceptable. [PostgreSQL Explicit Locking](https://www.postgresql.org/docs/18/explicit-locking.html) · [PostgreSQL SELECT Locking Clause](https://www.postgresql.org/docs/18/sql-select.html#SQL-FOR-UPDATE-SHARE)

## Specify Retry and Failure

In PostgreSQL, handle serialization failure (`40001`) and eligible deadlock failures (`40P01`) by retrying the entire transaction or returning a defined failure. Retry with a fresh transaction and bounded policy. If commit may already have succeeded, use the design's recorded outcome or an idempotent retry path to avoid a second effect. [PostgreSQL Serialization Failure Handling](https://www.postgresql.org/docs/18/mvcc-serialization-failure-handling.html)
