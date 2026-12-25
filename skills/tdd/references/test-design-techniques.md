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

Derive outcomes from the behavior source. Keep cases that cover distinct behavior, meaningful risks, or required coverage. For a risk-based subset, state the selection criterion and material omissions.

## Equivalence Partitioning

Partition inputs, outputs, or other relevant values into groups expected to receive the same treatment. For each characteristic, use nonempty, disjoint groups that cover the defined domain. One representative exercises a partition but cannot establish that all its members behave identically.

Derive valid and invalid partitions from the behavior source. [Confirm missing or ambiguous outcomes](../SKILL.md#2-build-and-maintain-the-test-list) with the user before using them in a test. For full partition coverage, exercise at least one representative per partition. Separate invalid conditions when one rejection would mask another.

When several inputs vary, Each Choice coverage exercises every partition of each input at least once using feasible combinations. Check for partitions that no selected case exercises. Use [Decision Table Testing](#decision-table-testing) for combinations that can change the outcome.

## Boundary Value Analysis

Apply this technique when partitions are ordered and limits have representable boundary values. Derive the nearest values from the actual domain and its precision. If there is no immediate neighbor, select meaningful values near the limit and describe them as samples. Resolve uncertainty about precision or inclusivity when it changes the expected outcome.

- **2-value coverage.** Exercise each boundary value and its closest neighbor in the adjacent partition.
- **3-value coverage.** Exercise each boundary value and both immediate neighbors where those neighbors exist in the domain. Remove duplicate examples across adjacent boundaries.

For an integer quantity accepted from 1 through 12, use 0 and 1 at the lower boundary and 12 and 13 at the upper boundary for 2-value coverage. The 3-value cases also exercise the neighbors within the accepted range, 2 and 11, and the neighbors farther outside it where they are representable. Testing 12 catches an upper bound that was made exclusive.

## Decision Table Testing

Derive conditions and expected actions from the behavior source. Use one row per condition or action and one column per decision rule. Each rule pairs a combination of condition values with its expected actions. Exclude only combinations that cannot occur under the domain rules.

Merge columns only when the differing conditions cannot affect any expected action. Choose concrete cases for each selected rule, including boundary values and variations that could expose defects hidden by a merge. Identify the full or minimized table used for coverage. Divide the number of distinct rules targeted (planned coverage) or exercised (actual coverage) by the total number of feasible rules in that table.

Suppose shipping is free if the buyer is a member or the subtotal is at least 100. A discount requires both a valid coupon and a subtotal of at least 100. Group by membership below 100 and by coupon validity at or above 100. This reduces eight combinations to four rules while preserving both outcomes.

## State Transition Testing

Model states, events, guards, resulting states, and applicable effects. Choose a starting state the system can actually reach. Use a fixture that preserves relevant invariants, or execute the event sequence when entering that state is part of the behavior under test.

- **All states.** Visit each state in scope.
- **Valid transitions (0-switch).** Exercise each valid transition in scope. Add explicit checks for states or effects the selected paths do not exercise.
- **All transitions.** Exercise valid transitions and attempt the invalid transitions in the model. Isolate invalid attempts when one failure could hide another.
- **Ordered sequences.** Exercise successive transitions together when the order or history changes the outcome.

A path from Created to Paid to Shipped covers all three states and both valid transitions. A separate attempt to ship from Created checks the guard. Assert rejection and unchanged state only when the contract requires both.

## Error Guessing

Use past defects, observed incidents, and familiar failure modes as prompts. Convert only relevant prompts into concrete cases with expected outcomes from the behavior source. Choose conditions that have distinct consequences or exercise a different path.

- Missing, invalid, duplicate, or out-of-range inputs
- Time boundaries, different ordering, repeated requests, or concurrent operations
- Dependency timeouts, malformed responses, and partial failure or recovery
- Access denied or ownership mismatches when the behavior has an access boundary

## Property-Based Testing

State a guarantee over a defined input domain and explicit preconditions, then exercise it on varied inputs. Derive the property independently from the behavior source. Use project tooling when appropriate and retain a counterexample that reproduces any failure.

A sorting contract can require both ordered output and preservation of elements, including duplicates. Checking both properties detects a sorted result that dropped repeated values. Use concrete examples for specific boundaries or regressions and report the input domain and how it was sampled.
