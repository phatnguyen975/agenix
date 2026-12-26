# Test Environments

## Tool Selection

Respect project constraints and mandated tools. Identify the unmet need before proposing a new tool. Check documented compatibility against the selected versions and use configuration and run evidence to establish which environments actually support the tool.

| Decision      | Compare                                                                                                       |
| ------------- | ------------------------------------------------------------------------------------------------------------- |
| Coverage      | Can the tool reach the required boundary, control dependencies, and observe the outcome?                      |
| Compatibility | Which runtimes, versions, platforms, permissions, and execution environments does it support?                 |
| Evidence      | Can it distinguish failures from setup errors, identify what ran, and produce usable diagnostics and records? |
| Cost          | What setup, licensing, execution time, maintenance, or specialist knowledge does each viable option require?  |

Compare viable options against the same constraints and explain the trade-off behind your recommendation. Confirm stack or access constraints that determine which tools can work. Record installation and verification of the selected tool as setup work where needed.

## Targets and Dependencies

Distinguish the execution environment from the target under test, such as a browser, device, or runtime version. Include combinations required by the support policy. For other combinations, justify representative selections by shared behavior, cover known outliers, and identify remaining exposure.

For example, a shared parser can use the same input checks across platforms. Test platform-specific file handling on the affected operating systems.

| Dependency Choice                              | Appropriate Use                                                                   | Remaining Question                                                                                        |
| ---------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| Real implementation in an isolated environment | Verify behavior that depends on the actual engine, library, service, or protocol. | Which configuration, topology, and version differences could change the outcome?                          |
| Substitute such as a stub, fake, or emulator   | Control rare responses, isolate one participant, or obtain fast feedback.         | What keeps the substitute aligned with the dependency? Where will any required real exchange be verified? |
| Provider sandbox                               | Exercise an authorized external environment with controlled accounts and data.    | Which interactions are simulated, restricted, or different from the target service?                       |

Record which dependencies are real or simulated, including inside a provider sandbox. Identify access, quotas, connectivity, readiness conditions, and ownership of shared resources. If access is unavailable, establish a feasible way to obtain the required evidence before the decision deadline or raise the constraint with the user.

## Data and Isolation

- **Select data.** Choose representative sizes, boundary values, invalid inputs, and initial states that distinguish the expected outcomes. Prefer synthetic data and approved non-sensitive fixtures. Keep credentials and sensitive records out of fixtures, logs, and reports.
- **Control state.** Specify how to provision, seed, verify readiness, reset, and clean up the test resources, including after failure. Limit destructive operations to authorized disposable resources and prevent external effects such as live notifications.
- **Plan concurrency.** Isolate parallel runs by account, namespace, or instance where possible. For a concurrency check, share only the state needed to create the intended contention. If isolation is unavailable, specify exclusive access or a scheduling constraint.
- **Control variability.** Identify relevant clocks, time zones, random inputs, queues, and external events. Plan reproducible seeds or captured inputs and observable completion conditions with justified time limits. Preserve real timing or variation when it is the subject of the check.

Check whether a run could pass only because an earlier check prepared its state. Make any required sequence explicit within the scenario and isolate independent checks from one another. See [Playwright's isolation guidance](https://playwright.dev/docs/best-practices#make-tests-as-isolated-as-possible) for a browser example.
