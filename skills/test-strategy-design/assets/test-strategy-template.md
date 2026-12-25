# Test Strategy Template

## Coverage and Applicability

Combine related sections and omit inapplicable content or unknown optional metadata. If the caller requires a section that does not apply, explain why. Use the matrix in [Document Structure](#document-structure) or a compact list for a small strategy. Define shared conditions once, reference them by name or ID, and record exceptions with the affected check.

## Document Structure

Copy the outline inside the fence and replace the angle-bracket prompts with actual content. End each metadata line except the last with two spaces. Follow the project's review and revision conventions and apply [Verification](../SKILL.md#verification) before delivery.

```markdown
# Test Strategy: <Product, Service, Library, or Feature Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this strategy>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

## Scope and Risks

<Describe the decision, owned units, public boundaries, handoffs, supported
targets, and relevant exclusions. Link the governing requirements, contracts,
quality targets, and existing strategy revision where applicable. Identify
constraints and changes that affect coverage.>

<Give each material risk a reference or use its requirement ID. Describe
the failure, impact, basis for its priority, and existing coverage.
Explain the selected coverage, residual risk, and reasons for agreed
exclusions or deferrals. State when to reconsider deferred coverage.>

## Verification Matrix

<Use one row per check or suite. Give variants separate IDs when they
require independent decisions. Identify checks that need implementation.
Keep planned runs separate from observed results.>

| Check ID    | Risk or Requirement       | Verification Scope                                       | Run When                                          | Pass Criteria and Evidence                               |
| ----------- | ------------------------- | -------------------------------------------------------- | ------------------------------------------------- | -------------------------------------------------------- |
| <Stable ID> | <Risk or requirement IDs> | <Check type, purpose, boundary, environment, and target> | <Trigger, execution point, and decision deadline> | <Expected outcome or measurement and evidence to retain> |

<For manual or combined checks, give or link the procedure, expected
result, and responsible verifier by check ID. Identify which judgments
require human confirmation.>

## Tooling and Test Layout

<Relate tools and harnesses to check IDs. Explain each role, version or
compatibility constraint, intended test location, and any material choice.
Distinguish verified availability from required setup.>

## Environments and Test Data

<Define the environments and target combinations referenced by the checks.
Justify representative selections and identify real and simulated
dependencies. Describe access limits, fixtures, setup, isolation, reset,
and cleanup as applicable.>

## Execution and Evidence

<Identify required, conditional, and informational checks by ID or shared
rule. Specify when conditions apply and which decisions depend on results.
Explain how missing, failed, skipped, or inconsistent results and
authorized exceptions affect decisions.>

<Specify shared evidence and retention requirements. For prior results,
link the source and identify the checks and targets actually exercised,
candidate, execution context, outcome, and limits on reuse.>

## Implementation Handoff

<Identify outstanding setup and wiring by check ID. Describe the evidence
that will demonstrate readiness for each new or changed harness or manual
procedure. Identify dependencies and any required permissions.>
```
