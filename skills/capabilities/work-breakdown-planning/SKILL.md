---
name: work-breakdown-planning
description: Break down scoped work into verifiable slices for handoff or execution. Define what each slice must deliver, how to verify acceptance, and which prerequisites determine execution order.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Work Breakdown Planning

## Purpose and Scope

Break a scoped work item into verifiable slices and plan how to deliver them. Choose boundaries that cover the work item's obligations at the depth needed for handoff or execution. Define how to verify acceptance for each slice and order the work by its prerequisites. Implementation, effort estimation and calendar scheduling are separate tasks.

## Inputs

- **Work item.** Use the intended outcome, boundary, acceptance obligations and constraints from the request and applicable sources.
- **Planning and output constraints.** Use the caller's terminology and any specified depth, limits, format, destination and verification methods.
- **Existing plan, when applicable.** Use the owning records, completion rules and available evidence. Match them by the work item's stable ID, source or parent plan and slice ID.

## Workflow

### 1. Establish the Scope

Establish the work item's intended outcome and scope from the request and applicable sources. Identify the acceptance obligations, constraints and safeguards that the breakdown must cover. Resolve material gaps from the sources or ask for the specific decision, and proceed with any independent scope the evidence supports. If writing a file, inspect the [destination](#outputs) before defining slices.

### 2. Choose the Planning Depth

| Mode        | Use When                                                  | Stopping Point                                                                       |
| ----------- | --------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `Flat`      | The caller needs a breakdown at a single planning level.  | Keep a suitable single outcome or retain the immediate children of a valid cut.      |
| `Recursive` | The caller needs slices that can be implemented directly. | Refine each branch until it meets the quality bar or another stop condition applies. |

