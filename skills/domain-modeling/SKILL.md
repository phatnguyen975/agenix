---
name: domain-modeling
description: Create or revise domain models. Use when clarifying a domain's concepts, language, responsibilities, rules, behavior, or boundaries. Apply Domain-Driven Design (DDD) patterns where they help explain the domain.
metadata:
  author: phatnguyen975
  version: "1.0"
---

# Domain Modeling

## Purpose and Scope

Create or revise a model that describes the domain's concepts and relationships in its own language. Explain who owns decisions and how rules shape behavior and outcomes. Match the depth to the task, from clarifying a focused question to developing a broader model. Use Domain-Driven Design (DDD) patterns where they clarify the model.

## Inputs

Gather the goal, scope, relevant scenarios, requirements or decisions, and any caller or project constraints on language, format, and location. For a revision, read the change request and the existing model. If no source is supplied, look for a matching model at the project location or the fallback path in [Outputs](#outputs). Clarify which model to revise if the source is missing or ambiguous.

## Workflow

Start with scope and evidence, then work through the modeling and verification steps. Use only the references that fit the task. Revisit the affected steps when a scenario exposes a gap or changes the meaning of a term, rule, or boundary.

### 1. Establish Scope and Evidence

Identify the responsibilities in scope, relevant external parties, and who can confirm each material decision. Base intended behavior on accepted requirements and decisions. Use code and observations as evidence of current behavior. If sources disagree, establish which decision governs the scenario before relying on it.

Ask the responsible person when an uncertainty can change meaning, ownership, behavior, or a guarantee. Explain the affected scenario and the consequences of plausible answers. Reuse authoritative answers already on record and cite the source of material rules and decisions. Keep unconfirmed rules and obligations provisional, and choose representations that preserve confirmed decisions.

### 2. Discover Concepts and Behavior

Identify the domain concepts, their relationships, and the language people use for them. Use [Define and Test Terms](references/ubiquitous-language.md#define-and-test-terms) when distinctions or definitions affect the model.

Trace each material trigger or action through its governing rule and decision owner to the required outcomes, including applicable refusals. Use [Explore a Scenario](references/behavior-discovery.md#explore-a-scenario) to discover processes, handoffs, or reactions. When an action, state, or outcome might be mistaken for an event, use [Distinguish Intentions, Outcomes, and Events](references/behavior-discovery.md#distinguish-intentions-outcomes-and-events).

### 3. Define Responsibilities and Boundaries

Determine where each rule and decision belongs. Use the following routes where a responsibility, boundary, or guarantee needs an explicit modeling choice.

| Decision                                           | Guidance                                                                                                    |
| -------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Group related capabilities in the problem domain   | [Identify Capabilities and Subdomains](references/strategic-design.md#identify-capabilities-and-subdomains) |
| Classify subdomains to guide strategic investment  | [Classify Subdomains](references/strategic-design.md#classify-subdomains)                                   |
| Delimit where a model and its language apply       | [Define Bounded Contexts](references/strategic-design.md#define-bounded-contexts)                           |
| Determine model influence or collaboration         | [Identify Dependencies](references/context-mapping.md#identify-dependencies)                                |
| Explain an exchange across a boundary              | [Describe Exchanges](references/context-mapping.md#describe-exchanges)                                      |
| Assign behavior to a concept or model its identity | [Place Domain Behavior](references/tactical-design.md#place-domain-behavior)                                |
| Explain which actions a state permits or prevents  | [Model State-Dependent Behavior](references/tactical-design.md#model-state-dependent-behavior)              |
| Define a hard guarantee or an aggregate boundary   | [Derive the Consistency Boundary](references/aggregate-design.md#derive-the-consistency-boundary)           |

### 4. Reconcile and Validate the Model

For a revision, trace the change through affected concepts, decisions, scenarios, boundaries, exchanges, and guarantees. Preserve unaffected material and keep referenced headings and identifiers stable where possible. Prepare the candidate using the format guidance in [Outputs](#outputs) and apply [Verification](#verification). Correct inconsistencies and rerun affected checks before finalizing.

### 5. Save and Summarize

For a requested new or revised model, save the checked candidate at the destination selected under [Outputs](#outputs) using any caller-defined approval process. If a material decision is still open, request clarification before creating or replacing the final document. Report the outcome or blocker, the checked scope, and the relevant validation results separately from the model.

## Outputs

Use the caller's format if specified. Otherwise, preserve the existing structure for a revision when it fits the change, or use the project format. If no format is established, use the [Domain Model Template](assets/domain-model-template.md#document-structure). Use English if no document language is established.

Use the caller's destination or revise the identified model in place. For a new model without an explicit destination, use the project location or `docs/domain-model.md` relative to the project root. Confirm that replacement is within scope if a creation or alternate revision destination already contains content.

## Verification

[Walk through the relevant scenarios](references/model-validation.md#walk-through-scenarios) and [check readiness](references/model-validation.md#check-readiness) before saving. Read back the saved document to confirm the intended changes and usable references.
