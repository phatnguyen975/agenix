# Diagnosis

## Observe the Failing Path

Trace a wrong result backward through the operations that produced it. At each step, check what the operation received, what it assumed, and which state it read or changed. For missing behavior, trace forward from the last confirmed event to the decision, delivery, or scheduling point where progress stopped.

Use a working case to identify meaningful differences in data, control flow, configuration, and dependencies. Prefer existing traces or a debugger when they preserve the relevant conditions. If temporary instrumentation is authorized, tag it uniquely and capture only allowlisted fields at the suspected transition. Check whether observation itself alters timing, ordering, or state.

## Test Competing Explanations

Use the [experimental approach to troubleshooting](https://sre.google/sre-book/effective-troubleshooting/) to distinguish plausible mechanisms. Treat recent changes and caller suggestions as hypotheses and prioritize those that explain both the failure and the cases that still work.

1. State the suspected mechanism and an observation that would contradict it. When several explanations fit, choose an observation for which their predictions differ.
2. Run the smallest safe experiment that tests the prediction. For example, if a cache is stale, bypassing it should return newer data for the same key. Hold writes constant and verify that both paths use the same underlying source.
3. Restore equivalent starting conditions between trials. Where safe, remove and reintroduce the suspected factor and check whether the symptom follows it. For intermittent failures, compare repeated observations under matched conditions.
4. Record the prediction, actual observation, and what the result supports or rules out. If several explanations still fit, use the new evidence to refine the next probe.

## Bound the Conclusion

Distinguish the condition that triggered the failure from the defect that made it possible. A new input can expose a longstanding defect, so attribute its introduction to a particular change only when the history supports that conclusion.

- **Multiple causes.** Map each cause to the symptoms it explains. Test combinations when the failure depends on an interaction, then check any unexplained symptoms independently.
- **External systems.** Establish what crossed the boundary and which contract was violated. A client timeout alone cannot establish the provider's internal failure. Validate authorized local handling with representative responses or faults and report the scope of that result.
- **Unsafe or unavailable intervention.** Use independent observations that discriminate among the proposed mechanisms. If they only show correlation, describe the leading hypothesis and the missing test.
