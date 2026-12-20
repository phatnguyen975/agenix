# Slicing Techniques

## Choose a Cut

Start with what makes the parent outcome hard to deliver or verify. Compare cuts by the useful results they produce, the dependencies they introduce and how soon each result can be checked. Use the [stop conditions](../SKILL.md#scope-assessment-and-stop-conditions) to choose a cut at the requested depth.

Keep all the work and safeguards needed for an outcome together, even across components or phases. For a narrower increment, record the scope it can safely serve and where the remaining obligations belong. Use the [Dependency Rules](dependency-and-status.md#dependency-rules) to decide what actually has to precede a slice.

## Techniques That Perform the Cut

### Workflow Step

Split a process at a usable state or handoff. Include the checks needed to verify that result.

- **Use When:** A step is useful on its own. When the value depends on the whole process, use an [End-to-End Path](#end-to-end-path).
- **Examples:**
  - Save and reopen a document draft for continued editing before public publishing is available.
  - Confirm a reservation so staff can see that the equipment is held before checkout is supported.
- **Pitfall:** Splitting storage, transitions or notifications into separate slices when none produces the required process outcome.

### End-to-End Path

Deliver a complete flow for a limited case. Keep the checks and safeguards that apply from start to finish.

- **Use When:** The outcome needs the whole flow and a narrower case still produces a useful result.
- **Examples:**
  - Support reservation, collection and return for standard equipment before adding equipment that requires staff approval.
  - Accept an application, obtain a decision and notify the applicant through the standard review path before adding expedited review.
- **Pitfall:** Dropping a required step or safeguard to make the first path smaller.

### Operation Boundary

Split distinct operations on the same kind of record or resource. Include what each operation needs to produce a usable result.

- **Use When:** Each action can be useful and checked independently once its inputs are available.
- **Examples:**
  - Check existing stock levels and record incoming stock as separate operations.
  - Create a note and edit an existing note as separate operations.
- **Pitfall:** Building the lower layers of every operation before completing any one operation.

### Happy Path and Rule Variation

Split cases within one operation by the rule or decision that changes them. Enforce the limits of the initial case, including applicable denial and authorization checks.

- **Use When:** A useful case can be delivered safely while a different rule or exception remains out of scope.
- **Examples:**
  - Accept eligible standard returns and reject unsupported requests before adding an authorized exception process.
  - Apply standard local delivery charges before adding an agreed fee waiver for eligible orders.
- **Pitfall:** Deferring a check that protects the initial case or allows it to reject unsupported requests.

### Data Variation

Split by the data the operation handles. Keep the operation and interface fixed and verify each supported data type.

- **Use When:** Different inputs or record types need distinct handling and a useful subset can be supported independently.
- **Examples:**
  - Search photo records by title and caption before adding interviews with speaker metadata.
  - Import single-item records before adding bundled records through the same import interface.
- **Pitfall:** Building a general data layer for every variation before completing a useful subset.

### Interface Variation

Split by how people or systems reach the same operation. Keep its supported data, rules and result consistent across channels.

- **Use When:** Each interface can deliver and verify the same outcome on its own.
- **Examples:**
  - Offer the same class reservation and confirmation through a website and a front-desk tool.
  - Look up the same public catalog record from the website and a kiosk.
- **Pitfall:** Splitting common handling and channel entry points so no channel can be checked end to end.

### Quality-Target Deferral

Deliver a useful baseline within agreed limits. Record the target that must be met before broader use and keep correctness and safety obligations with the slice they govern.

- **Use When:** The baseline is acceptable at a restricted scale or exposure and the later quality improvement can be measured separately.
- **Examples:**
  - Verify correct totals at pilot volume, then meet the agreed full-volume response target before wider use.
  - Verify catalog searches on a small internal dataset, then meet the response-time target on the full catalog before public rollout.
- **Pitfall:** Deferring a target that the initial use requires for correctness, safety or acceptance.

### Tracer Bullet

Build a thin working path through the real components and retain it for later slices to extend. State what the path verifies and which delivery obligations remain open.

- **Use When:** The main uncertainty is whether the intended components can connect.
- **Examples:**
  - Pass one synthetic reading through real ingestion and storage to a chart before handling out-of-order readings.
  - Send and retrieve one sample message through the intended entry point and real message store.
- **Distinction:** A tracer bullet verifies a retained path. A disposable experiment only answers an investigation question.

## Effort, Risk, and Coordination

Use these practices to assign shared work, choose among eligible slices or resolve uncertainty. Record the condition that justifies the adjustment and apply the [Dependency Rules](dependency-and-status.md#dependency-rules) to any proposed edge.

### Major Effort

- **Condition:** Several variants need the same substantial work.
- **Effect:** Give the first useful variant ownership of that work. Plan a separate prerequisite when it provides a usable result that other slices need and has its own check.
- **Examples:**
  - Establish the shared loan-count calculation in the first branch report and reuse it in later reports.
  - Establish the shared import checks with one supported file format and reuse them for additional formats.
- **Misapplication:** Duplicating the shared work or creating a foundation slice without a usable result and an independent check.

### Risk-First

- **Condition:** Several slices are eligible and one can resolve a material uncertainty earlier.
- **Effect:** Prefer the slice that yields evidence for the decision and reassess when evidence arrives. Keep hard prerequisites and resource constraints in force.
- **Examples:**
  - Check whether pilot shipments match inventory records before refining an unrelated summary screen.
  - Verify a real connection to a new service before taking another eligible slice that offers less information about the integration risk.
- **Misapplication:** Treating priority as a hard dependency or treating an experiment as completed delivery.

### Contract-First

- **Condition:** Separate owners can work against a shared interface, and each owned outcome can be checked once the contract is agreed.
- **Effect:** Record the agreed contract and what each side can verify. If agreement is pending, record it as a prerequisite where needed and keep dependent acceptance open. Assign any required real integration check to an outcome and identify the components it needs.
- **Examples:**
  - Check shipment event production and display against the agreed contract, then verify the display with an event from the real sender.
  - Check an exhibit layout against the agreed entry format, then verify publication using actual approved entries.
- **Misapplication:** Counting checks with sample inputs or stand-ins as evidence that the required components work together.

### Bounded Investigation

- **Condition:** The available evidence cannot support a reliable cut or acceptance criterion.
- **Effect:** Name the question, the smallest useful investigation and the decision it informs. Return a finding with evidence and keep the affected delivery obligation open until the cut or decision can be resolved.
- **Examples:**
  - Confirm whether a booking limit applies to a person or a household before writing its acceptance criteria.
  - Inspect examples of photo and interview records to decide whether they require separate review procedures.
- **Misapplication:** Treating investigation findings as verified delivery or assuming an unresolved rule when defining slices.

## Worked Breakdown

An archive needs to approve public catalog entries for its photo and interview collections and publish one index covering both. Photos need accessibility descriptions and interviews need transcripts. Each collection can be reviewed independently, and the index may show only approved entries. The same scope can be planned at either [depth](../SKILL.md#2-choose-the-planning-depth).

| Mode        | Result                                                                                                                                               | Why Refinement Stops                                                                                                                                                      |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Flat`      | Approve both collections → publish the index.                                                                                                        | The handoff groups review under one owner. The combined review is `Coarse` because each collection can be reviewed independently with a shorter feedback cycle.           |
| `Recursive` | Approve photo entries and verify their descriptions. Approve interview entries and verify their transcripts. Publish the index after both approvals. | Each review has an observable result. Verify that the index includes both approved sets and excludes unapproved entries. Stop when these increments meet the quality bar. |

If interview review is verifiable but too broad and no smaller safe cut fits the budget, keep it `Coarse`. If its approval rule is disputed, report a planning blocker for interview review and dependent index acceptance. Photo review can still be refined independently.
