# Aggregate Design

An aggregate groups domain objects into one consistency boundary governed through an entity called the aggregate root. The root can be the only member. An invariant is a condition the aggregate must preserve when a change takes effect.

## Derive the Consistency Boundary

1. Start from changes the domain allows and the guarantees each must preserve. Identify which facts the rule reads or changes, which facts must be consistent together, and who can change them. Separate immediate guarantees from obligations that can be fulfilled later.
2. Choose the smallest cohesive collection that can uphold those rules, with one entity as the root. Include members whose state it must govern to preserve the guarantees. Route changes initiated from outside through the root. Refer to separately governed aggregates by their root identities where practical.
3. Use one aggregate instance per atomic change as a starting guideline. If a rule spans separate aggregates, reconsider the boundary or identify an authority capable of enforcing the rule at the required decision point. When separate decisions can occur over time, model the coordination and check its timing and failure outcomes against the required guarantee.
4. Record the root's business identity, the rules it protects, when the guarantees must hold, and any material dependencies or lifecycle constraints. Refer to the relevant behavior and rule sources. [Test the guarantee](#test-the-guarantee) before accepting the boundary.

Use [Aggregates in the DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf#page=23) for the definition and the root's responsibilities. For boundary trade-offs, see Vaughn Vernon's guidance on [modeling a single aggregate](https://www.dddcommunity.org/wp-content/uploads/files/pdf_articles/Vernon_2011_1.pdf#page=4) and [working across aggregates](https://www.dddcommunity.org/wp-content/uploads/files/pdf_articles/Vernon_2011_2.pdf).

## Test the Guarantee

- **Local consistency.** Trace each relevant change under the root. Exercise refused transitions, conflicting commands, and changes to existing instances when rules are revised.
- **Shared resources or limits.** Try two concurrent decisions that rely on the same availability or remaining capacity. A preliminary check does not prevent a race. Identify an authority that can make a definitive reservation or allocation decision, or another justified boundary that can uphold the limit.
- **Repeated, stale, or reordered information.** Determine what distinguishes repeated attempts from new ones, whose facts are authoritative, and which information must be current for a decision.
- **Partial completion.** Check what happens when a participant cancels, delays, refuses, or becomes unavailable after another has acted. If temporary divergence is acceptable, state what must converge, who responds, by when, and what happens if reconciliation fails. A guarantee that must hold immediately needs a decision that preserves it before a later reaction can occur.

**Illustration.** An order may govern the relationship between its own confirmed line amounts and its total. For a customer-wide credit limit, two orders checking the same available credit can each pass and together exceed it. An authoritative reservation decision is one candidate for that shared constraint. The domain must establish when reservation, release, or refusal takes effect before the model claims the guarantee.
