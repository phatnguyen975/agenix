# Model Validation

Check that the candidate reflects authoritative intent and explains the required outcomes consistently across the agreed scope. Apply the same method to a new model or an affected slice of an existing one. A walkthrough assesses the model. Claim executed behavior only when it was separately observed on an identified implementation.

## Walk Through Scenarios

Select cases that expose distinct decisions or risks. Include representative success and applicable alternative, refusal, and exception paths. Add lifecycle, time, concurrency, repeated or delayed actions, stale information, or partial completion when relevant. For revisions, include previously accepted behavior affected by the change.

1. Choose a scenario that exercises a relevant rule or decision. Record the actor or trigger, starting state or facts, and the expected result with its source. Flag the result for clarification if the evidence leaves it open.
2. Trace the intention or input through the decisions and rules that govern it. Check that the decision owner has the required facts and authority. For exchanges between modeled contexts, check agreement on meaning, timing, and obligations. Verify an external party's confirmed obligations and observable effects, using [Describe Exchanges](context-mapping.md#describe-exchanges) as needed.
3. Check accepted and refused outcomes, their effects on existing state, and any required follow-up. Challenge guarantees with plausible timing, concurrent actions, or failure. Use [Test the Guarantee](aggregate-design.md#test-the-guarantee) for detailed consistency analysis.
4. Record the result as supported, contradicted, or unresolved, with the source, reasoning, and any required correction or clarification. Rerun affected cases after a change.

## Check Readiness

- Trace the material requirements in scope to modeled concepts, decisions, or explicit external responsibilities. Check for conflicting terms, rules, or owners and for missing required outcomes. Keep the assessment scoped to the areas and dependencies actually checked.
- Correct any mismatch between the model and its sources. If the evidence leaves a material decision unresolved, return to [Establish Scope and Evidence](../SKILL.md#1-establish-scope-and-evidence). Before saving, resolve material contradictions and verify that required scenarios are supported.
- Check source references and stable links. Remove template prompts, stand-in examples, and provisional claims. Keep validation results in the delivery summary or the caller's evidence record, while the model records the confirmed behavior those checks assess.
