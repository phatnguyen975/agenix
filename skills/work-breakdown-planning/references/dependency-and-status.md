# Dependencies, Order and Status

Apply the graph rules with any output format. Use the caller's lifecycle and evidence rules when provided. The [Status Model](#status-model) and [Dependency Graph Notation](#dependency-graph-notation) define the standalone [Slice Plan](../assets/slice-plan-template.md#document-structure).

## Dependency Rules

Record `A → B` when B needs A's result to start work or pass an acceptance check. Ground the edge in the scope, contract or check that requires the result. If the requirement is uncertain, record what would resolve it and which work's execution eligibility is affected.

| Situation                                                                         | Record                                                                                                                                                                                                |
| --------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Another slice provides a required result                                          | In B's `Depends on` field or caller equivalent, record A's ID, the required result and why B needs it. Keep the edge if B directly needs the result even when another path already orders the slices. |
| The required result is owned outside the plan                                     | Record it as an external prerequisite with its source or owner when known and the current evidence or obstacle. A missing internal record is a graph error.                                           |
| The slices share an owner, resource or available input, or have a preferred order | Record applicable coordination constraints alongside the graph. Add an edge only for a required result one slice provides to the other.                                                               |

In the standalone model, an internal prerequisite gates the whole dependent slice. When an agreed contract lets both sides pass their own checks, a separate slice can verify the combined outcome with the real components. Give it the combined acceptance criteria and record where it gets each required implementation. See [Contract-First](slicing-techniques.md#contract-first) for coordination.

Check that slice IDs are unique and that each internal prerequisite appears once, refers to an existing slice and differs from the dependent slice. Validate the owning graph, including existing slices when updating a plan. If only a subset is available, state the scope checked and the dependencies that need wider validation.

## Cycle Check

After validating the IDs and edges, run an in-degree topological sort. Collect each batch before removing any of its edges, as in [the batched form of Kahn's algorithm](https://networkx.org/nx-guides/content/algorithms/dag/index.html#networkx-implementation).

1. Count each node's incoming edges and index its outgoing edges. Take all remaining nodes with in-degree zero as a batch.
2. Remove the batch and subtract one from the in-degree of each dependent for each edge removed. Repeat until no batch is available.
3. If all nodes were removed, the checked graph is acyclic. Otherwise, trace incoming edges within the remainder until a node repeats. Reverse the repeated segment and include the closing edge to show the cycle from prerequisite to dependent. The remaining nodes can include other cycles and work downstream from cycles.

Recheck the cycle's edges against the required results and apply the [Sync Rules](#sync-rules) before changing an existing edge. For new slices with interdependent outcomes, consider merging them or recutting around a usable prerequisite. Preserve coverage and reassign each valid edge to the slice that needs or provides the result. Validate again after changes and report any remaining cycle and the work it blocks.

## Waves and Execution Order

Derive waves from an acyclic graph using the batches in the [Cycle Check](#cycle-check). A slice with no internal prerequisite is in wave 1. Otherwise, its wave number is one plus the highest wave number among its prerequisites. For three slices with only `S01 → S03`, wave 1 contains `S01` and `S02`, and wave 2 contains `S03`.

Waves summarize the graph. In the example, `S03` can become eligible after `S01` finishes while `S02` remains open. Check [execution eligibility](#status-model) before starting a slice. Within a standalone wave, display applicable risk priorities first and use stable ID order for ties.

When records are missing or invalid, report the structural findings and scope checked. If a subset passes the graph checks and includes all of its internal prerequisites, you may show its waves as a partial view. Keep unknown eligibility explicit and preserve existing execution views until their plan can be validated.

## Status Model

The standalone status records progress against internal prerequisites and acceptance. Before starting work, check prerequisite completion evidence, granularity, external prerequisites, and any resource, ownership or permission constraints.

| Status        | Meaning                                                                                                                           |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `BLOCKED`     | The slice is inactive and incomplete, with an internal prerequisite recorded as `READY`, `BLOCKED` or `IN-PROGRESS`.              |
| `READY`       | The slice is inactive and incomplete, and all internal prerequisites are recorded as `DONE` or none exist.                        |
| `IN-PROGRESS` | Work is active, including any required review, and all internal prerequisites are recorded as `DONE` or none exist.               |
| `DONE`        | All acceptance checks and required reviews are complete with passing evidence, and internal prerequisites are recorded as `DONE`. |

Planning and Sync derive only `READY` and `BLOCKED` for inactive, incomplete slices, using the recorded states of their internal prerequisites. Report uncertainty separately when the records cannot support a status. The execution owner records eligible work starting or resuming from `READY`, a pause back to `READY` while its internal prerequisites remain met, and completion when the `DONE` conditions hold.

Flag missing, stale or contradictory completion evidence and `IN-PROGRESS` or `DONE` records with unmet internal prerequisites. Preserve execution-owned statuses and acceptance history while obtaining an evidence correction or an owning decision. Withhold eligibility for affected slices and downstream work that depends on them, even for slices recorded as `READY`.

## Dependency Graph Notation

Render the standalone view as a Mermaid `flowchart TD` with one node per slice, one edge per internal prerequisite, and one status class per node. Use slice IDs for nodes and one-line quoted labels such as `S01["S01 · Prepare the sample"]`. Escape label characters as needed using [Mermaid's label rules](https://mermaid.js.org/syntax/flowchart.html#entity-codes-to-escape-characters).

Draw `S01 --> S02` when `S02` lists `S01` as a prerequisite. Use `ready`, `blocked`, `in-progress` or `done` for the recorded status. Refresh the graph from validated slice records and report evidence or eligibility restrictions in Execution Order.

## Sync Rules

1. **Reconcile the baseline.** Read definitions, statuses and completion evidence from the owning records. Use the owning lifecycle or [standalone status model](#status-model) to resolve or flag conflicts before planning additions.
2. **Append confirmed obligations.** For a scope addition, compare it with existing obligations before allocating IDs. Preserve definitions, IDs and acceptance history. Use the owning allocation rules or [standalone ID sequence](../assets/slice-plan-template.md#coverage-and-applicability) and update parent scope and references as needed. New slices may depend on existing ones. If a distinct defect is confirmed for planning after completion, add a new obligation linked to the completed slice.
3. **Validate the combined plan.** Check coverage, [dependency rules](#dependency-rules) and [cycles](#cycle-check) across the owning plan. Changing an existing definition or edge requires explicit approval under the owning amendment rules. Pending approval, preserve the record and report affected eligibility. A partial update still requires valid internal references and an acyclic owning graph. Report an invalid plan's subset diagnosis separately.
4. **Update statuses and views.** After validation, reconcile statuses within the owning lifecycle. Rebuild the required order, progress and graph views and verify them against the records. In a standalone plan, report eligibility restrictions in Execution Order and advance `Last Updated` only when other content changes. Save only when the applicable checks pass and the scope and format permit the update.