Use the [Slice Quality Bar](#slice-quality-bar) at either depth. If the caller omits the depth, infer it from the intended use and state the assumption. Ask when the intent is unclear and the choice materially affects the result.

A `Coarse` slice can become the input to a later breakdown. Link the parent record and slice ID, and carry forward its scope, acceptance obligations, applicable prerequisites and completion rules.

### 3. Break Down and Plan the Work

1. **Shape the slices.** Start with one candidate covering the scope to plan. Apply the [stop conditions](#scope-assessment-and-stop-conditions) and [choose a cut](references/slicing-techniques.md#choose-a-cut) when the scope needs subdivision. Consult [Effort, Risk, and Coordination](references/slicing-techniques.md#effort-risk-and-coordination) when shared work, uncertainty or a contract affects the cut or order.
2. **Define acceptance and checks.** Record each retained slice's outcome, boundary, meaningful exclusions and governing sources. Use the [Slice Quality Bar](#slice-quality-bar) to map criteria to checks. Keep applicable automated checks, use verified commands and source-backed thresholds, and report missing inputs or tooling. Link available results and identify planned checks, proposed owners and open decisions.
3. **Validate dependencies and order.** Apply the [Dependency Rules](references/dependency-and-status.md#dependency-rules) and [Cycle Check](references/dependency-and-status.md#cycle-check), then derive the applicable [execution order](references/dependency-and-status.md#waves-and-execution-order). Revisit proposed boundaries and coverage if the graph exposes an invalid cut. Use the caller's lifecycle or the [standalone status model](references/dependency-and-status.md#status-model) for recorded status, and evaluate execution eligibility separately.

## Slice Quality Bar

| Criterion                | Evidence Required in the Plan                                                                                                                                                                                        |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Outcome and Boundary     | A usable, observable result for the scope the slice owns. A separately planned technical prerequisite exposes a usable result with an independent check.                                                             |
| Testable Acceptance      | Each criterion states a condition with an observable pass or fail result. The plan maps every criterion to a check, including a concrete procedure, observer, and expected result where human judgment is necessary. |
| Independent Verification | The slice's own checks can pass using its completed prerequisites and the inputs named in the plan.                                                                                                                  |
| Safe Integration         | The intended integration boundary keeps working. Record the isolation, compatibility, and safeguards needed there and any separately governed exposure conditions.                                                   |
| Size                     | The work forms a coherent increment with a short implementation, verification, and review feedback cycle at the execution boundary.                                                                                  |

## Scope Assessment and Stop Conditions

Apply the [Slice Quality Bar](#slice-quality-bar) to the root candidate and each child of a proposed cut. Judge size by the changes, coupled behavior, integration burden and cost of getting feedback. Apply the first matching decision.

| Condition                                                                                                   | Decision                                                                                                                                                     |
| ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| A material outcome, boundary, safeguard or passing condition is unresolved.                                 | Report the blocker and what would resolve it. Track the affected branch by scope until a slice can be defined.                                               |
| The candidate fails a quality criterion other than size.                                                    | Correct the proposed boundary or try a different cut at the permitted level. If no valid result is available, report the specific obstacle.                  |
| The candidate meets the full quality bar.                                                                   | Mark it `Atomic` and stop refining this branch.                                                                                                              |
| Size is the sole issue, a smaller increment is needed, and a useful cut fits the selected depth and limits. | Assess narrower outcomes that cover the parent obligations once each and reduce complexity or feedback cost. Keep safeguards with the outcomes they protect. |
| Size is the sole issue and further refinement is unnecessary, infeasible or beyond the limits.              | Mark it `Coarse`. Record the remaining complexity, the stopping reason and any known condition for refinement.                                               |

When considering alternative cuts, compare them at the same level. Reconsider a rejected cut only when its evidence or boundary changes. In `Flat`, assess immediate children without refining them further, and keep `Coarse` outcomes that fit the handoff. In `Recursive`, retain only leaves as slices and report partial refinement if any leaf remains `Coarse` or any scope remains unresolved.

Before execution, refine a `Coarse` leaf or agree on a revised boundary that meets the quality bar. For `Atomic` leaves, check prerequisite evidence and other execution constraints before treating a slice as eligible. See the [Worked Breakdown](references/slicing-techniques.md#worked-breakdown) for both depths.

## Comparisons and Plan Updates

- **Compare proposed cuts.** Apply the relevant planning steps to each alternative. Use any matching breakdown as a read-only baseline and explain differences that matter for scope coverage, verification or dependencies.
- **Add confirmed scope.** Review the existing slice definitions, statuses and completion evidence before planning the additions. Reuse the existing depth unless the caller specifies another permitted depth. Append the new slices and validate the combined plan.
- **Update status only.** Use the existing slices to reconcile recorded status with available evidence, validate dependencies and refresh derived views.

For either update, follow the [plan update rules](references/dependency-and-status.md#sync-rules) and report any evidence gaps that affect the result. When required records are missing, diagnose the known impact and pause the affected update.

## Outputs

Use the caller's records and lifecycle when provided. Present the plan in the conversation when requested. For a standalone file, use the [Slice Plan Template](assets/slice-plan-template.md#document-structure). Write in the project's documentation language or, if unspecified, the human's language.

- Use the requested destination, then the location defined by project conventions. When neither is available and a standalone file is needed, propose `docs/tasks/<work-item-ref>-<slug>.md` and obtain confirmation or an alternative before writing. Use a filesystem-safe form of the work item's ID if it has one, and a short kebab-case title slug. Omit the ID and its separator when unavailable.
- Match an existing standalone file by its `Source` field and use [Comparisons and Plan Updates](#comparisons-and-plan-updates) for requests concerning that plan. If it belongs to another work item or its source is unclear, preserve it and confirm a different destination before writing.
- Report the depth, result and location, key prerequisites, unresolved scope and checks actually performed. Record significant choices about the breakdown in the owning output when the format has a place for them.

## Verification

Apply the checks relevant to the plan or update. Save only after the applicable checks pass and the destination is authorized. Report unresolved scope and its impact in the conversation or an authorized draft.

- [ ] Account for parent obligations and safeguards in the slice criteria and checks, including required real integration. Identify unresolved obligations and what would allow them to be planned.
- [ ] Confirm each slice meets the quality bar at its planning depth. Review `Atomic` and `Coarse` decisions, external prerequisites, and any open decisions.
- [ ] Check IDs and verify the relevant sources, versions, and anchors. Verify that internal dependencies resolve and are acyclic, and that requested derived views match the owning records.
- [ ] Verify that completion claims have evidence, status reconciliation follows the owning rules, and approved work and historical evidence are preserved.
- [ ] Check the final output format and destination. For a standalone file, verify applicable sections, rendered links and views, and removal of template prompts.
