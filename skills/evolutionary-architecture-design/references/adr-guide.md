# ADR Guide

Use an architecture decision record to keep the context and rationale for one cohesive decision. Follow established project conventions or use the local [ADR Template](../assets/adr-template.md), informed by [MADR](https://adr.github.io/madr/) and [Nygard's decision records](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions).

## Decide What Deserves a Record

Record a new or materially changed decision when it significantly affects system structure, a quality trade-off, public contracts, data or trust boundaries, operational commitments, or the cost of changing direction. Treat a mandate as a constraint and record consequential choices made within it. If existing behavior lacks documented rationale, record it as an observation with evidence and document any new decision on its own merits.

## Write the Record

Give the ADR a stable identity and state its question, drivers, constraints, proposed or accepted outcome, rationale, and material consequences. Compare the options against the same drivers. If a constraint leaves one feasible option, identify the constraint and the resulting trade-off. Keep an open question visible until evidence supports a choice.

Include confirmation when it helps a reader verify the decision or recognize when to revisit it. Link any applicable experiment, review, migration criterion, or fitness function. Link the affected architecture and evidence without duplicating them. Identify decision-makers only from project evidence.

## Status and Supersession

| Status     | Use When                                                                   |
| ---------- | -------------------------------------------------------------------------- |
| Proposed   | The record is a candidate or draft pending a decision                      |
| Accepted   | The accountable owner or documented governance has authorized the decision |
| Rejected   | The proposal was considered and declined                                   |
| Deprecated | An accepted decision has ceased to apply without a replacement             |
| Superseded | An accepted replacement has taken effect as the governing decision         |

Link the successor to the prior ADR and record acceptance when the accountable owner authorizes the decision. If it takes effect later, document the effective condition and keep the prior decision governing until that condition is met. When the replacement takes effect, mark the prior record superseded and link back to the successor.

Use documented decisions and effective conditions to reconcile stale metadata. Preserve historical context and rationale while updating the affected design descriptions and verification obligations.

## File Naming and Metadata

Use the decision directory selected under [Outputs](../SKILL.md#outputs). Use the project's identifier scheme or `NNNN-short-title.md` with the next sequential number after the highest allocated identifier. Keep existing identifiers stable and check for reserved or concurrent records. Resolve links relative to the document containing them.

With the local template, quote the status and use `date` in `YYYY-MM-DD` format for the documented creation or most recent status change. If the date of an existing transition is unknown, omit the field and retain the available approval evidence. Omit unknown optional roles. Check the final YAML and follow the project's format when it specifies different metadata.
