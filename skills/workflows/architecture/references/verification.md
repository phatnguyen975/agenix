# Define the Verification Strategy

## Inputs and Applicability

Run `architecture verification` as the final step of `architecture` after conventions approval. Recheck the merged setup and product revisions, the active architecture branch and any draft PR, confirming that every applicable blueprint file is present, approved and current for the candidate.

## Method

### Design the Strategy

Apply [Test Strategy Design](../../../capabilities/test-strategy-design/SKILL.md) across every supported product boundary to map requirements, risks, quality goals and conventions to checks with observable pass criteria. Specify test levels, tools, targets, fixtures, services, isolation, manual judgments, execution points and required evidence.

For web interfaces, apply [Accessibility](../../../toolkits/web/accessibility/SKILL.md) for observable accessibility criteria and [React Testing](../../../toolkits/web/react-testing/SKILL.md) for React test boundaries, planning real browser checks for rendering and complete journeys. Distinguish checks using contract-based mocks from required real integrations under [verification methods](../../../../references/verification-and-evidence.md#verification-methods).

Render `docs/blueprint/test-strategy.md` with the [test strategy template](../../../capabilities/test-strategy-design/assets/test-strategy-template.md). Provide enough detail for `scaffold` to build the test harnesses and environments while leaving verified executable commands and CI job wiring to `scaffold`.

### Review the Combined Blueprint

Trace approved product outcomes through `domain-model.md`, applicable `system-design.md`, `tech-stack.md`, `database-design.md`, `ui-design/README.md`, `conventions/`, `decisions/` and `test-strategy.md`. Check consistency across terminology, ownership, versions, interface assumptions, quality thresholds, failure behavior and UI replay evidence.

Resolve strategy gaps directly, and return conflicting or changed approved decisions to the earliest affected architecture step before repeating dependent checks. Distinguish missing design evidence from checks planned for `scaffold` or implementation.

## Outputs and Checks

1. **Validate locally.** Apply [test strategy verification](../../../capabilities/test-strategy-design/SKILL.md#verification) and confirm all required blueprint documents, ADRs and conventions exist. Run [artifact validation](../../../../references/project-content.md#artifact-validation) with `--phase architecture` and the current default-branch SHA as `--baseline`, plus `--record` separately for every blueprint Markdown file (including `decisions/` and `conventions/`) and root `AGENTS.md`. Inspect the full diff for unintended edits, broken links and secret exposure, and verify any `ui-design/data/` JSON manifests and fixtures parse cleanly and match replay evidence.
2. **Present for approval.** Present `docs/blueprint/test-strategy.md` and the complete combined blueprint with coverage, key decisions, checks, limitations and proposed [publication actions](../../../../references/git-publication.md#candidate-publication). Obtain approval for the exact candidate and listed actions before publishing through the single architecture PR, reusing any draft PR and recording [decision evidence](../../../../references/verification-and-evidence.md#evidence-and-decisions) on the PR.
3. **Verify integration.** Verify `Artifacts Gate` and all required checks on the PR and any merge group. Merge under [merge and delivery](../../../../references/git-publication.md#merge-and-delivery) with separate authorization for the exact PR head SHA before an agent merge, then confirm the integrated files and post-merge `Artifacts Gate` on the default branch.

## Next Action

Recommend `scaffold structure` once integration and required checks pass. If blocked, report the missing prerequisite and the earliest step needed to resume.
