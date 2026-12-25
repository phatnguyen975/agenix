# Stored and Derived State Transitions

## State Representation

Identify the owner, supported values, and enforcement mechanism for each affected state dimension. For stored state, locate the field or path. For derived state, trace the inputs, calculation, and refresh conditions. If time alone changes the result, specify the clock, exact boundary, and when readers observe the transition.

Compare the existing and proposed interpretations of missing, null, legacy, and unrecognized values. Check how supported readers and writers handle them, including older clients saving a record in a new state. Trace the affected [transition rules](#transition-rules) even when the representation stays the same.

## Transition Rules

Distinguish transitions from actions that leave state unchanged. Keep independent lifecycles separate and use a table when several paths share the same attributes.

- **Source and trigger.** Cite the requirement, starting state, and triggering event or condition. Identify required inputs, actors, permissions, and guards where applicable.
- **Outcome.** Describe the resulting state, any fields written or cleared, and side effects, including required history or audit records.
- **Enforcement.** Identify where the state and guard are evaluated. For writes, define the transaction boundary and how stale decisions are prevented. Specify the outcome of a failed guard or invalid transition, including effects that must be prevented.

Apply the [lifecycle and concurrency checks](#lifecycle-and-concurrency-checks) to each relevant path. If a diagram helps, use stable identifiers and verify that it matches the rules. For [Mermaid state diagrams](https://mermaid.js.org/syntax/stateDiagram.html), use a fenced `mermaid` block with `stateDiagram` and verify rendering when available.

## Lifecycle and Concurrency Checks

- Trace creation, import, or conversion into the intended states. Investigate unreachable states and missing exits against the requirements, allowing for intentional waiting or timeout policies.
- Check which outcomes are final and whether reopening is permitted. Confirm any missing rule that affects the result before adding a transition.
- Compare allowed values with constraints and validators. Check whether current state or last-change metadata supplies enough evidence. Where the full sequence must be preserved, specify what history to retain and how to prevent earlier entries from being overwritten.
- Walk through two competing events from the same state and a retry after an uncertain result. Identify what prevents stale writes or repeated side effects, which conflicts can be retried, and how partial effects are detected and repaired.
