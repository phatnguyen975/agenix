# Risk and Coverage

## Risk Assessment

Look for failures in critical journeys, business rules, state transitions, and handoffs. Use recent changes, incidents, defect history, design constraints, and supported configurations to assess exposure.

| Factor      | Evidence to Consider                                                                         | Effect on the Strategy                                                                    |
| ----------- | -------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Impact      | Affected users, scale of damage, duration, reversibility, and recovery cost                  | Severe or irreversible consequences may justify independent checks at several boundaries. |
| Likelihood  | Exposure frequency, known failure patterns, change scope, and complexity of interactions     | Frequent or fragile paths may need earlier feedback and broader regression coverage.      |
| Uncertainty | Missing requirements, limited observations, unfamiliar dependencies, or conflicting evidence | Identify what would resolve the uncertainty and which decisions it could change.          |

Use the project's risk scale when available. Otherwise explain relative priority from the available evidence and leave unknown likelihoods explicit. A lack of reported incidents alone gives little information about rarely exercised paths. See [ISTQB CTFL, Product Risk Analysis](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=52).

## Coverage Decisions

Define what would provide sufficient confidence for the decision. Identify meaningful variations such as allowed and rejected transitions, user roles, boundary values, recovery paths, and supported versions. For high-impact failures, consider independent observations across boundaries and recovery under adverse conditions. Use any numerical coverage target in its stated scope and check which outcomes it leaves unobserved.

- **Reuse** a check when its assertions, boundary, target, and run conditions address the risk. A check that traverses a path without observing the relevant result leaves a gap.
- **Add** a check when it exposes a distinct failure, supplies required evidence, or provides feedback early enough to act. Prefer a focused check for rule variations and a small set of representative journeys for handoffs.
- **Consolidate** overlapping checks only after comparing their sensitivity, diagnostic value, timing, and cost. Preserve any distinct obligation or required evidence.
- **Defer** optional coverage when justified by the priorities and constraints. Record the agreed rationale and when to reconsider it.

For example, cover rounding variations in a pricing component and compare the displayed and charged totals across services at checkout. Repeat variations through checkout when the handoff itself can change the amount.

Describe the risk that would remain even if every selected check passed. When constraints prevent required coverage, propose an alternative and obtain a decision from the responsible authority. Record any authorized exception with the affected obligation.

## Revisions and Regression

Compare the requested change with the current strategy and the basis for its decisions. Trace effects through callers, shared data, contracts, configuration, deployment order, and supported targets. Include unchanged consumers when their assumptions could be affected.

- **Confirmation** checks whether the original failure has been corrected under the conditions that exposed it.
- **Regression** checks whether previously supported behavior still works across affected paths and dependencies. Widen the selection when impact is uncertain or a shared boundary has changed.

Keep the ID when a check's purpose stays the same and record changes to its criteria or execution context. For splits, replacements, or retirements, trace affected obligations and references and map old IDs to successors where applicable. Never reassign a retired ID to an unrelated check. Reassess [prior results](execution-and-evidence.md#results-and-exceptions) against the revised check and candidate.

For example, fixing duplicate order creation calls for confirmation under the original retry sequence. Regression coverage might include two distinct orders, a concurrent request, and downstream fulfillment if those paths share the changed logic. See [ISTQB CTFL, Confirmation Testing and Regression Testing](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=30).
