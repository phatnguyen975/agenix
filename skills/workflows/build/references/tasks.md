# Plan Ticket Tasks

## Inputs and Applicability

Run `build <ticket-id> tasks` for an initial plan or a [change to approved work](../../../../references/work-items.md#changes-to-approved-work) within the open ticket. Compare the ticket's outcome, exclusions, `covers` and references with the feature specification, applicable contracts, data impact, UI prototype and delivery strategy. Inspect the affected code, scope instructions, test strategy and verified operations in `docs/project/environment.yaml`.

Reconcile existing tasks, approvals, evidence and review findings before allocating IDs. Route fixes covered by unfinished tasks to `build <ticket-id> implement` and work outside the ticket to its owning workflow. If the approved plan needs no changes, reuse it without republishing.

## Method

1. **Define observable changes.** Apply [Work Breakdown Planning](../../../capabilities/work-breakdown-planning/SKILL.md) in `Recursive` mode to divide the ticket into directly implementable, independently checkable tasks. Give each task a [full ID](../../../../references/work-items.md#identity-and-coverage), behavior to preserve, precise source references, observable criteria and the acceptance or integration IDs it covers. Add explicit dependencies only on tasks in this ticket.
2. **Design verification.** Select the [verification method](../../../../references/verification-and-evidence.md#verification-methods), level, environment, expected result and verified `checks` operation IDs from `docs/project/environment.yaml` (reporting any missing capability rather than inventing IDs). Default to `test-first`, obtain approval for each `test-after` exception and specify the procedure and reviewer for `manual` judgments. Require a local automated check for every prerequisite task, reserving `manual` with `checks: []` for tasks with no dependents.
3. **Close coverage gaps and check timing.** Use [TDD](../../../capabilities/tdd/SKILL.md) for missing boundary or failure cases, [React Testing](../../../toolkits/web/react-testing/SKILL.md) for gaps in React coverage and [Accessibility](../../../toolkits/web/accessibility/SKILL.md) for keyboard, focus or recovery criteria. Identify required PR jobs in the criteria, assign human judgments to `review` and leave checks requiring the merged result to the ticket or feature.
4. **Revise existing work.** Add tasks with new IDs for additional obligations or fixes to completed work, linking each to its origin. Require explicit human approval to cancel an unfinished task and record the reason and disposition of each dependent. Preserve prior definitions and evidence, resolving gaps with replacement tasks or referring ticket cancellation to `plan <feature-id>`.

## Outputs and Checks

1. **Verify and prepare records.** Apply the [breakdown checks](../../../capabilities/work-breakdown-planning/SKILL.md#verification), tracing every ID in the ticket's `covers` to non-canceled tasks and verifying the dependency graph, check timing and initial `ready` or `blocked` statuses without changing the ticket's status.
   - **Local:** Populate `tasks` in `docs/features/<feature-id>/tickets/<ticket-id>.yaml` from [local-ticket.yaml](../../../../templates/tracking/local-ticket.yaml) and run [artifact validation](../../../../references/project-content.md#artifact-validation) (`--phase build --scope <ticket-id> --baseline <full-sha>`).
   - **GitHub or Jira:** Draft [native-task.md](../../../../templates/tracking/native-task.md) files at `.agenix/drafts/issues/<task-id>.md` without unfilled placeholders or author comments, confirm the parent ticket's assignees (pausing if missing or ineligible) and preflight the batch under [remote publication](../../../../references/work-items.md#remote-publication).
2. **Request approval.** Present the task plan, coverage, dependencies, exceptions, checks and proposed Git or tracker writes for explicit approval.
3. **Publish the approved plan.**
   - **Local:** Revalidate any approved updates, commit the task plan and push the ticket branch as authorized.
   - **GitHub or Jira:** Create sub-issues or subtasks in dependency order with the parent's assignees, set initial statuses and supported blocking links, read back all children to verify fields and links, and post the approved plan comment in the parent discussion citing every task ID, native key and URL.

## Next Action

Recommend `build <ticket-id> implement` once the published plan matches the approved candidate and local work remains. If only human judgments or PR checks remain, report those checks and recommend `review <ticket-id>` once the combined result has passed local verification.
