# Work Items

Apply the same work-item definitions, lifecycle transitions, live status updates and readiness rules in every tracking mode. Parentage establishes outcome coverage; explicit `depends-on` links determine execution order.

## Identity and Coverage

| Item    | Example ID    | Required Definition                                                                             | Allowed Dependencies        |
| ------- | ------------- | ----------------------------------------------------------------------------------------------- | --------------------------- |
| Feature | `F003`        | Outcome, priority, requirements, references and acceptance scope                                | Other features              |
| Ticket  | `F003-T02`    | Parent feature, outcome, type, scope, priority, acceptance references and source references     | Tickets in the same feature |
| Task    | `F003-T02-01` | Parent ticket, outcome, acceptance references, observable criteria and verification commitments | Tasks in the same ticket    |

Number features within the project with at least three digits, and number tickets within a feature and tasks within a ticket with at least two digits, expanding as needed. Start each sequence at `1`, increment the highest allocated number including canceled items, sort numerically and never reuse an allocated ID. Assign one owner at a time for ID allocation, shared plan edits and final acceptance; check merged and in-flight allocations before publishing and preserve competing edits until ownership and merge order are agreed.

Use full Agenix IDs in invocations, branches, commits, reviews and tracker mappings. Trace every acceptance criterion and required integration check from the feature to the tickets covering it, and from each ticket to its tasks. Ticket `type` (`feature | fix | refactor | test | chore`) and lowercase `scope` describe engineering work independently of the tracker's work type; keep each feature record in Git in every mode and store tickets and tasks in the configured tracker:

