# Design the Test Strategy

## Inputs and Output

Read the root project instructions and `config.agenix.json` for approved scope and targets. Use the merged PRD and relevant feature catalog records for journeys, requirements and quality risks. On the architecture branch, verify the approved revisions and evidence for the domain model, tech stack, applicable system, data and UI designs, and convention files. Read relevant ADRs for material constraints and intended fitness checks.

Write `docs/blueprint/test-strategy.md` using the [Test Strategy Template](../../../capabilities/test-strategy-design/assets/test-strategy-template.md). Resolve material conflicts through the owning amendment route. Scaffold implements the harnesses, verifies commands and environments, and wires CI.

## Design Coverage and Tooling

Follow [Test Strategy Design](../../../capabilities/test-strategy-design/SKILL.md) to create or revise the strategy. Apply the following project requirements throughout the workflow.

1. Cover each owned unit and relevant handoff. Use the approved requirement references and stable check IDs. Consult [Test Design Techniques](../../../capabilities/tdd/references/test-design-techniques.md) only when a material risk needs additional behavior, boundary or failure cases. Keep cases at strategy depth.
2. For fullstack projects, allocate coverage to the client and provider and include real integration for relevant handoffs. For frontend-only, backend-only, library, CLI or infrastructure scope, use the owned public boundary. For owned web UI, define browser and accessibility targets and distinguish prototype evidence from checks on the implemented UI.
3. Map checks to applicable local, review or PR, post-merge and release decisions. Identify the tools, test locations, services and fixtures scaffold must prepare and the readiness evidence for each new or changed harness. Leave verification of executable commands to scaffold.
4. Reuse mandated or approved tools compatible with the stack. Compare alternatives for material open tool decisions and obtain human confirmation. Route changes to approved foundations through the owning amendment process. Record and link new or materially changed architecturally significant decisions using the [ADR Guide](../../../capabilities/evolutionary-architecture-design/references/adr-guide.md#decide-what-deserves-a-record) and [ADR Template](../../../capabilities/evolutionary-architecture-design/assets/adr-template.md).

## Verify the Blueprint and Publish

Apply the [strategy verification checks](../../../capabilities/test-strategy-design/SKILL.md#verification) before presenting the blueprint for approval. Confirm that each check ID can be traced to its approved scope and intended scaffold setup or manual procedure.

As the final applicable architecture step, review the complete applicable blueprint, ADRs, approvals and their revisions. Check consistency, scope, links, shared documentation map and prerequisite evidence. Prepare the map update for the strategy using [Configure Instructions and Scope](../../../../references/project-content.md#configure-instructions-and-scope). Resolve material conflicts through the owning step before dependent publication.

Apply [Artifact Gates](../../../../references/workflow-control.md#artifact-gates) to the strategy, applicable ADRs and map update. Present the complete candidate, coverage, evidence, limitations and intended commit, push and phase PR actions. [Publish the Approved Candidate](../../../../references/git-publication.md#publish-the-approved-candidate), then [Bind Review and CI](../../../../references/git-publication.md#bind-review-and-ci-to-the-candidate) to the final head and make the phase PR ready when requirements are satisfied. On resume, reconcile the existing PR and evidence before retrying writes.

Follow [Merge the Approved Head](../../../../references/git-publication.md#merge-the-approved-head) and [Verify Delivery](../../../../references/git-publication.md#verify-delivery-and-recover-from-a-failed-check). Wait for human merge or separate authority to merge the exact head. Report completion only after the merge and required post-merge checks. Otherwise report the blocker and resume the same PR. Follow the shared session closure rule.
