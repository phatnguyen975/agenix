# Code Simplification Template

Replace placeholders with observed results. End each metadata line except the last with two spaces. Use `Completed` when the requested work and its required checks are finished, including a justified no-change result. Use `Partial` when part of the requested work is verified and the rest remains open. Use `Blocked` when a missing prerequisite or failed check prevents verified completion of any part of the request.

```markdown
# Code Simplification: <Scope Name>

> **Outcome:** <Completed, Partial, or Blocked>  
> **Date:** <YYYY-MM-DD>  
> **Candidate:** <Revision or identifiable workspace state, including relevant uncommitted changes>

## Summary

<State the clarity problem, the result, and any limit that affects the outcome.>

## Scope

<Identify the files or functions assessed and the boundaries relevant to this pass.>

## Changes

- **<File or Function>:** <Describe the retained transformation, why the
  code is easier to follow, and the behavior preserved. Link to the diff
  or add a short labeled snippet when helpful.>

<If there are no retained edits, state the reason. For read-only work,
use a Findings section here.>

## Verification

<Record material baseline, incremental, and final checks, including semantic
diff inspection where applicable. Combine rows for the same check on the
same candidate. Use PASS or FAIL for a check that ran, NOT RUN when a
relevant check could not run, and NOT APPLICABLE when a check does not apply.>

| Stage or Candidate | Command or Inspection          | Result   | Evidence or Limit           |
| ------------------ | ------------------------------ | -------- | --------------------------- |
| <State Checked>    | <Actual Command or Inspection> | <Status> | <Observed Result or Reason> |

## Remaining Items

<Name each blocker, deferred finding, or unresolved workspace state and the
next action it needs. Omit this section when there are no remaining items.>
```
