# Document Transactions

## Define the Atomic Boundary

Use single-document atomic writes where the invariant fits an aggregate of bounded size. Choose a multi-document transaction when several writes must commit together and a viable single-document model cannot satisfy the rule. Verify target topology, collection, and driver support, including [native time-series restrictions](time-series.md#check-compatibility) where applicable. MongoDB multi-document transactions require a supported replica set or sharded cluster. [MongoDB Atomicity](https://www.mongodb.com/docs/manual/core/write-operations-atomicity/) · [MongoDB Transaction Prerequisites](https://www.mongodb.com/docs/manual/core/transactions-production-consideration/)

## Choose a Conflict Protocol

Use a conditional atomic write for a bound, version check or state transition within one document. Include the protecting conditions in the write filter and define the result of no match. Where a business key expresses the invariant, use a compatible unique index and handle duplicate-key failure.

For an invariant spanning documents, analyze concurrent writers that can see the same predicate and update different documents. A transaction snapshot can allow disjoint writes to violate such a predicate. Either put the rule in one atomic document or unique index, or require all relevant writers to change the same guard document in the transaction, including imports and cleanup. Identify a real state change, such as a version increment, because a read or an update that leaves the guard unchanged does not reliably create the required write conflict. [MongoDB Transaction Production Considerations](https://www.mongodb.com/docs/manual/core/transactions-production-consideration/)

For example, a team must keep at least one on-call member. Test two removals starting from two active members. A transaction that conditionally decrements a shared roster count only when it is greater than one, and also updates the corresponding member, makes removals contend. On conflict or no match, the losing operation must abort or retry starting from current state.

## Choose Read and Write Guarantees

Identify visibility, freshness, and durability independently, including how read preference selects a replica member. In MongoDB, `local` reads can observe writes that may roll back, and `majority` reads outside a transaction reflect majority-committed data without promising the latest write. For a causal guarantee such as read-your-writes across members, verify the session and required read and write concerns together. [MongoDB Read Concern](https://www.mongodb.com/docs/manual/reference/read-concern/) · [Causal Consistency](https://www.mongodb.com/docs/manual/core/causal-consistency-read-write-concerns/)

MongoDB transactions containing reads require primary read preference. Set read concern on the transaction, use `snapshot` when a consistent snapshot across shards is required, and use majority commit when relying on documented majority-committed data guarantees. Verify that the target deployment and driver supply the required routing and acknowledgement. [MongoDB Transaction Concerns and Read Preference](https://www.mongodb.com/docs/manual/core/transactions/#read-concern-write-concern-and-read-preference) · [Snapshot Read Concern](https://www.mongodb.com/docs/manual/reference/read-concern-snapshot/)

## Specify Retry and Failure

Account for the actual driver's behavior and define the failure reported when retry limits are reached. In MongoDB, handle a `TransientTransactionError` by retrying the transaction as prescribed by the driver. For `UnknownTransactionCommitResult`, retry the same commit or resolve its outcome through the stated idempotency protocol. A fresh attempt at the body needs protection against a commit that already succeeded. [MongoDB Transactions in Applications](https://www.mongodb.com/docs/manual/core/transactions-in-applications/)

Check both the retry of the database transaction and a later replay of the caller's request. If the same request key can be presented with different inputs, define how the service recognizes and rejects conflicting reuse.
