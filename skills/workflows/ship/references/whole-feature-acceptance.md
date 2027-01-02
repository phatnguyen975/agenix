# Whole-Feature Acceptance

## Inputs and Applicability

Use this procedure only for the [last ticket](../SKILL.md#identify-the-last-ticket). Confirm every other required delivery has verified completion, counting a qualifying repair pair as one delivery. Hold acceptance if prior evidence is missing or the remaining deliveries leave a coverage gap.

Read `docs/features/<feature-id>/feature.yaml`, `spec.md`, applicable contracts, data impact and UI prototype alongside the test strategy, verified operations and ticket evidence. Move an `in-progress` feature to `in-review` in the ticket worktree when acceptance begins (without a separate status-only commit), leaving the final `feature.yaml` acceptance decision to `ship` even when a ticket task supplied manual browser evidence. For a repair, preserve the original record and failure evidence.

## Method

1. **Prepare the integrated candidate.** Combine the reviewed changes with the current default branch in an isolated environment. Record the base, head and tested integration revision. Use [verified operations](../../../../references/verification-and-evidence.md#verification-methods) from `docs/project/environment.yaml` with isolated services, fixtures and cleanup.
2. **Verify the outcome.** Trace each acceptance criterion and shared quality goal across the delivered tickets. Run distinct applicable ticket checks and complete feature journeys, including failure and recovery paths. Explain why any historical checks no longer apply.
3. **Exercise real integrations.** Verify the actual consumers and providers together across required boundaries, including applicable migrations and compatibility checks. A mock or prototype cannot establish real integration. Confirm that unfinished or unapproved behavior remains inaccessible.
4. **Verify web journeys when applicable.** Replay the integrated frontend with [Playwright CLI](../../../toolkits/web/playwright-cli/SKILL.md) or another approved browser method, storing raw artifacts under `.agenix/evidence/<ticket-id>/` and stopping local servers afterward. Apply [Accessibility](../../../toolkits/web/accessibility/SKILL.md) for required interaction checks and [Web Performance](../../../toolkits/web/web-perf/SKILL.md) for applicable budgets. Record browser, viewport, scenario and observations.
5. **Complete manual acceptance.** Run the agreed procedures and obtain the designated reviewers' judgments on this integrated result. Preserve actual observations, failed checks and missing evidence.

## Outputs and Checks

Present the combined outcome, criterion coverage, quality measurements, integration evidence, manual judgments, pending CI jobs and residual risks for explicit human acceptance. Keep acceptance pending if required local checks or judgments are missing or failed.

After local checks pass and a person accepts the result, append the [acceptance decision](../../../../references/verification-and-evidence.md#evidence-and-decisions) to `decisions` in `feature.yaml` and propose `status: done` (preserving an existing `done` status during a repair) in the same implementation PR. Reuse acceptance only while it covers the actual integration. If the base or queue changes that result, repeat affected checks and renew acceptance for material changes.

## Next Action

Return the accepted candidate to [PR publication](../SKILL.md#publish-the-implementation-pr). Route findings within the ticket through [review and correction](../SKILL.md#next-action). If additional tickets are required, recommend `plan <feature-id>` and reassess the final ticket after the revised plan merges. Ship the current ticket independently only if it is complete and the remaining behavior stays isolated.
