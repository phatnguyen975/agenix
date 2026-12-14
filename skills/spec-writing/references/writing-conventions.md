# Writing Conventions

## Requirements

State the responsible actor or system, the obligation, the conditions under which it applies and the observable result. Keep one cohesive obligation per item and split obligations that can change independently. Use stable domain terms. Express qualitative obligations as observable outcomes, such as denying a request made outside the agreed access boundary.

Use the project's convention for obligation strength and define it once for readers. By default, use `MUST` and `MUST NOT` for binding obligations, `SHOULD` and `SHOULD NOT` for recommendations with justified exceptions, and `MAY` for genuine options. Treat `SHALL` as equivalent to `MUST` when the project uses it. These defaults adapt [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119.html#section-1) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174.html#section-2).

If the feature must offer an actor a choice, state the obligation to offer it. Identify the source and applicable scope of binding requirements and technical constraints. Record material rationale separately.

For each quality requirement, state an observable pass criterion, relevant conditions and a way to assess it, such as measurement, inspection or analysis. For numeric targets, include units and any workload, population, statistic or time window that affects the result. Use confirmed thresholds and cite the source for applicable standards or compliance obligations.

## Rule Ownership

- **Business Rules** define domain policies that constrain feature behavior. Reference inherited policies at their authoritative source and state any feature-specific consequence.
- **Functional Requirements** define what the feature must do under stated conditions. An access denial or retry outcome can be a functional requirement. A latency or availability criterion belongs with quality requirements.
- **State Transitions** define how an event and guard determine validity, resulting state and direct observable effects. A policy fully expressed by one transition can live in that row. For a wider policy, reference the business rule from the affected rows. Reference the transition from related requirements instead of duplicating the guard and effect.
- **Technical Constraints** record mandated implementation limits and their authority. Link to the owning contract for wire, schema or design detail and retain only its applicable consequence or restriction in the feature spec.

## IDs and References

Use the project's ID scheme. The defaults are `BR-001` for business rules, `FR-001` for functional requirements, `NFR-001` for non-functional requirements and `AC-001` for acceptance criteria. Assign unique IDs within each kind and qualify inherited IDs with their owning document and revision when known.

Keep IDs for continuing items and declare acceptance IDs where the chosen notation puts them. When extending a default numeric sequence, assign new IDs above the highest known assigned ID, including retired IDs. Resolve plausible collisions using available history or references. On revision, keep referenced headings or compatible anchors unless the affected references can be updated within scope.

## Acceptance Coverage

Trace every functional requirement and each business rule governing the feature to concrete acceptance scenarios. Include relevant accepted and rejected transition outcomes, including failed guards and observable consequences. Refer to a transition by state, event and guard when it has no ID. One cohesive scenario can cover several related obligations.

Map each scenario's ID to the obligations it illustrates and the outcomes it verifies using the coverage table or an equivalent mapping. Review the mapping for uncovered obligations and scenarios that imply behavior beyond the agreed contract. Keep quality requirements' pass criteria and assessment methods even when a scenario illustrates a related behavior.
