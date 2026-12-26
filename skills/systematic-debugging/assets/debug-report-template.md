# Debug Report Template

## Coverage and Applicability

Include the scope, symptom, investigation result, evidence, and material limits. Combine related sections and omit inapplicable fields or sections. Explain how missing evidence or checks affect the conclusion. Follow [Outputs](../SKILL.md#outputs) for each issue and omit the overall outcome when results differ or a decision is pending.

## Document Structure

Replace the angle-bracket prompts with actual content. End each metadata line except the last with two spaces. Use the verification table for comparable checks and describe other evidence in the most useful form. Apply [Verification](../SKILL.md#verification) before delivery.

```markdown
# Debug Report: <Symptom or Affected Operation>

> **Report Date:** <Date in the project convention or YYYY-MM-DD>  
> **Scope:** <Requested diagnosis, fix, or mitigation and affected area>  
> **Candidate:** <Revision, build, deployment, or identifiable working state>  
> **Outcome:** <Diagnosed, Resolved, Mitigated, or Unresolved for the assessed scope>

## Summary

<Summarize the failure, observed impact, findings, and pending decisions.
Give the outcome for each completed investigation when results differ.
Distinguish verified mitigations from fixes and identify what remains open.>

## Symptom and Context

- **Expected:** <Observable behavior and the source that establishes it>
- **Actual:** <Observed error, value, behavior, or measurement with units>

<Describe the relevant environment, versions, inputs, and reproduction or
observation procedure. Identify the conditions that distinguish working and
failing cases, including the frequency and exposure when known.>

## Investigation and Root Cause

<Explain how the investigation narrowed the failure. For each confirmed
cause, identify the defect or boundary, mechanism, known trigger, prediction,
and decisive observation. If the cause remains uncertain, separate ruled-out
explanations from open hypotheses and identify the missing evidence.>

## Changes

<Explain what changed, where, and why. Distinguish retained fixes,
reverted attempts, and temporary mitigations. Include material scope
decisions and any incomplete restoration. For each retained mitigation,
describe how to roll it back, when to end it, and who owns it if known.>

## Regression Coverage

<Describe the behavior checked and how sensitivity to the defect was tested.
Link the check to its verification evidence. Explain any coverage gap,
including unverified sensitivity or reliance on manual checks.>

## Verification

<Cover the baseline, original scenario, regression check, mitigation,
related project checks, and cleanup as applicable. Distinguish supplied
observations from checks you ran. For measurements, include conditions,
sample sizes, variation, and comparison criteria.>

| State and Check                             | Observation                                                    | Assessment                                   |
| ------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------- |
| <Candidate and command or manual procedure> | <Actual result, exit code, measurement, or reason unavailable> | <What this establishes or leaves unverified> |

## Remaining Issues and Follow-ups

<Identify residual risks, unresolved symptoms, and the next useful action
or decision for each. Include owners when known and distinguish optional
prevention work from pending fixes.>
```
