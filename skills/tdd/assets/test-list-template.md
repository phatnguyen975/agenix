# Test List Template

## Coverage and Applicability

Use this template to record test cases, coverage, and decisions for a change. For implementation, include the baseline, execution evidence, and final verification results.

Combine sections or omit inapplicable sections and fields. Keep missing information that affects an applicable case visible as an open decision, a coverage gap, or a verification limitation. Use the project's record format when one already exists.

## Document Structure

Replace the angle-bracket prompts with actual content. End each metadata line except the last with two spaces. Preserve case IDs across revisions and use them to reference cases in coverage, decisions, and evidence.

```markdown
# Test List: <Change Name>

> **Status:** <Current state of the test list, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this test list>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

## Change and Sources

<Describe the change, affected behavior and boundaries, and what must stay
the same. Reference the governing requirements, reported defect, accepted
decisions, or evidence of existing behavior.>

## Verification Plan and Baseline

<Identify the observable interfaces and applicable checks. Record the
focused test command and selector, related regression checks, and required
final checks with their targets and prerequisites. For execution, include
the baseline state, commands, results, skips, and pre-existing failures.>

## Test Cases

<List cases in execution order. Use the initial state, input or action, and
observable outcome to distinguish cases. Indicate cases that cover existing
behavior, reproduce a reported defect, or belong to a parameterized test
where that affects execution or interpretation. Mark an unresolved outcome
as needs-confirmation and link the relevant decision.>

| Case ID     | Scenario                                            | Expected Outcome                                        | Source                                                                                   | Test Scope                          | Status                                           |
| ----------- | --------------------------------------------------- | ------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ----------------------------------- | ------------------------------------------------ |
| <Stable ID> | <Relevant precondition and concrete input or event> | <Expected value, property, error, or observable effect> | <Requirement, contract, decision, derivation, or observed behavior for characterization> | <Scope at the observable interface> | <Case state supported by the available evidence> |

## Coverage

<Map each applicable behavior or criterion to its cases when the connection
would otherwise be unclear. Keep missing coverage visible and point to the
decision or gap below.>

| Behavior or Criterion                    | Cases or Gap                             |
| ---------------------------------------- | ---------------------------------------- |
| <Behavior or stable criterion reference> | <Case IDs or reason coverage is missing> |

## Decisions and Gaps

<Record material unanswered questions, decisions that changed the list,
and checks that are unavailable or omitted. Link affected case IDs, explain
the impact, and give the decision source or the action still needed.>

## Test Doubles

<For each material double, identify the boundary, the behavior it
represents, and the source or conformance check that supports it.
Describe any limitation that affects how the test result can be used.>

## Execution Evidence

<Record observations as they occur. Include the command, any selector,
exit status, relevant output, and tested state. For a behavior-preserving
refactor, record the passing checks before and after the changes. Keep
partial evidence and identify the source of existing-behavior coverage.
Group case IDs when they share the same observation.>

| Case IDs | Observation                                                         | Command and Selector              | Result and Tested State                                     |
| -------- | ------------------------------------------------------------------- | --------------------------------- | ----------------------------------------------------------- |
| <IDs>    | <Cycle stage, existing-behavior coverage, or before/after refactor> | <Command and applicable selector> | <Observed result or current blocker, with the tested state> |

## Test Sensitivity

<Record the realistic mistake, the test and assertion that would expose it,
and the difference from the expected result. Distinguish a reasoned
prediction from a tool result and identify any unresolved gap.>

## Final Verification

<Record the final candidate, commands or procedures, actual results,
and differences from the baseline. Identify skips, outstanding checks,
approved exclusions, and whether the work is complete, partial, or blocked.>
```
