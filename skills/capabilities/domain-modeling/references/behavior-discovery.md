# Behavior Discovery

Use scenario-based discovery to uncover domain behavior, decisions, and meaningful occurrences. Explore an end-to-end timeline for handoffs and candidate boundaries, or zoom in on one process to understand its rules and branches. [EventStorming](https://www.eventstorming.com/book/) is a collaborative workshop format. Document-based analysis can borrow its techniques and should be described as such.

## Explore a Scenario

1. Lay out source-backed scenarios in domain language. Identify what starts each scenario and which starting conditions affect it. Keep relevant branches, parallel work, and deadlines visible. When exploring several journeys, compare the handoffs and changes in responsibilities.
2. Identify who owns the decision, which rule governs it, and which facts the owner needs. Establish who supplies those facts and how current they must be when freshness could change the decision. Trace permitted outcomes and any state that must change or stay the same.
3. Name occurrences that matter to the domain using [Distinguish Intentions, Outcomes, and Events](#distinguish-intentions-outcomes-and-events) when an outcome or request could be mistaken for an event. For a required reaction, record its trigger, conditions, and owner. Treat a manual or delayed response as an option when the governing rule permits it. Clarify consequential gaps in timing, refusal, or follow-up behavior before treating an outcome as required.
4. Use [Define Bounded Contexts](strategic-design.md#define-bounded-contexts) if a handoff exposes distinct models or unclear responsibility. Use [Describe Exchanges](context-mapping.md#describe-exchanges) when a scenario depends on information or decisions crossing a boundary.

## Distinguish Intentions, Outcomes, and Events

Use the distinctions below when writing scenarios. The table uses policy for a rule governing a reaction. Policies governing a decision, such as eligibility, belong with that decision's rules. If a diagram helps explain the flow, label intentions, decisions, facts, and outcomes distinctly.

| Element            | What It Expresses                                  | Illustrative Example                      |
| ------------------ | -------------------------------------------------- | ----------------------------------------- |
| Command            | A request to perform an action. It may be refused. | Request Reservation                       |
| Decision           | A determination made under a rule                  | Decline the reservation                   |
| Outcome            | The effect of an action or decision                | Existing allocations are unchanged        |
| Domain event       | A fact about a domain-significant occurrence       | Reservation Confirmed                     |
| State or condition | Something currently true of the model              | Reservation Is Overdue                    |
| Policy             | The required reaction under stated conditions      | If the hold expires, release the capacity |

A modeled event type names what would be a fact when it occurs, even without a historical instance. Use an event when the occurrence itself matters, such as a refusal that drives a later decision. Name the outcome directly when the scenario only needs to explain the result of a decision. See [Domain Events in the DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf#page=20).

Use [Model State-Dependent Behavior](tactical-design.md#model-state-dependent-behavior) when the distinction between a state, a derived condition, and a transition changes what actions are allowed. Use the scenario evidence to decide whether reaching a deadline also produces a domain event.
