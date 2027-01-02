# Implement Ticket Tasks

## Inputs and Applicability

Run `build <ticket-id> implement` directly when the open ticket has a current, approved task plan. Verify the plan against the published ticket branch in local mode or the parent discussion and native children in remote mode. Reconcile task IDs, criteria, dependencies, verification commitments and prior results with the current candidate. If the plan is missing, stale or incomplete, return to `build <ticket-id> tasks` before implementation.

Read the root `AGENTS.md` and follow its scope instructions through every ancestor to each affected module or release unit `README.md`. Inspect the relevant specification, contracts, conventions, test strategy, code, callers and operations in `docs/project/environment.yaml`. Establish a reproducible baseline and distinguish existing failures from regressions. On resumption, recheck any provisional dependencies before selecting work.

## Method

Use [Incremental Implementation](../../../capabilities/incremental-implementation/SKILL.md) with the approved tasks. If a contract is ambiguous, pause affected work and identify the decision needed. Repeat the following loop in one invocation until no eligible local work remains.

1. **Select the next task.** Reassess [dependencies](../../../../references/work-items.md#dependency-evaluation) and choose the lowest numeric task ID among eligible `ready` or `in-progress` tasks. Skip tasks already awaiting human or PR checks and continue independent work when another task is blocked.
2. **Start work.** Immediately move the selected task to `in-progress` and move its parent ticket from `ready` to `in-progress` if applicable. Write live changes to the local ticket YAML or apply and confirm native transitions before proceeding.
3. **Implement and verify.** Follow the approved [verification method](../../../../references/verification-and-evidence.md#verification-methods) and run the task's verified operations in isolation, tearing down disposable services and temporary artifacts afterward. Keep unfinished behavior within the approved exposure boundary, exercise the real runtime or interface boundary and validate any approved test doubles against the shared contract. Review the change against its criteria and append the tested revision, checks and observed results.
4. **Update progress.** After self-review and passing local checks, move an automated task directly to `done` only when none of its `checks` map to `ci-jobs` in `docs/project/environment.yaml` and no human verification remains. Otherwise move it to `in-review`, including a manual-only task once its procedure and candidate are ready for the reviewer. Keep failed work open, investigate the cause and reevaluate affected dependents immediately.
5. **Recheck local eligibility.** Within this invocation, a passing local automated check may provisionally unblock a dependent when it proves the prerequisite, even while human or PR checks are pending. Record that proof and update the dependent's readiness without closing the prerequisite. After an interruption or relevant change, rerun the affected check on the current candidate before relying on provisional progress again. Outside the batch, require verified completion.

### Implementation Methods

- **Behavior changes.** Use [TDD](../../../capabilities/tdd/SKILL.md) by default for behavior, fixes and executable configuration. Confirm the intended assertion fails before implementing. For an approved `test-after` exception, establish the expected result first and complete the automated checks during implementation. Follow each `manual` procedure, running applicable automated checks and leaving human judgments pending until confirmed.
- **Behavior-preserving changes.** Establish a passing baseline, add characterization tests where needed and use [Code Simplification](../../../capabilities/code-simplification/SKILL.md) for focused refactoring. Rerun affected checks after each change.
- **Unexpected failures.** Use [Systematic Debugging](../../../capabilities/systematic-debugging/SKILL.md) for regressions and failures that differ from the expected assertion. Fix issues within the active task's criteria and return new obligations to task planning.

### Web Implementation

Follow the approved `docs/blueprint/ui-design/` and `docs/features/<feature-id>/ui-prototype/`. Route missing shared design decisions to `architecture ui`, feature interactions to `spec <feature-id> ui` and business behavior to `spec <feature-id> behavior`.

- Use [UI Styling](../../../toolkits/web/ui-styling/SKILL.md) for Tailwind CSS or shadcn/ui styling, [Vercel Composition Patterns](../../../toolkits/web/vercel-composition-patterns/SKILL.md) for reusable React APIs and [Vercel React Best Practices](../../../toolkits/web/vercel-react-best-practices/SKILL.md) for React or Next.js rendering, data fetching and bundle performance.
- Use [React Testing](../../../toolkits/web/react-testing/SKILL.md) for component, hook and page tests and [Vitest](../../../toolkits/web/vitest/SKILL.md) for runner-specific work.
- Replay affected journeys on the actual frontend with [Playwright CLI](../../../toolkits/web/playwright-cli/SKILL.md) or another approved browser method, storing raw artifacts under `.agenix/evidence/<ticket-id>/` and stopping local servers afterward. Apply [Accessibility](../../../toolkits/web/accessibility/SKILL.md) and use [Web Performance](../../../toolkits/web/web-perf/SKILL.md) for performance regressions. Record the browser, viewport, scenario, observed results and gaps.

## Outputs and Checks

1. **Verify the combined result.** Apply [implementation verification](../../../capabilities/incremental-implementation/SKILL.md#verification) to the full diff, including new files. Run combined regression checks and [artifact validation](../../../../references/project-content.md#artifact-validation) with `validate-artifacts.py --phase build --scope <ticket-id> --baseline <full-sha>` against the current default branch. Resolve failures and rerun affected checks. If required local work remains incomplete, report the blocker and stop before requesting publication.
2. **Prepare for review.** Once combined checks pass and no task remains `ready` or `in-progress`, move the ticket to `in-review` (keeping it in `in-review` through review, fixes and delivery) and revalidate updated records.
3. **Request one approval.** Present the verified code and tests, evidence by task, remaining human judgments for `review` and pending PR jobs for `ship`. Propose logical atomic commits stating the purpose, full ticket ID and related task IDs for each. Include the push and intended tracker writes in the same request.
4. **Publish the approved candidate.** Create the agreed commits in order; in local mode, bind final task `results` to the committed revision or tree hash and revalidate updated records before pushing. Confirm the combined diff matches the approved candidate, push once to the ticket branch and verify the published revision and tracker evidence.

## Next Action

Recommend `review <ticket-id>` for the verified, published candidate. If an ambiguous contract prevents completion, obtain explicit approval before recording a partial candidate and its limits on the branch or tracker. Hand it to review solely for a contract decision and keep implementation approval pending.
