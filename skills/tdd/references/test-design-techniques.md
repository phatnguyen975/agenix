# Test Design Techniques

## Choose a Technique

Identify the inputs, rules, and states that can change the outcome. Start with the documented conditions and select techniques that address plausible gaps. Combine their cases when the same example provides the required evidence.

| Behavior Signal                                               | Technique                                             | What It Covers                                                  |
| ------------------------------------------------------------- | ----------------------------------------------------- | --------------------------------------------------------------- |
| Inputs or outcomes fall into groups processed in the same way | [Equivalence Partitioning](#equivalence-partitioning) | Representative values from the relevant groups                  |
| Outcomes change at limits in ordered data                     | [Boundary Value Analysis](#boundary-value-analysis)   | Values at and near those limits                                 |
| Several conditions jointly determine an outcome               | [Decision Table Testing](#decision-table-testing)     | Feasible combinations and decisions                             |
| Events produce different outcomes depending on state          | [State Transition Testing](#state-transition-testing) | States, transitions, or event sequences selected for coverage   |
| Common defects could affect the behavior                      | [Error Guessing](#error-guessing)                     | Specific failure conditions suggested by evidence or experience |
| A guarantee applies across a domain of inputs                 | [Property-Based Testing](#property-based-testing)     | The guarantee across generated or systematically varied inputs  |

Derive each expected outcome from the behavior source. Mark an applicable case whose outcome is unspecified as `needs-confirmation` and identify the decision needed. Keep candidates that cover distinct behavior, meaningful risks, or required coverage. For a risk-based subset, state the criterion and identify material omissions.

## Equivalence Partitioning

Partition inputs, outputs, or other relevant values into groups expected to receive the same treatment. For each characteristic, use nonempty, disjoint groups that cover the defined domain. One representative exercises a partition but cannot establish that all its members behave identically.

Identify valid and invalid partitions from the behavior source, and record any uncertainty about how a partition should be handled. To cover every partition, select at least one representative per partition. Keep invalid conditions separate when one rejection would mask another.

When several inputs vary, Each Choice coverage exercises every partition of each input at least once using feasible combinations. Check for partitions that no selected case exercises. Use [Decision Table Testing](#decision-table-testing) for combinations that can change the outcome.

## Boundary Value Analysis

Apply this technique when partitions are ordered and limits have representable boundary values. Derive the nearest values from the actual domain and its precision. If there is no immediate neighbor, select meaningful values near the limit and describe them as samples. Resolve uncertainty about precision or inclusivity when it changes the expected outcome.

- **2-value coverage.** Exercise each boundary value and its closest neighbor in the adjacent partition.
- **3-value coverage.** Exercise each boundary value and both immediate neighbors where those neighbors exist in the domain. Remove duplicate examples across adjacent boundaries.

For an integer quantity accepted from 1 through 12, use 0 and 1 at the lower boundary and 12 and 13 at the upper boundary for 2-value coverage. The 3-value cases also exercise the neighbors within the accepted range, 2 and 11, and the neighbors farther outside it where they are representable. Testing 12 catches an upper bound that was made exclusive.

## Decision Table Testing

List the conditions and actions from the behavior source and use one column per combination. Remove combinations that cannot occur under the domain rules. Keep feasible combinations with unresolved actions visible until their outcomes are established.

Merge columns only when the differing conditions are irrelevant to the specified outcome. Choose concrete values for the resulting rules, including boundaries and combinations that could expose a defect hidden by the merge. When sampling, record which rules were selected and why. Report the rules exercised out of all feasible rules in the full or minimized table and state which table you used.

For example, suppose shipping is free when the buyer is a member or the order total is at least 100. A valid coupon gives a discount at totals of 100 or more regardless of membership, so the high-total coupon rule can cover both membership values. Test both values if a defect could wrongly tie discounts to membership. Check the closest representable total below 100 when the amount precision is known.

## State Transition Testing

Model states, events, guards, resulting states, and applicable effects. Choose a starting state the system can actually reach. Use a fixture that preserves relevant invariants, or execute the event sequence when entering that state is part of the behavior under test.

- **All states.** Visit each state in scope.
- **Valid transitions (0-switch).** Exercise each valid transition in scope. Add explicit checks for states or effects the selected paths do not exercise.
- **All transitions.** Exercise valid transitions and attempt the invalid transitions in the model. Isolate invalid attempts when one failure could hide another.
- **Ordered sequences.** Exercise successive transitions together when the order or history changes the outcome.

For an order that can move from Created to Paid to Shipped, the path can visit all three states and exercise both valid transitions. An attempt to ship from Created separately checks the guard. Assert the documented rejection and retained state when that is the contract. Treat a missing state/event rule as an open question when the source leaves its handling unspecified.

## Error Guessing

Use past defects, observed incidents, and familiar failure modes as prompts. Convert only relevant prompts into concrete cases with expected outcomes from the behavior source. Choose conditions that have distinct consequences or exercise a different path.

- Missing, invalid, duplicate, or out-of-range inputs
- Time boundaries, different ordering, repeated requests, or concurrent operations
- Dependency timeouts, malformed responses, and partial failure or recovery
- Access denied or ownership mismatches when the behavior has an access boundary

## Property-Based Testing

State a guarantee over a defined input domain and explicit preconditions, then exercise it on varied inputs. Derive the property independently from the behavior source. Use project tooling when appropriate and retain a counterexample that reproduces any failure.

A sorting contract can require both ordered output and preservation of elements, including duplicates. Checking both properties detects a sorted result that dropped repeated values. Use concrete examples for specific boundaries or regressions and report the input domain and how it was sampled.
