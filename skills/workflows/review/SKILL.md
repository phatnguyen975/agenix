---
name: review
description: Assess ticket changes and evidence against approved specification and checks before delivery.
disable-model-invocation: true
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Agenix Review

## Purpose and Scope

Assess one ticket against its approved specification and verification commitments. Keep the implementation read-only and route fixes to `build`. Only approved review records and task status updates may change during review.

## Invocation

Follow [Workflow Control](../../../references/workflow-control.md) to validate `review <ticket-id>` with one full ticket ID and no step. End every invocation with the [closing report](../../../references/workflow-control.md#interruption-and-completion).

## Inputs and Applicability

1. **Ticket and ownership.** Confirm the feature plan merged and required checks passed. Resolve the ticket through `docs/features/catalog.yaml` and `docs/features/<feature-id>/feature.yaml`, verify ownership of the existing [ticket branch and worktree](../../../references/git-publication.md#branches-and-pull-requests) and stop without writing if the ticket is `canceled` or already verified `done`. Load only the guide selected by `tracking` in `docs/project/settings.yaml` for [Local](../../../references/trackers/local.md), [GitHub Issues](../../../references/trackers/github.md) or [Jira Cloud](../../../references/trackers/jira.md), matching the open, unmerged ticket and approved tasks to their owning records.
2. **Prerequisites.** Run [`verify-status.py`](../../../references/verification-and-evidence.md#read-only-status-assessment) for the ticket with `--repository <owner>/<repo>` for remote tracking or any dependencies. When `depends-on` is non-empty, also pass verified UTF-8 JSON evidence via `--evidence --input <path>`. Require `ready: true`, no blockers and [verified completion](../../../references/work-items.md#dependency-evaluation) of every prerequisite.
3. **Candidate.** Identify the comparison base, exact ticket revision and any existing PR. For full review, require a published candidate with passing local build and regression checks and a ticket in `in-review`. Otherwise require an explicitly approved partial handoff naming the contract question and limits. Stop without writing if the candidate or prerequisites cannot be established.

## Method

### Check the Contract First

Read the feature's `spec.md`, applicable interface contracts, data impact, UI prototype and governing project and scope instructions. Trace the ticket and task criteria to the approved behavior, integration checks and exposure boundary. Resolve conflicting or incomplete requirements before judging implementation conformance.

For a partial handoff, examine only the named contract question and skip implementation assessment and manual acceptance. Present the options and their impact on consumers, tests and approvals. Resolve ticket-local corrections on the ticket branch and route shared amendments under [changes to approved work](../../../references/work-items.md#changes-to-approved-work).

### Assess the Implementation

Use [Code Review](../../capabilities/code-review/SKILL.md) as the primary review method for the full ticket diff against the approved base. Assess correctness, maintainability, security, performance, test coverage and regressions in affected consumers, rechecking earlier findings and inspecting underlying outputs before reusing evidence. Run relevant verified operations in isolation to resolve gaps, tearing down disposable services and local servers afterward and storing any raw browser evidence under `.agenix/evidence/<ticket-id>/`.

Load a supporting skill only for a specific risk that `code-review` and available evidence cannot resolve, applying only its relevant checks without starting design or implementation work. Resolve named web skills at `../../toolkits/web/<name>/SKILL.md`.

| Risk to Verify                     | Supporting Method                                                                                                                                               |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Network or messaging compatibility | [API Contract Design](../../capabilities/api-contract-design/SKILL.md) for producers, consumers and version changes                                             |
| Persistence or migration safety    | [Data Impact Analysis](../../capabilities/data-impact-analysis/SKILL.md) for existing data, rollout order and recovery                                          |
| Pipeline changes                   | [CI/CD Engineering](../../capabilities/ci-cd-engineering/SKILL.md) for triggers, permissions and gate coverage                                                  |
| Web verification                   | `playwright-cli` for missing browser evidence, `accessibility` for unresolved access barriers or `web-perf` for performance measurements                        |
| React or Vitest                    | `vercel-composition-patterns` for component APIs, `vercel-react-best-practices` for rendering or loading, `react-testing` for React tests or `vitest` for setup |

For UI changes, compare browser evidence from the actual frontend with the approved design, component states and prototype journeys across affected layouts. Distinguish implementation defects from proposals to change the design. Refer shared design changes to `architecture ui` and feature interactions to `spec <feature-id> ui`.

### Verify Manual Criteria

Follow each planned [manual procedure](../../../references/verification-and-evidence.md#verification-methods) on the reviewed candidate. Present the expected and observed results to the designated reviewer and obtain their actual judgment. Keep missing judgments pending and distinguish failed behavior from unavailable evidence.

## Outputs and Checks

1. **Report the assessment.** For a full review, apply [review verification](../../capabilities/code-review/SKILL.md#verification) and present the base, reviewed revision, coverage, findings with evidence and impact, manual results, residual risks, pending checks and verdict in chat. For a partial handoff, report only the contract question and its consequences.
2. **Confirm the decision.** Request the human decision and explicit authority for the proposed record changes and publication. A contract decision, technical verdict or approved fix plan cannot authorize delivery. Recheck the candidate and governing inputs before writing, reassessing affected changes and renewing approval for material differences.
3. **Apply approved updates.** Bind [decisions and evidence](../../../references/verification-and-evidence.md#evidence-and-decisions) to the reviewed revision and pin source links to that revision. For a partial handoff, record only the contract decision and preserve lifecycle states. For a full review, keep the ticket in `in-review` through fixes and apply [task status updates](../../../references/work-items.md#lifecycle-and-live-status). Return tasks that fail manual verification to `in-progress`, keep tasks awaiting PR checks in `in-review` and mark tasks `done` only after all required checks pass.
4. **Publish and verify.** Follow [candidate publication](../../../references/git-publication.md#candidate-publication) on the same ticket branch. Leave implementation PR creation and delivery to `ship`.
   - **Local.** Append manual results to the affected tasks' `results` and the human decision to `decisions` in `docs/features/<feature-id>/tickets/<ticket-id>.yaml`. Run [artifact validation](../../../references/project-content.md#artifact-validation) with `validate-artifacts.py --phase review --scope <ticket-id> --baseline <full-sha>` against the current default branch. Commit and push only the approved record changes and verify the new head preserves the reviewed implementation.
   - **GitHub or Jira.** Draft the parent ticket comment at `.agenix/drafts/reviews/<ticket-id>.md` under the [private workspace rules](../../../references/project-content.md#private-workspace). Pass the UTF-8 draft via `--body-file` for GitHub or use `jira.py` with UTF-8 JSON via `--input` under `.agenix/scratch/`. Read back the comment and authorized transitions against the correct parent and task IDs.

## Next Action

- **Existing task.** Recommend `build <ticket-id> implement` when an unfinished approved task covers the fix.
- **New task.** Recommend `build <ticket-id> tasks` for additional obligations within the ticket, including fixes to completed tasks.
- **Shared change.** Return to the affected `spec` step or earlier owning decision. Require the shared amendment to merge and revalidate affected plans before resuming implementation.
- **Approved implementation.** Recommend `ship <ticket-id>` after a person approves the current implementation and review publication is verified. Require all blocking findings to be resolved and all local checks and manual judgments to pass. Only checks requiring the implementation PR or merged result may remain pending.
