# Review and Restructuring

## Assess the Current Structure

Inspect the relevant source, manifests, tests, and accessible consumers for the examined revision or working-tree state. Compare the observed paths, ownership, public interfaces, and relevant dependencies with the applicable project rules and requirements. For broad reviews, inventory relevant units first and inspect the areas where change frequency, coupling, or known incidents warrant closer analysis.

For each material observation, describe the supported impact on a consumer, change scenario, or check and cite the evidence. Explain any limits from sampling, inaccessible code or consumer evidence, and incomplete dependency graphs. Where a prior report exists, compare matching issues by rule, affected area, and underlying effect. Identify new, persisting, resolved, or unverified issues within comparable scope.

## Classify and Prioritize Findings

| Field      | Meaning                                                                                                                                                        |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Type       | A violation has an applicable rule and evidence it was breached. A risk has evidence of plausible harm. An opportunity has evidence of a feasible improvement. |
| Severity   | Magnitude of actual or credible impact on consumers, changes, checks, or releases                                                                              |
| Confidence | How directly and completely the available evidence supports the finding                                                                                        |
| Priority   | Action order considering impact, urgency, effort, ownership, and prerequisites                                                                                 |

Number findings within each new report starting at `F-01` unless the caller requires a different scheme. Keep existing IDs and linked headings stable when revising a report. If a linked heading must change, preserve its anchor where supported or update affected links within scope. When citing a finding outside its report, give the report link and finding ID.

Record the observed path or edge, applicable rule, affected consumers, and evidence. If the evidence supports only a hypothesis, record the gap and how to investigate it. If no finding is established, state the examined scope and its limitations.

Recommend the smallest useful change and explain meaningful trade-offs. Group actions when they address the same root cause, and link them to the findings. A proposed improvement can identify an order or prerequisites for further design. Keep execution and detailed migration under the applicable Design and implementation authority.

For example, an observed import from Checkout into Orders persistence is a violation if an applicable rule limits Checkout to the Orders public interface. Without that rule, the import can support a risk if it couples Checkout to volatile storage details. Recommend an Orders-owned operation if it solves a demonstrated consumer need.

## Define the Current-to-Target Change

Map which paths, owners, interfaces, imports, build targets, and releases will change. Tie each significant difference to its design decision, rule, or review finding. When replacing an accepted decision, link its replacement to the prior record so readers can tell which decision governs.

Classify changes by consumption and compatibility. A local move may preserve behavior yet break a documented entry path, packaging rule, source consumer, or build dependency. Confirm supported consumers and affected obligations before adopting a material change. Compare the target with the requirements it must preserve and keep dependent choices provisional when support is unclear.

## Plan the Transition

Sequence small changes that can be checked before proceeding. Capture the applicable baseline and choose the simplest migration that preserves supported consumers and behavior.

An atomic move can fit code and consumers that change together. When versions must coexist, expand support, migrate consumers, and retire the old path once the removal criteria are met. A useful abstraction can also let old and new implementations coexist during gradual replacement. [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html) · [Branch by Abstraction](https://martinfowler.com/bliki/BranchByAbstraction.html)

For each material step, state the owner, prerequisites, expected path or graph change, affected consumers, and acceptance evidence. Include temporary allowances, compatibility windows, and retirement criteria where needed. Identify source recovery and release recovery separately when published artifacts or independently deployed consumers require different actions.

Check representative consumer builds or interactions against the artifact and entry paths consumers receive, and verify structural rules over the affected graph. Before removing a compatibility path, verify that affected consumers have migrated or that the versions still relying on it are out of support under the applicable policy. Use rollout or consumption evidence when the decision depends on live use.

If some consumers or environments are unavailable, state the evidence needed and keep completion claims within the verified scope. When a viable transition cannot preserve a binding guarantee, revisit the proposed target with its decision owner.
