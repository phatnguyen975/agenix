---
name: domain-modeling
description: Create or revise domain models. Use when clarifying a domain's concepts, language, responsibilities, rules, behavior, or boundaries. Apply Domain-Driven Design (DDD) patterns where they help explain the domain.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Domain Modeling

## Purpose and Scope

Model concepts and relationships in the domain's own language. Explain who owns decisions and how rules shape behavior and outcomes. Match the depth to the task, using Domain-Driven Design (DDD) patterns where they clarify the model. Define domain boundaries independently of database schemas, API contracts, code structure, and deployment topology.

## Inputs

Gather the goal, scope, relevant scenarios, requirements or decisions, and any caller or project constraints on language, format, and location. For a revision, read the change request and the existing model. If no source is supplied, look for a matching model at the project location or the fallback path in [Outputs](#outputs). Clarify which model to revise if the source is missing or ambiguous.

## Workflow

Start with scope and evidence, then work through the modeling and verification steps. Use only the references that fit the task. Revisit the affected steps when a scenario exposes a gap or changes the meaning of a term, rule, or boundary.

### 1. Establish Scope and Evidence

Identify the responsibilities in scope, relevant external parties, and who can confirm each material decision. Reuse and cite accepted requirements and decisions that establish intended behavior. Use code and observations as evidence of current behavior. If sources disagree, establish which decision governs the scenario before relying on it.

If uncertainty affects meaning, ownership, behavior, or a guarantee, pause dependent work and ask the user for clarification. Explain the consequences for the scenario and recommend an option when justified. Continue independent work while awaiting confirmation from the decision owner.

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

### 5. Deliver the Result

If a material decision remains unresolved, return to [Step 1](#1-establish-scope-and-evidence) before finalizing. Deliver the verified result according to [Outputs](#outputs) and the caller's approval process. Report the checked scope and validation results separately from the model.

## Outputs

For focused analysis alone, answer directly with sources and implications for the scenario, leaving project files unchanged. Use the caller's requested format and language. If no model format is specified, preserve a suitable existing structure for revisions or use the project format, falling back to the [Domain Model Template](assets/domain-model-template.md#document-structure). If no language is requested, use the project's documentation language or default to English.

Save a requested model at the caller's destination or revise the identified model in place. For a new model, default to the project's designated location or `docs/domain-model.md` under the project root. Except for in-place revisions, confirm that replacing any existing content is authorized.

## Verification

[Walk through the relevant scenarios](references/model-validation.md#walk-through-scenarios) and [check readiness](references/model-validation.md#check-readiness) before delivering an answer or saving a model. Read back any saved document to confirm the intended changes and usable references.
