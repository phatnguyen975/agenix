# Define Product Features

## Inputs and Applicability

Use `product features` with an approved `docs/PRD.md` from `product requirements` (on the product branch or merged baseline), verifying the exact revision against [decision evidence](../../../../references/verification-and-evidence.md#evidence-and-decisions) rather than the document's status label alone. Stop before writing and state what `product requirements` must resolve if approval is missing, stale or ambiguous. Read merged `docs/project/settings.yaml`, [project instructions](../../../../references/project-content.md#instructions-and-settings) and any existing `docs/features/catalog.yaml` and feature records, applying [changes to approved work](../../../../references/work-items.md#changes-to-approved-work) when adding, amending or canceling features.

## Method

### Map the Product

Apply [Work Breakdown Planning](../../../capabilities/work-breakdown-planning/SKILL.md) in `Flat` mode at one level from product to features, outputting Agenix feature records instead of a standalone slice plan.

1. **Walk each journey.** Follow every actor and consuming system from entry through handoffs to a usable result, checking prerequisites, permissions, failure recovery and observable outcomes. Include cross-cutting obligations and system behaviors without direct user interaction.
2. **Find implicit needs.** Test what would fail without each suspected prerequisite; if an approved outcome would become impossible, unsafe or unverifiable, trace that behavior to its governing requirement or constraint and assign it to a feature even when the PRD omits a separate heading. For external responsibilities, cover the repository's side of the integration.
3. **Resolve scope gaps.** Exclude speculative additions and surface material ambiguities or obligation changes with impact and a recommendation. Resolve repository-scope changes through `setup configure` and requirement changes through `product requirements` before resuming affected features.

### Choose Feature Boundaries

Use [slicing techniques](../../../capabilities/work-breakdown-planning/references/slicing-techniques.md#choose-a-cut) to compare viable groupings, describing for each candidate feature who benefits, what changes and how a reviewer can demonstrate it once its prerequisites are complete.

| Signal                                                       | Decision                                                                                  |
| ------------------------------------------------------------ | ----------------------------------------------------------------------------------------- |
| Outcomes can be prioritized and demonstrated separately.     | Split them when each remains useful and safe on its own.                                  |
| A fragment has no meaningful result outside another feature. | Combine it with the outcome it enables, including the safeguards needed for that outcome. |
| Several features need the same capability.                   | Give it one owner. Separate it only when it has a usable result and an independent check. |
| One outcome spans several components or delivery slices.     | Keep the outcome together if a further split would only describe implementation work.     |

Apply the [quality bar and stop conditions](../../../capabilities/work-breakdown-planning/SKILL.md#scope-assessment-and-stop-conditions) at feature depth, keeping a single feature when it covers the product coherently and stopping once each feature defines a demonstrable outcome. Derive priorities from approved goals and ask only about unresolved product trade-offs.

### Record the Features

Prepare or resume the [product branch](../../../../references/git-publication.md#branches-and-pull-requests) before writing, and apply the [shared template rules](../../../../references/project-content.md#using-shared-templates) to preserve approved definitions and history.

1. **Assign IDs and dependencies.** Follow [ID allocation](../../../../references/work-items.md#identity-and-coverage), recording only direct feature prerequisites in `depends-on`. Apply [dependency evaluation](../../../../references/work-items.md#dependency-evaluation) so new features start as `blocked` when any prerequisite lacks [verified completion](../../../../references/verification-and-evidence.md#read-only-status-assessment) and `ready` otherwise.
2. **Write the definitions.** Render [feature.yaml](../../../../templates/feature.yaml) at `docs/features/<feature-id>/feature.yaml` with `title`, `outcome`, `priority` and any `exclusions`, omitting fields reserved for later phases (`acceptance`, `delivery-strategy`, `tickets` and `decisions`). For an approved feature cancellation, retain its ID, original definition and catalog entry, set `status` to `canceled` with the required `cancellation` record and update affected dependent features.
3. **Trace the scope.** Populate `requirements`, any applicable `journeys` and measurable `quality-goals` (ID, target, unit and operating conditions). Record precise `docs/PRD.md` links in `references`, adding `focus` and `purpose` when needed to clarify each feature's contribution to shared obligations.
4. **Update navigation.** Render [catalog.yaml](../assets/catalog.yaml) at `docs/features/catalog.yaml` with one `id` and `path` pair per feature in numeric ID order, including canceled records, and add or update the `docs/features/catalog.yaml` link in root `AGENTS.md`.

## Outputs and Checks

1. **Verify bidirectional coverage.** Map every approved requirement, journey and quality goal to the non-canceled features responsible for it, trace every feature back to its sources and replay journeys across feature boundaries. Explain shared coverage, resolve gaps or duplicate ownership and confirm the combined outcomes meet product goals.
2. **Validate the baseline.** Run [artifact validation](../../../../references/project-content.md#artifact-validation) with `--phase product` and the current default-branch SHA as `--baseline`, plus `--record AGENTS.md`. Inspect the full diff for unintended edits, scope consistency and secret exposure, and recheck readiness against [current evidence](../../../../references/verification-and-evidence.md#read-only-status-assessment).
3. **Present for approval.** Present the catalog, feature records and `AGENTS.md` update together with any unmerged approved PRD on the product branch as one product baseline (citing the merged PRD for feature-only additions). Summarize coverage by ID, boundaries, demonstration checks, priorities, blockers and residual risks, and obtain approval for the combined candidate and [publication actions](../../../../references/git-publication.md#candidate-publication) before publishing the product PR.
4. **Verify integration.** Record approval and decision evidence on the product PR, verify `Artifacts Gate` on the PR, merge under [merge and delivery](../../../../references/git-publication.md#merge-and-delivery) and verify post-merge `Artifacts Gate` and the integrated files. On interruption, reconcile the PRD revision, allocated IDs, branch and PR before resuming.

## Next Action

After verified integration and passing required checks, recommend `architecture domain` for a new project or the earliest affected step for an amendment. If blocked, identify the earliest prerequisite to resolve before resuming `product features`.
