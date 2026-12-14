# Elicitation Flow

Use this flow when a gap could change the feature's behavior, scope or acceptance. Consult relevant stakeholders, documents and existing behavior to establish facts. Confirm policy choices and trade-offs with the decision owner.

## Identify What Is Missing

1. Start with the gaps found when mapping feature coverage. Verify discoverable facts and carry forward confirmed decisions. If sources disagree, compare their scope, revision and authority before taking a remaining material conflict to the decision owner.
2. Use the table below to explore the boundaries relevant to the feature. Work through a concrete case to see how a different condition, input or event affects the outcome.
3. Resolve decisions in dependency order. Actors, outcome and permissions often establish the main flow. A binding constraint, a state guard or a conflict with an upstream contract may need to come first.

| Boundary                  | What to Clarify When Applicable                                                                                                                                                                                              |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Paths and Inputs          | Who or what initiates the behavior, under which conditions, and what happens for normal, missing, invalid, empty or boundary inputs.                                                                                         |
| Failure and Recovery      | The observable effect of a dependency failure or partial completion, what can be retried or corrected, and what must remain unchanged.                                                                                       |
| State and Concurrency     | Which events are accepted or rejected, what each outcome changes, and how order, simultaneous actions and duplicate events affect the result.                                                                                |
| Security and Privacy      | Who may perform the action or access data, under which ownership or tenant boundary, and what denial or auditing requires.                                                                                                   |
| Quality and Compatibility | The criterion and conditions that determine acceptance for speed, reliability, accessibility, support for existing consumers or other applicable concerns. Identify the source for any binding limit or exposure constraint. |
| Operation                 | Which diagnostics or operational signals must be observable, and by whom.                                                                                                                                                    |

## Choose the Question

| Situation               | Approach                                                                                                                                                                                            |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| The behavior is unclear | Ask an open, neutral question about a concrete case. Separate observed behavior from expectations for the feature.                                                                                  |
| One detail is missing   | Ask a focused question about the actor, trigger, condition, guard, outcome or source that changes the decision.                                                                                     |
| A choice is needed      | Present viable options and their consequences for affected actors, contracts or acceptance. Recommend a choice when the evidence supports one and explain the basis. Leave room for another option. |

Ask about prerequisites before their dependent decisions. Group a few independent questions when the same person can answer them together. After a partial reply, keep the resolved points and ask only about material gaps that remain. Confirm an interpretation when its ambiguity could materially change the result.

## Resolve the Gap

Record verified facts, confirmed decisions, agreed exclusions and material rationale in the affected parts of the spec. Move on once the evidence and decisions are sufficient to describe the behavior and how to verify it. If a material gap remains, follow up only when a specific question or source could resolve it. Otherwise, apply the [completion and working draft rules](../SKILL.md#outputs).
