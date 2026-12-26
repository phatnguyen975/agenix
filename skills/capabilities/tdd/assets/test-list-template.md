# Test List Template

## Coverage and Applicability

Use the project's test list format when available. Otherwise, use this template to record test cases, planned coverage, and the decisions that affect them. For implementation, also include the baseline, execution evidence, and final verification results. Combine related sections and omit inapplicable sections and fields.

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

<Identify the observable interfaces, focused tests, related regression checks,
and required final checks with their targets and prerequisites. For execution,
specify the focused command or procedure and any applicable selector. When
recording the baseline, include the tested state, commands or procedures,
results, skips, and pre-existing failures.>

## Test Cases

<List cases in execution order. Use the initial state, input or action, and
observable outcome to distinguish cases. Indicate cases that cover existing
behavior, reproduce a reported defect, or belong to a parameterized test
where that affects execution or interpretation.>

| Case ID     | Scenario                                            | Expected Outcome                                        | Source                                                                                   | Test Scope                          | Status                                           |
| ----------- | --------------------------------------------------- | ------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ----------------------------------- | ------------------------------------------------ |
| <Stable ID> | <Relevant precondition and concrete input or event> | <Expected value, property, error, or observable effect> | <Requirement, contract, decision, derivation, or observed behavior for characterization> | <Scope at the observable interface> | <Case state supported by the available evidence> |

## Coverage

<Map behaviors to cases when the connection needs explanation. For missing
coverage, identify the impact and any approved exclusion or required action.>

| Behavior or Criterion                    | Coverage                                 |
| ---------------------------------------- | ---------------------------------------- |
| <Behavior or stable criterion reference> | <Case IDs or reason coverage is missing> |

## Test Doubles

<For each material double, identify the boundary, the behavior it
represents, and the source or conformance check that supports it.
Describe any limitation that affects how the test result can be used.>

## Execution Evidence

<Record each observation with the tested state, command or procedure,
relevant output, and any applicable selector and exit status. Group case IDs
that share an observation. For behavior-preserving refactors, record passing
checks before and after the change. Retain partial evidence and cite the
source of existing-behavior coverage.>

| Case IDs | Observation                                                         | Command or Procedure                            | Result and Tested State                                     |
| -------- | ------------------------------------------------------------------- | ----------------------------------------------- | ----------------------------------------------------------- |
| <IDs>    | <Cycle stage, existing-behavior coverage, or before/after refactor> | <Steps or command with any applicable selector> | <Observed result or current blocker, with the tested state> |

## Test Sensitivity

<Record the realistic mistake, the test and assertion that would expose it,
and the difference from the expected result. Distinguish a reasoned
prediction from a tool result and describe any detection limits.>

## Final Verification

<Record the final candidate, commands or procedures, actual results,
and differences from the baseline. Identify skips, outstanding checks,
approved exclusions, and whether the work is complete, partial, or blocked.>
```
