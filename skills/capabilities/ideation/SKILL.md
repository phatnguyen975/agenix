---
name: ideation
description: Explore or compare materially different directions for an open product, feature, or process idea. Use when the direction choice still matters, or to turn the resulting choice into a concept with explicit trade-offs and a validation plan.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Ideation

## Purpose and Scope

Use this skill when materially different directions could serve the intended outcome, or to capture the concept after such a comparison. A direction is material when the choice could change who benefits, the outcome, the scope, or the core approach. Leave settled scope and implementation details to the task that owns them.

- **Explore.** Return a grounded opportunity, distinct alternatives, and questions that would change the options.
- **Compare.** Return trade-offs, decision-critical assumptions, and any supported recommendation in scope. Leave the choice with the caller.
- **Develop a Concept.** Capture the direction, scope, and next learning step. Reuse prior exploration and decisions where they apply.

## Inputs

Use the idea, affected people, current situation, desired outcome, available evidence, confirmed constraints, and prior decisions. Treat inspected material as evidence within the requested scope and distinguish observations, reports, and hypotheses. Ground project-specific feasibility claims in requirements and implementation evidence. Where evidence is missing, label the claim as provisional and state what would verify it.

Reuse clear answers. Ask about gaps that could materially change the problem, viable options, or next decision. Group independent questions when useful. Where work can proceed provisionally, state the assumption and what would change if it were false.

## Workflow

### 1. Explore — Divergent Thinking

1. **Frame the Opportunity.** Describe who is affected, what happens today, and what improvement they would notice. Use known workarounds, prior attempts, and constraints. Leave room for several solutions.
2. **Generate Distinct Options.** Reuse viable alternatives and include the current approach when known and viable. Fill gaps by varying the mechanism, scope, or delivery model. State the benefit and key assumption behind each option. Use [Ideation Techniques](references/ideation-techniques.md) when additional framing or generation would help.
3. **Check Before Narrowing.** Ask for feedback if it could change the framing or options. Distinguish conventions from binding constraints. Treat changes to confirmed constraints as hypothetical until separately agreed.

### 2. Compare — Convergent Thinking

1. **Apply Shared Criteria.** Explain and set aside options that violate a binding constraint. Keep options with uncertain feasibility conditional and state what needs checking. Compare the remaining options on user value, feasibility, and trade-offs against any known baseline. Use numbers only when the evidence supports them. [Evaluation Criteria](references/evaluation-criteria.md)
2. **Classify Assumptions.** For each material assumption, state the claim, the available evidence, and what happens if it is false. Use a [Pre-Mortem](references/ideation-techniques.md#pre-mortem) when you need to uncover plausible failure modes.

   | Tier           | Consequence if False                                                      |
   | -------------- | ------------------------------------------------------------------------- |
   | Must Be True   | The option cannot deliver its core outcome or meet a binding requirement. |
   | Should Be True | Value or feasibility drops materially, with room to adapt.                |
   | Might Be True  | A secondary benefit or improvement is lost.                               |

   Use both the consequence of being wrong and the uncertainty of the claim to decide what to check first.

3. **Recommend Within Scope.** When the request calls for a recommendation, explain which direction the evidence supports and what could change it. If the evidence supports none, identify the blocker and the next useful check or decision. For comparison-only work, return the evaluation.
4. **Resolve the Choice When Needed.** Reuse a confirmed decision or act within explicit delegation. For a requested provisional draft, keep work that depends on an open choice conditional. If the requested outcome requires a settled choice and it remains open, ask the user to decide and pause dependent work.

### 3. Sharpen — Concept and Next Learning Step

1. **Record the Concept.** Explain the direction, rationale, and scope boundaries. Label the choice as confirmed, made under delegation, or pending.
2. **Plan the Next Check.** If material uncertainty remains, choose a check for the highest-priority gap affecting direction or scope. Use a focused check when it can answer the question ahead of delivery. When learning requires real use, define a minimal useful version or pilot and account for participant time, access, and disruption. State what result would support, revise, or rule out the direction.
3. **Hand Back the Work.** Record the next step, any question it depends on, and the status of any checks. Preserve applicable safety, privacy, and operational constraints. Implementation and experimentation require their own authorization.

## Outputs

### Content and Format

Use the caller's format and integrate the contribution into their artifact when requested. For a full concept without a supplied format, use the structure below. Omit empty optional sections and record material gaps in evidence or validation.

```markdown
# <Idea Name>

## Problem and Desired Outcome

<affected people, situation, current difficulty, and observable success signals>

## Direction and Rationale

<direction or recommendation if available, decision status, and rationale>
<alternatives and the trade-offs that could change the choice>

## Assumptions and Validation

| Assumption and Tier | Evidence and Uncertainty                                       | Proposed Check and Decision Signal              |
| ------------------- | -------------------------------------------------------------- | ----------------------------------------------- |
| <claim and tier>    | <what is known, including any findings, and what remains open> | <any needed check and how to act on its result> |

## Scope and Exclusions

<proposed scope, including any minimal version or experiment, constraints, and conditions>
<material exclusions and reasons for excluding them>

## Next Step

<first action or decision and any open question that affects it>
```

### Storage

Create a standalone idea document only when requested or authorized. Use the caller's specified path or filename, or default to `docs/ideas/<idea-slug>.md` under the project root with a descriptive lowercase kebab-case slug. Clarify the root or target only when ambiguous.

Inspect an existing target and preserve unrelated content. Confirm replacement if ownership or intended revision is unclear. Read back the saved document and report its path. If a save fails, report the limitation and provide the result in the response where possible.

## Verification

Check that the framing reflects the evidence, carries forward confirmed constraints, and matches the requested scope and format. Apply the checks relevant to the contribution.

- **Explore.** Options differ in consequential ways, and each shows its intended benefit and key assumption.
- **Compare.** Shared criteria expose the trade-offs. Assumption tiers reflect consequences, and validation priority also accounts for uncertainty. Any recommendation explains what would change it. Open choices remain explicit.
- **Develop a Concept.** Decision status is accurate, and scope stays conditional wherever the choice is pending. Any proposed check has a decision signal, and material gaps remain visible. The next step is clear and stays within the applicable permissions.
- **Save.** The file is at the authorized path and was read back to verify its contents.
