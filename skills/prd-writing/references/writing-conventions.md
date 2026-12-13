# Writing Conventions

## Requirements

Write one cohesive obligation per item and split obligations that can change independently. State who or what must act, the observable behavior or quality at the product boundary and the conditions under which the obligation applies. Include alternate, failure or recovery outcomes when they change what the product must do. State quality obligations that affect a product outcome or acceptance.

Use the project's convention for obligation strength, define it once for readers and keep it distinct from delivery priority. By default, use `MUST` and `MUST NOT` for binding obligations, `SHOULD` and `SHOULD NOT` for recommendations with justified exceptions, and `MAY` for genuine options. Treat `SHALL` as equivalent to `MUST` if the project uses it. If the product must give users a choice, state the obligation on the product to offer it.

Verify which binding constraints apply and record their scope, source of authority and rationale. Keep rationale and evidence distinct from the requirement itself. Define each rule in one place and reference its source wherever it applies, including for inherited obligations.

## Verification and Success Measures

- **Requirement verification.** State how to check that the product meets the obligation and what result passes. Express qualitative criteria as observable outcomes. For example, check that a request outside the agreed eligibility rules is declined.
- **Quality thresholds.** For numerical obligations, name the metric, units and conditions under which the threshold applies. Define the population or workload, statistic and measurement window where they affect the result.
- **Product success.** Define how to judge the outcome for each product goal, including the population, observation or measurement method, timing and success condition. Reuse an existing criterion if it measures the goal in the current scope. A qualitative assessment needs an observable success condition. Use a quantitative target when the decision or measurement calls for one.
- **Measurement baseline.** Distinguish the observed starting point, agreed target and hypothesized effect. When a success criterion requires a baseline, cite the measurement source or specify how, when and by whom it will be collected.

## IDs and Traceability

Reuse the project's ID and reference conventions. The default prefixes are `G` for goals, `UJ` for user journeys, `FR` and `NFR` for functional and non-functional requirements, `CON` for constraints, `SC` for success criteria, `A` for assumptions and `D` for dependencies. Use unique IDs within each prefix, starting at `01` for new sequences.

When extending a sequence, use available history, references or the project's ID record to identify assigned IDs. Allocate above the highest previously assigned number, including retired IDs. If an incomplete record leaves a plausible collision with a referenced ID, resolve it before assigning that ID.

Trace goals to success criteria, journeys to goals and requirements to the journeys, goals or constraints they support. Give a direct source or rationale for a cross-cutting requirement. Check coverage in both directions so each in-scope journey has supporting requirements and each requirement has a defensible source. Qualify references to inherited obligations with their source document and, when available, its revision.

On revision, keep the IDs of continuing items. An unchanged ID can still have a different anchor after a heading is renamed. Keep a referenced heading or a compatible anchor unless the affected references can be updated within scope. Check both incoming and outgoing references, including dependent journeys, measures, assumptions and dependencies.
