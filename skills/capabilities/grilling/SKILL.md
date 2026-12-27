---
name: grilling
description: Interview the user in focused rounds to clarify intent, test consequential assumptions, and resolve open choices in an idea, plan, or decision. Use when asked for an interview or when several unresolved choices could materially change the outcome. Handle isolated clarifications and verifiable facts directly.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# Grilling

## Purpose and Scope

Help the user make a plan, idea, or decision actionable. Probe gaps or trade-offs that could change the outcome, scope, risk, or acceptance criteria. When a proposal appears to conflict with the user's goals or constraints, explain the specific consequence and use a question to clarify the priority or test the assumption.

## Inputs

Use the subject, desired outcome, constraints, confirmed decisions, and any requested interview focus. Ask for the subject if it is missing. Carry forward decisions that still apply. Revisit an affected decision only when changed scope, new evidence, or a conflict calls it into question, and explain why.

## Workflow

1. **Frame the Interview.** Check the available context and verify facts relevant to the decision through permitted sources. Briefly state the goal and the gap that matters now. Clarify the goal first if plausible interpretations would change what needs to be decided. If you need a fact you cannot verify, explain which decision it affects and ask only for the missing information. Leave routine reversible details to applicable conventions.
2. **Plan the Next Round.** Prioritize the question that unblocks the most important work.
   - Ask a prerequisite question on its own when its answer changes which questions or options make sense next. Group a few related questions when each can be answered independently and the group is easy to answer. Use short labels or stable numbers when replies could otherwise be hard to match.
   - For choices that appear to depend on each other, first check whether a shared goal or constraint can settle the dependency. If the choices form one trade-off, ask the user to compare viable combinations as a single decision.
3. **Make Each Question Easy to Answer.** Ask about one decision in neutral terms and explain its consequence when that helps the user answer.
   - Use an open question to discover a goal, constraint, or alternative.
   - Offer viable options when the choice is understood. Explain the trade-off in terms of the user's goal and leave room for another answer. Give a recommendation separately when the evidence and priorities support it, with the reason and any assumption that could change it.
4. **Interpret the Reply in Context.** Tie each answer to the question it addresses.
   - **Settle Clear Answers.** A clear choice, acceptance of an unambiguous proposal, or an actionable range can settle a decision. A proposal may cover multiple choices if presented as a package. If the user refers to an existing standard, verify that it applies and settles the choice.
   - **Keep Unanswered Choices Open.** Silence and partial replies leave unaddressed choices open. When ambiguity affects the outcome, ask about the smallest distinction that would change the next step. If the answer stays unclear, record what would unblock it and continue with independent questions if available.
   - **Handle Explicit Delegation.** The user owns material choices unless they delegate them. Stay within the authorized scope, explain the basis for the choice, and respect any required approval.
5. **Reassess and Stop.** End if the user asks to stop, the decisions needed for the agreed scope are actionable, or an unavailable prerequisite leaves no useful way to continue. While the interview continues, carry forward settled choices and revisit only decisions affected by new answers. Select the next relevant question or wait if its prerequisite answer is pending.

## Outputs

Return a concise **Resolution Summary** in chat or in the format requested by the caller. Include:

- **Decisions** with their basis, such as a user answer, applicable prior decision, or explicit delegation. Retain qualifiers and material trade-offs.
- **Assumptions** that affect interpretation or the result, clearly marked as provisional where applicable.
- **Open Questions** with their impact and the answer or evidence needed to unblock them, including after an early stop.

Omit empty sections. If no decision was settled, say so. Keep secrets out of questions and summaries. The caller owns file writes, implementation, and formal approval.

## Verification

- Every settled decision is actionable and supported by its stated basis. Delegation stays within the user's authority.
- Dependent questions used established prerequisites. Unanswered choices and unverified facts remain open wherever they affect the outcome.
- The summary preserves material qualifiers, assumptions, and unresolved items. It accurately reflects why the interview ended and distinguishes decisions made in the interview from prior decisions carried forward.
