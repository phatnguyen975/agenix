# Findings

## Finding Record

A finding describes one supported problem in the reviewed scope. Establish what the candidate does, why that behavior or condition matters, and what would show that the fix works.

| Field                   | Required Content                                                                                                                               |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| ID and Title            | A final ID assigned by the coordinator and a concise title naming the problem.                                                                 |
| Axis and Category       | One owning axis and the applicable checklist topic, contract, or documented rule.                                                              |
| Severity and Confidence | Independent assessments using the criteria below.                                                                                              |
| Location                | Exact affected path and line range verified against the reviewed snapshot. Include separate locations if needed to demonstrate a shared cause. |
| Evidence                | A minimal excerpt or precise reference to candidate code, configuration, governing sources, or actual verification output.                     |
| Problem and Impact      | The consequence, affected users or systems, and conditions under which it occurs. Identify unverified context that affects the assessment.     |
| Recommendation          | An actionable, proportional correction that addresses the supported cause.                                                                     |
| Fix Verification        | A specific check, observable behavior, or invariant that would establish resolution.                                                           |
| Related                 | Other finding or requirement IDs when there is a useful dependency or relationship. Omit when none.                                            |

Use `path:start-end` for the identified candidate snapshot. Use `path@base:start-end` for deleted lines and identify the deleted hunk. For a supplied diff, verify path and side-specific coordinates from the artifact and say that the underlying checkout could not be verified when only the artifact is available. If exact file coordinates are unavailable, cite the exact artifact, section, or hunk that supports the finding and state the location limit.

Use titles and evidence locations to identify related findings in draft axis results. The coordinator assigns final finding IDs and resolves cross-references during aggregation. For security findings, follow the evidence guidance in the [security checklist](axis-security.md).

## Finding Ownership

Choose the axis responsible for the root cause and correction. Merge duplicate observations that describe the same defect and fix, retaining the strongest evidence. Keep separate findings for independently actionable causes even when they share code. Refer an observation to the owning axis before counting it.

| Axis            | Owns                                                                                                                    | ID Prefix |
| --------------- | ----------------------------------------------------------------------------------------------------------------------- | --------- |
| implementation  | Defects in logic, design, maintainability, project rules, compatibility, and operations that lack a more specific owner | IMP       |
| testing         | An independently actionable shortfall in test coverage, validity, or reliability                                        | TST       |
| spec-compliance | A demonstrable requirement or non-goal divergence whose corrective work is defined by the governing requirement         | SPC       |
| performance     | Unacceptable runtime cost or resource use under the applicable workload or budget                                       | PRF       |
| security        | A weakness in a security control or trust boundary with supported consequences                                          | SEC       |
| user-facing     | A usability, accessibility, or localization problem in the direct user experience                                       | UXF       |

Use the axis that owns the specific defect when a missing or defective control also violates a requirement. For example, an authorization defect belongs to security and a retry guard placed after a write belongs to implementation. Use spec-compliance when the obligation gap itself defines the problem, such as an explicitly required workflow being omitted. Preserve traceability to the finding in either case.

Keep independently actionable test gaps when a production fix would leave the checks ineffective. A removed retry case and a loose assertion for a distinct operation can require separate test corrections.

Assign finding IDs sequentially by owning axis when issuing a new report, such as `IMP-01`. Keep stable IDs for persisting findings when revising an existing report and update references when findings are merged or removed. Order by severity and indicate remediation dependencies when they affect priority.

## Severity

| Level    | Criteria                                                                                                                                     |
| -------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Critical | Severe impact is realistically reachable or a critical invariant is broken, such as major data loss or a core operation becoming unusable.   |
| High     | Material impact is plausible under realistic conditions, such as a serious compatibility break or a regression on a common path.             |
| Medium   | The consequence is meaningful but bounded, such as a significant edge-case, a localized maintainability problem, or a material coverage gap. |
| Low      | The change has a concrete, limited impact and the improvement is optional.                                                                   |

Calibrate using reachability, affected users or systems, reversibility, and impact. A mandatory rule or important axis does not set severity by itself. Explain an unverified condition when it affects calibration and choose a level supported by the evidence.

## Confidence

| Level  | Criteria and Handling                                                                                                                                |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| High   | Direct evidence establishes the problem and its relevant conditions. Include it as a finding.                                                        |
| Medium | Available evidence supports the problem under a realistic condition, with a material context limit. Include it as a finding and identify that limit. |
| Low    | A missing premise or unresolved source prevents substantiation. Record a Question.                                                                   |

## Exclusions

- Omit pre-existing issues the candidate did not introduce, expose, or materially affect. In an explicit current-file review, existing defects in those files may be in scope.
- Summarize duplicate low-level tool diagnostics in verification results. Keep substantive defects with their own evidenced impact even when a tool can detect them.
- Omit personal preference, speculative future needs, stylistic polish without a governing rule or practical consequence, and behavior permitted by applicable sources.
- Keep out-of-scope material as context or a separately labeled observation when useful. Give it no finding ID and exclude it from verdict counts.

## Questions

The coordinator resolves draft questions from the available sources or authorized checks. Ask the caller for a decision or missing information when the review depends on their input. Carry unresolved material limitations into the verdict.

Give each remaining question a `Q-01` style ID, axis, location or source, and the evidence or decision still needed. Link relevant findings or requirements where useful. Keep supported findings even if a related question remains open.

## Verdict

Apply these rules in order. Count in-scope verified findings from [Completed and Partial scopes](sub-agent-roles.md#coverage-status). Disclose every coverage limitation that affects the result. Requested exclusions narrow the verdict scope, and missing material evidence within that scope remains unresolved.

| Verdict               | Condition                                                                                                             |
| --------------------- | --------------------------------------------------------------------------------------------------------------------- |
| Request Changes       | At least one Critical or High finding is confirmed.                                                                   |
| Inconclusive          | No Critical or High finding is confirmed, and a material question or coverage gap could change the scoped conclusion. |
| Approve with Comments | Coverage supports the scoped conclusion and only Medium or Low findings remain.                                       |
| Approve               | Coverage supports the scoped conclusion and no findings remain.                                                       |

Use Inconclusive for a nonempty candidate when no selected axis could provide a reliable assessment. State the applicable scope and its limit. Treat the verdict as a review recommendation. Merge, release, and remediation require separate authority.
