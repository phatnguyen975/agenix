# Code Review Template

## Coverage and Applicability

Use this outline when a candidate has been assessed. For a confirmed empty comparison, report the comparison and its empty result as directed in [Establish the Candidate](../SKILL.md#1-establish-the-candidate).

Keep the reviewed candidate and scope, coverage, findings, verdict, and any material gaps. Include actual verification results when checks or prior evidence were considered. Omit inapplicable metadata and sections without evidence, and make any scope limitation that affects the verdict visible.

Use Spec Traceability when applicable requirements were assessed. If an applicable requirement could not be assessed, explain the coverage gap. Include Questions for material uncertainty remaining after reconciliation. Include Additional Observations or Remediation Order when they add material information.

## Document Structure

Replace the angle-bracket prompts with actual content. End each metadata line except the last with two spaces. Use [Finding Record](../references/findings.md#finding-record) and [Coverage Status](../references/sub-agent-roles.md#coverage-status) for the stable fields. Apply [Verification](../SKILL.md#verification) before delivering the report.

```markdown
# Code Review: <Change or Scope Name>

> **Review Date:** <Date in the project convention or YYYY-MM-DD>  
> **Target:** <PR, branch, commit, working-tree scope, supplied diff, or files>  
> **Candidate:** <Exact head, captured snapshot, or supplied artifact>  
> **Comparison Base:** <Exact base and target base if different, when applicable>

## Summary and Verdict

**Verdict:** <Request Changes, Inconclusive, Approve with Comments, or Approve>

<Explain the decision with verified finding IDs and material unresolved
coverage when present. Report severity totals for the verified findings
and give the key impacts or next decision.>

## Scope and Inputs

<Identify the reviewed diff or file scope, change intent, relevant context,
applicable spec and standards with source references, and exclusions. Note
the actual execution mode and any reason coverage was focused or partitioned.>

## Coverage

| Axis   | Status                                   | Examined Scope or Reason | Material Limits                                   |
| ------ | ---------------------------------------- | ------------------------ | ------------------------------------------------- |
| <axis> | <Completed, Partial, Failed, or Skipped> | <scope or reason>        | <unavailable evidence, unassessed scope, or none> |

## Verification Results

| Check and Candidate                                       | Result                       | Evidence or Reason                                        |
| --------------------------------------------------------- | ---------------------------- | --------------------------------------------------------- |
| <command, manual check, or supplied result and its scope> | <Passed, Failed, or Not Run> | <observed result and conditions, or unavailable evidence> |

## Findings

<Repeat the following record for each verified finding. If the reviewed scope
produced none, state that outcome with the coverage established above.>

### <Finding ID> — <Defect Title>

- **Axis and Category:** <owning axis and checklist topic or governing rule>
- **Severity and Confidence:** <severity and confidence>
- **Location:** <verified path and lines or precise supplied artifact anchor>

**Evidence**

<Minimal verified candidate excerpt or precise reference. Include the
governing source where needed to establish the problem.>

**Problem and Impact**

<Explain what happens, the triggering conditions, and who or what is affected.
State any remaining confidence limit.>

**Recommendation**

<Describe an actionable fix that addresses the cause.>

**Fix Verification**

<Describe a specific check, invariant, or behavior that proves resolution.>

**Related**

<Link relevant finding or requirement IDs when they aid remediation.>

## Questions

| ID            | Axis   | Location or Source                      | Uncertainty            | Needed to Resolve                                                    |
| ------------- | ------ | --------------------------------------- | ---------------------- | -------------------------------------------------------------------- |
| <question ID> | <axis> | <relevant location or governing source> | <material uncertainty> | <evidence or decision still needed, and who can provide it if known> |

## Spec Traceability

| Requirement          | Source and Obligation           | Status                                  | Evidence or Limit                                                          |
| -------------------- | ------------------------------- | --------------------------------------- | -------------------------------------------------------------------------- |
| <source or local ID> | <section and atomic obligation> | <status from the spec-compliance guide> | <evidence, linked finding or question, or reason it could not be verified> |

<Describe material changed behavior with no documented requirement when it
affects the review and does not independently support a finding.>

## Additional Observations

<Include relevant positive evidence or clearly labeled observations outside
the reviewed scope when useful to the reader.>

## Remediation Order

<Reference findings and their dependencies when the order of fixes affects
verification, rollout, or release risk.>
```
