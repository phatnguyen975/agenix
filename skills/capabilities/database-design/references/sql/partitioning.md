# SQL Partitioning

## Decide Whether to Partition

Compare a non-partitioned table with partitioning against actual pruning, maintenance, growth or retention needs. Estimate which partitions each important query must touch and how many partitions the lifecycle creates. Include write routing, planning overhead and operations when choosing a design. [PostgreSQL Table Partitioning](https://www.postgresql.org/docs/18/ddl-partitioning.html)

| Method | Fit                                                                                                                          |
| ------ | ---------------------------------------------------------------------------------------------------------------------------- |
| Range  | Time windows or other ordered boundaries that match high-value predicates or bulk removal.                                   |
| List   | A small, manageable domain of categories. Evaluate whether category growth would create too many partitions.                 |
| Hash   | Distribution across partitions when a range or list split adds little value. Evaluate skew and compatibility with lifecycle. |

## Check Keys and Operations

Match the partition key to relevant queries and retention boundaries. In PostgreSQL 18, primary and unique constraints on partitioned tables must include all partition-key columns, and the partition key for such constraints must use columns without expressions. For exclusion constraints, partition-key columns must be included and compared for equality. Confirm foreign-key targets, temporal behavior, and the rules for any subpartition keys against the actual target version. [PostgreSQL Declarative Partitioning Limitations](https://www.postgresql.org/docs/18/ddl-partitioning.html#DDL-PARTITIONING-DECLARATIVE-LIMITATIONS) · [PostgreSQL CREATE TABLE](https://www.postgresql.org/docs/18/sql-createtable.html)

If an external event ID must be unique across time, a unique key on event ID and partition timestamp enforces a different rule and allows the same ID at another timestamp. In that case, keep the table unpartitioned, choose a compatible boundary, or design a separate authoritative uniqueness mechanism with matching write and retention semantics.

Define granularity, boundary and default-partition behavior, late writes, creation cadence, pruning expectations and indexes. Detach or drop whole partitions for expiry only when all rows in the relevant partition have the same disposition, including any holds. Review what happens when no partition matches a valid write and check pruning separately from index use within partitions. [PostgreSQL Partition Pruning](https://www.postgresql.org/docs/18/ddl-partitioning.html#DDL-PARTITION-PRUNING)
