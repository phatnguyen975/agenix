# Document Data Lifecycle

## Record Audit and History

Store creation, modification and actor metadata when needed by the domain or audit obligation. Assign the trusted writer for timestamps and attribution, including bulk, replacement and upsert paths. Define the effective and recorded clocks when they differ.

| Need                                       | Candidate Representation                                                                                   |
| ------------------------------------------ | ---------------------------------------------------------------------------------------------------------- |
| Small history read with the aggregate      | Maintain a bounded revision array with a policy for what happens at the bound.                             |
| Independently accessed or retained history | Use a history collection indexed by identity and revision or time, with an explicit lifecycle.             |
| Replay or integration                      | Use an append-only domain event collection with stable event identity and the required ordering semantics. |

Use privileges and trusted writers to enforce append-only obligations. Record whether history is a snapshot or delta, which reader gets which representation, and how audit obligations affect TTL, copies and archival.

## Choose Removal and Retention Behavior

Removal of an owning document also removes the data embedded in it. For independently stored dependents, use [Reference Integrity](relationships.md#define-reference-integrity) to define restriction, coordinated cleanup, or repair. Where archiving copies or moving documents changes ownership, define when the source and archive may be read and how retry or restore affects that boundary.

A partial unique index can enforce active-only uniqueness. Define an explicit active predicate and how missing state is treated, then check restoration against the same scope. Specify the required period for replay protection if a key must remain reserved after the source document is deleted. An index on remaining source documents cannot supply that post-deletion guarantee.

Separate visibility from physical removal. Specify when ordinary reads must stop returning inactive or expired records and apply that rule on the serving path. Document removal from primary storage and effects on replicas, history, derived copies and backups. Use a trusted, idempotent process when archival, legal holds, reference cleanup, or auditable completion requires more than automatic expiry.

## Expire Documents

For an ordinary MongoDB collection, a TTL index uses a single date-valued field. For a per-document expiration instant, use a BSON date such as `expiresAt` with `expireAfterSeconds: 0`. A missing field or a value with no dates leaves the document unexpired, and a date array uses its earliest date. If expiry is mandatory, check field presence and type on every write path. [MongoDB TTL Indexes](https://www.mongodb.com/docs/manual/core/index-ttl/)

The TTL worker removes eligible documents asynchronously. An expired document that still matches an active-only index filter can reserve its unique key until its state changes or the document is removed. If the business requires immediate visibility changes or key reuse at an expiry boundary, model an explicit state or write protocol for that guarantee. For native time-series expiry, see [Collection Options](time-series.md#define-the-collection-options).

For engines that store expiry in document metadata, check how edits and inherited retention settings affect the timestamp. For example, Couchbase Server 7.6 can reapply a configured maximum TTL on mutation, so use the chosen operation's expiry-preservation behavior when edits must preserve the original deadline. [Couchbase Server Expiration](https://docs.couchbase.com/server/7.6/learn/data/expiration.html)
