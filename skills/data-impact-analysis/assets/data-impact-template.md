# Data Impact Template

## Coverage and Applicability

Every full report covers the scope, baseline, impact of each material requirement, and verification. Include other sections only when they affect the analysis. Combine related sections and omit optional metadata without a confirmed value. If the caller requires an inapplicable section, explain why.

## Document Structure

Copy the outline inside the fence and replace the angle-bracket prompts with supported content. End each metadata line except the last with two spaces. Distinguish the report's review status from the status of each change. Apply [Verification](../SKILL.md#verification) before delivery.

```markdown
# Data Impact: <Feature or Change Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this analysis>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

## Scope and Baseline

<Describe the change, affected stores, owners, and agreed exclusions.
Identify the baseline revision, snapshot, or approved design. Cite relevant
definitions, history, and decisions and state the limits of the evidence.>

## Data Impact

<Map each requirement to the operations, data, and consumers it affects.
Reuse requirement IDs and link to changes by stable ID or heading.
Use the table or a short list and explain material access patterns, constraints,
failure behavior, privacy, and retention where they affect the conclusion.>

| Requirement and Source | Operation and Data                                        | Consumers                                        | Conclusion                                              |
| ---------------------- | --------------------------------------------------------- | ------------------------------------------------ | ------------------------------------------------------- |
| <ID or source link>    | <Read, write, derivation, or retention and affected path> | <Affected readers, writers, or downstream users> | <Why the baseline suffices or which change is required> |

## State and Transitions

<Explain how states are stored or derived and how legacy values are handled.
Describe triggers, guards, outcomes, and any writes or side effects.
Cover enforcement, invalid transitions, and competing updates.>

## Proposed Changes

<Describe each material change or group of changes that must roll out together.
Compare current and proposed behavior, explain the chosen approach and
material trade-offs, and cite the decisions that support it.>

## Consumers and Compatibility

<Assess compatibility with existing data and supported readers and writers
at each stage where behavior differs. Identify affected versions, required
coordination, and any compatibility checks that must pass before rollout.>

## Dependencies and Order

<Identify overlapping changes, the owner of each shared prerequisite, and
the required order. Cite integration evidence where available and specify
the conditions for dependent work to proceed.>

## Migration, Rollout, and Recovery

<State whether migration is needed and why. Describe the rollout sequence,
any data conversion or backfill, and how to handle concurrent writes.
Specify when to proceed or stop, how to recover, and where reversal becomes
unsafe. Link existing migration artifacts when available.>

## Verification

<For each material risk, describe the starting conditions, action, expected
result, and evidence needed. Include clean initialization and representative
upgrades for migrations. Separate observed results and their scope from
planned checks.>
```
