# Test Levels

## Select the Test Scope

Choose the smallest reliable scope that exposes the expected outcome through an observable interface. Classify a check by the components it exercises and the dependencies it uses. Use the project's terminology.

Include the real adapter or collaborating components when the outcome depends on their interaction. Use controlled environments and isolated data for tests of real dependencies.

Choose the primary scope using the [scope and purpose examples](#map-common-scopes-and-purposes). Add complementary checks for materially different risks and [choose where to run them](#choose-where-to-run-checks).

## Map Common Scopes and Purposes

Level names vary by project. A scope describes the portion of the system exercised, while purposes such as acceptance and contract verification describe what the check establishes. Use both descriptions when a single label would obscure the evidence.

| Scope or Purpose           | What It Checks                                                                                                | Typical Limits                                                                                                        |
| -------------------------- | ------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| Unit or Isolated Component | Behavior at the interface of a small unit, with in-process collaborators as appropriate                       | Replacing an external boundary leaves the real integration unverified                                                 |
| Integration                | Interaction of components at a boundary, such as a persistence round trip or serialization through an adapter | Evidence covers the components wired into the test under the conditions exercised                                     |
| Contract                   | Conformance to a declared interaction, including required data, outcomes, or errors                           | Schema checks cover the asserted constraints. Verify any participant whose conformance is claimed                     |
| End-to-end                 | A journey through the assembled system via a relevant outer interface                                         | Evidence covers the journey and deployed wiring exercised. Keep broader rule matrices at faster scopes where possible |
| Acceptance                 | Whether an agreed stakeholder outcome or criterion is met                                                     | Applies at whichever scope exposes the outcome, with human judgment where the criterion requires it                   |

For example, use a unit check to verify that an empty order is rejected, an integration check to persist and reload an order, and a contract check for the payment message exchanged with a provider. Use an end-to-end check when the guarantee depends on a customer completing checkout through the assembled system. A browser can also exercise an isolated component, and an HTTP request can stop at an adapter. Identify the scope from the actual wiring.

## Choose Where to Run Checks

Distinguish the scope of a check from where it runs. Use fast local feedback for the cycle and keep broader suites or environment-dependent checks in the final verification plan as applicable. A project may use a real disposable dependency locally, in CI, or in both.

Record required checks, commands or procedures, targets, and prerequisites in the test list. If a required environment is unavailable, keep the check visible and describe the missing evidence. Record what any narrower substitute actually verifies.
