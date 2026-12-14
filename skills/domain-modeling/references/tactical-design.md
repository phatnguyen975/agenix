# Tactical Design

Use tactical patterns when they make domain behavior, identity, or rule ownership clearer. Start with the rules and scenarios that need explanation. Choose modeling depth based on those needs, such as a supporting capability with a strict guarantee.

## Place Domain Behavior

Start with the decision and its governing rules. Put behavior with the concept whose responsibility it expresses, using the distinctions below when identity or operation placement matters.

- **Entity.** Use an entity when the domain needs to recognize the same instance over time or tell two instances with equal attributes apart. Define what makes two observations refer to the same instance, even when identification relies on an assigned reference. Put identity-dependent behavior with that entity or its owning aggregate.
- **Value Object.** Use a value object when values with the same domain-relevant attributes are interchangeable. Put intrinsic constraints and calculations with the value. Treat a change as replacing the value. Different contexts may model the same concept differently.
- **Domain Service.** Use a named operation for a significant domain decision or calculation with no natural home in an entity or value object. State the inputs, rules, and results in domain terms. Check whether one concept already owns the decision even when several concepts contribute information.

Distinguish a precondition for a decision from a condition the model must preserve across changes. For example, a current license might be required at approval time, while continued license validity might be required for ongoing eligibility. These are different rules and their consequences need separate evidence. Use [Derive the Consistency Boundary](aggregate-design.md#derive-the-consistency-boundary) where a hard invariant governs a change.

Use [Explore a Scenario](behavior-discovery.md#explore-a-scenario) for policies that govern a reaction. For the tactical patterns, see [Entities](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf#page=18), [Value Objects](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf#page=19), and [Services](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf#page=21) in the DDD Reference.

## Model State-Dependent Behavior

Describe the states and conditions that change which actions are allowed. For a material transition, capture the starting state, trigger, governing rule, decision owner, and result. Include the effect of a refusal, such as whether the existing state remains, and check terminal states or reopening where relevant.

A derived condition can become true without a modeled state change, such as being overdue once a deadline passes. If the domain requires a decision or reaction at the deadline, identify its owner and outcome explicitly.
