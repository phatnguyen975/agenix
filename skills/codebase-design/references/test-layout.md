# Test Layout

## Place Tests at Their Owning Boundary

Locate tests at the smallest owning scope that exercises the required behavior or interaction. Use the project's terminology, existing test strategy, and build constraints. Map applicable check identifiers to the chosen test locations where the strategy already defines them. A unit may be covered through a wider boundary when its behavior is meaningfully exercised there.

| Boundary                 | Typical Placement Decision                                                                                                                                         |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Module                   | With the owning module or in its corresponding test tree, using its public surface where useful                                                                    |
| Adapter or Integration   | With the integration owner, at the scope that can exercise the actual interaction                                                                                  |
| Consumer Contract        | With the responsible consumer and provider or published-interface verification, per the [compatibility policy](dependency-rules.md#protect-consumer-compatibility) |
| End-to-End or Cross-Unit | With the release unit or explicitly owned cross-unit suite that exercises the public entry points                                                                  |

Choose colocated tests when discovery and artifact contents match the project's build and packaging rules. Choose a separate tree when packaging, test discovery, or project convention favors it. A hybrid can serve distinct scopes if contributors can trace source to test ownership and know which test runs exercise each boundary.

## Define Access and Test Support

Keep private fixtures and builders with their tests. Extract shared test support when a stable need and owner justify it, and prevent production imports from test-only sources. Use the project's supported mechanism for tests that need access to their owning module's internals. Keep cross-module tests on intended interfaces unless an explicit exception serves a specific check.

A test double can isolate an owning module from a dependency. For example, tests for payment decisions can use a fake for a payment port, while an adapter or contract check exercises the actual integration if required. Assign shared doubles and fixtures a scope, and isolate state when tests are expected to run independently or in parallel.

## Record Discovery and Execution

For relevant tests, state the path, exercised interface or interaction, owner, and applicable run stage. Use verified command references where available and identify environment requirements. Keep intended structure and run stages distinct from observed results. Apply [structural enforcement](structural-enforcement.md#verify-coverage-and-results) when a test asserts a dependency or ownership boundary.
