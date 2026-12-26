# Axis: Spec Compliance

## Inventory the Requirements

Review authoritative requirements, acceptance criteria, constraints, and explicit non-goals that apply to the candidate. Record their exact sources, sections, and versions where relevant. Treat incidental PR or commit rationale as context and put unresolved source conflicts or ambiguous obligations under [Questions](findings.md#questions).

Inventory independently assessable obligations and preserve source IDs. Qualify IDs by source or sub-item if they collide or describe compound requirements. Assign local IDs once for unlabeled obligations, then share the inventory when partitioning the review.

## Checklist

- Traceability from each obligation to candidate code, relevant existing behavior, or actual verification.
- Actors, preconditions, triggers, inputs, states, outcomes, side effects, and consumers.
- Boundary values, alternate and denial paths, recovery, and state transitions.
- Conditions and required evidence for security, performance, compatibility, and operational constraints.
- Missing or nonconforming required behavior, explicit exclusions, and behavior left unspecified.

## Traceability

Return one row per applicable obligation with requirement ID, source and obligation, status, and evidence or limit. Cite the governing clause and candidate evidence for each spec finding. Preserve traceability when another axis owns the finding and link verified findings or questions after aggregation. Disclose absent sources and unassessed scope without inventing requirements.

| Status         | Meaning                                                                                |
| -------------- | -------------------------------------------------------------------------------------- |
| Implemented    | Evidence establishes that all stated conditions are satisfied.                         |
| Partial        | Evidence establishes that some required conditions are satisfied and others are unmet. |
| Missing        | The obligation has no implementation in the candidate or relevant existing code.       |
| Incorrect      | Behavior exists and contradicts the obligation.                                        |
| Not Verifiable | The available evidence cannot establish whether the obligation is satisfied.           |
| Violated       | The candidate demonstrably violates an explicit prohibition or scope exclusion.        |