| Mode                                                   | Ticket                        | Task                   |
| ------------------------------------------------------ | ----------------------------- | ---------------------- |
| [Local](trackers/local.md#record-selection)            | YAML record                   | Embedded task          |
| [GitHub Issues](trackers/github.md#status-mapping)     | Issue                         | Native sub-issue       |
| [Jira Cloud](trackers/jira.md#work-types-and-statuses) | Configured standard work type | Native child work type |

## Lifecycle and Live Status

Use `status` as the sole lifecycle field with these six lowercase values across every tracking mode:

| Status        | Meaning                                                                                                                   |
| ------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `blocked`     | Unstarted work with at least one unmet dependency.                                                                        |
| `ready`       | Unstarted work with no dependencies or all dependencies verified complete.                                                |
| `in-progress` | Feature behavior specification is approved, or ticket or task implementation has started.                                 |
| `in-review`   | Work is ready for or undergoing review, human verification, merge or integrated feature acceptance.                       |
| `done`        | Record declares success; completion still requires [verified evidence](verification-and-evidence.md#completion-criteria). |
| `canceled`    | A person approved withdrawal. The item remains historical and can never satisfy a dependency.                             |

Task planning (`build <ticket-id> tasks`) does not start ticket implementation, and interruptions, missing permissions, environment errors or failed checks never advance status. Update statuses live as work progresses in every mode:

- **Local mode.** Write status updates directly to the owned ticket YAML in the worktree as each step progresses and commit them with the next authorized publication; never create a status-only commit or PR.
- **Remote modes.** Apply authorized live tracker transitions immediately at each stage change and confirm them by read-back; never close a ticket to `done`, or cancel any item (`canceled`), without explicit approval and verified evidence.

Keep parent and child statuses synchronized as delivery advances:

- **Implementation starts.** Starting a task moves it to `in-progress` and moves its parent ticket to `in-progress` if still `ready`.
- **Task local work finishes.** Move an automated task directly to `done` once self-review and all local checks pass with no remaining manual or CI checks. Otherwise move it to `in-review`; a failed manual check returns it to `in-progress`, while passing manual or PR checks allow closing it to `done`.
- **Ticket ready for review.** Once no tasks remain `ready` or `in-progress` and combined regression checks pass, move the ticket to `in-review` and keep it in `in-review` through `review`, finding fixes and `ship` until verified post-merge completion allows closing it to `done`.
- **Feature lifecycle.** Move the feature to `in-progress` when `spec behavior` is approved, to `in-review` when whole-feature acceptance begins and propose `done` on that PR once acceptance passes.

## Dependency Evaluation

Evaluate dependencies on item selection or resumption, before publication or merge and whenever a prerequisite changes, rechecking affected direct dependents and reporting newly eligible work without starting or closing it. Run the [read-only status assessment](verification-and-evidence.md#read-only-status-assessment) for the selected item; its `ready` field evaluates prerequisites only, so verify parent state, merged plan availability, phase inputs and ownership separately and treat unknown results as unresolved.

1. **Resolve the graph.** Inspect the selected item, parent, approved definitions and dependency mappings, rejecting missing or duplicate IDs, self-dependencies, out-of-scope targets, canceled prerequisites, human-only prerequisites and cycles.
2. **Verify prerequisites.** Require [verified completion](verification-and-evidence.md#completion-criteria) for every prerequisite, using the refreshed default branch, PR, CI and tracker evidence for features and tickets and the ticket branch or verified native children for tasks.
3. **Compute readiness.** If required evidence is unavailable, retain the recorded status and pause only dependent actions; otherwise apply computed readiness (`blocked` or `ready`) immediately to unstarted work, noting that a ticket may be `ready` while its feature plan still awaits merge.
4. **Persist updates.** Save or transition updated readiness statuses under the [live status rules](#lifecycle-and-live-status) without starting or closing work.

Within a single `build <ticket-id> implement` invocation, a passing local check may provisionally unblock a dependent task from `blocked` to `ready` when it proves the planned prerequisite. Revalidate that prerequisite after any interruption or relevant change; outside that batch, always require verified completion.

## Changes to Approved Work

Approval fixes the outcome, scope, dependencies, acceptance criteria and verification commitments defined at that stage. Later planning supplies details such as initial tasks, while assignments, live progress, evidence and native mappings update as work advances without altering the approved definition.

| Situation                                            | Action                                                                                |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------- |
| Active task fails its check                          | Fix the implementation within the task against its existing criteria.                 |
| Open, unmerged ticket needs additional work or fixes | Run `build <ticket-id> tasks` to add new tasks, including fixes to completed work.    |
| Open feature needs additional tickets or repair      | Run `plan <feature-id>` to add tickets against the merged baseline.                   |
| New outcome or follow-up after feature completion    | Run `product features`; revisit `product requirements` first if requirements changed. |

- **Additions and amendments.** Give every addition a new ID, link its origin and recheck coverage and dependencies. For approved-definition or contract amendments, preserve the prior revision, update affected references, checks and approvals, resolve ticket-local fixes on the ticket branch and merge shared amendments before dependent work resumes.
- **Cancellation.** Only a person may cancel unfinished work: through `product features` for a feature, `plan <feature-id>` for a ticket and `build <ticket-id> tasks` for a task. Record the reason, every affected child or dependent disposition, who canceled it, the ISO 8601 date and a durable decision reference while preserving original definitions, history and merged effects.
- **Parent completion.** A feature or ticket can finish only when at least one child delivered work and the non-canceled deliveries cover its full approved acceptance scope. Otherwise agree on replacement work or cancel the unfinished parent.

## Remote Publication

Publish remote items using the [authority granted for the request](workflow-control.md#prerequisites-and-authority). Render descriptions from [native-ticket.md](../templates/tracking/native-ticket.md) and [native-task.md](../templates/tracking/native-task.md) following the [template rules](project-content.md#using-shared-templates), keeping mutable status, assignment, task mappings, results, decisions and cancellations in native tracker fields and parent discussions so approved descriptions remain intact.

1. **Validate the batch.** Check permissions, limits, required fields, hierarchy and saved mappings for the full batch, presenting readable drafts with the full Agenix ID prefix in every title and concise Markdown links (`[label](url)`) for pinned URLs.
2. **Verify ownership.** Resolve the ticket's current assignees before creating child tasks; pause if ownership is missing, ambiguous or ineligible. Record the approved task plan in the parent discussion, assign each new task to those same owners at creation and coordinate later reassignment of open tasks explicitly.
3. **Publish in order and read back.** Create prerequisite items before dependents so returned native URLs can populate dependent descriptions before creation. Capture returned keys and URLs immediately and verify identity, parent, assignees, mapped status, Jira work type and blocking link direction across all pages, reconciling conflicting tracker automation and evaluating approved dependency IDs directly when native links are unavailable.
4. **Record verified mappings.** Store link-only ticket mappings (`id`, `key`, `url`) in `feature.yaml` and task keys and URLs in the parent ticket discussion, confirming ticket mappings against the merged feature plan before starting implementation.
5. **Reconcile uncertain writes.** Match by exact Agenix ID, parent and returned identifiers before retrying, allowing for delayed search visibility. An empty search alone never justifies a duplicate create; follow [recovery](workflow-control.md#interruption-and-completion) for unresolved matches.
