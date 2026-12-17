# Crosscutting Concepts

Use for an architectural policy several elements must implement consistently or that materially affects several views. Examples include authorization across trust boundaries, error and retry semantics, shared data retention, and end-to-end telemetry. A single application can have crosscutting policies across its modules.

## Describe a Shared Policy

1. Name the requirement or decision that makes a shared rule necessary and identify the affected elements and boundaries.
2. State the rule, who owns it, how participants cooperate, and what they must preserve. Explain significant variations or approved exceptions and their scope.
3. Describe failure or change behavior where it changes an obligation. Link the relevant verification evidence or the proposed check.
4. Link the policy to its governing ADR when one exists, and reference the policy from affected views. Keep the shared obligations with the policy and the decision rationale in the ADR.

For example, a service that processes deferred commands may authenticate clients at its edge and require authorization from the boundary that owns the action. The policy states which authority accompanies a command, what a deferred consumer verifies, and what happens when evidence of authority is missing. Verification exercises the allowed, denied, and retry paths within that scope.
