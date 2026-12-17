# Fitness Functions

Use a [fitness function](https://www.thoughtworks.com/content/dam/thoughtworks/documents/books/bk_building_evolutionary_architectures_second_edition_free_chapter.pdf#page=9) to assess one or more architectural characteristics objectively as the system changes. Choose coverage by risk, such as regressions in dependency direction, compatibility, recovery, or service behavior. One check may protect several drivers, and one driver may need checks at several levels.

## Define the Check

| Field           | What to Specify                                                                                          |
| --------------- | -------------------------------------------------------------------------------------------------------- |
| Property        | The architectural obligation and its driver or decision reference                                        |
| Method and Data | What to inspect or measure, sample population, environment, workload, and observation window as relevant |
| Criterion       | Observable pass condition and the source of the threshold or rule                                        |
| Execution       | Where, when, and how often it runs, the accountable role, and the execution state                        |
| Response        | Who responds and whether failure blocks progression, alerts, or starts investigation                     |
| Result          | Latest known outcome, evidence, scope, and limitations when available                                    |

Use agreed criteria for requirements and label criteria still awaiting confirmation as proposed. If an early warning has a different threshold, state its own response.

A service-level indicator measures service behavior and a service-level objective sets its target. The mechanism that evaluates the indicator against the target can serve as a fitness function. [Google SRE on Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)

## Select the Method and Placement

Choose the earliest stage that can provide credible evidence for the property. Use build or review for structural checks, and integration or pre-release for interactions under representative conditions. Evaluate live behavior at runtime and schedule checks that require periodic evidence, such as restore rehearsals. [Google SRE on Testing for Reliability](https://sre.google/sre-book/testing-reliability/)

| Property               | Typical Check and Placement                                                     | Evidence Limit                                              |
| ---------------------- | ------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| Module Isolation       | Dependency analysis for allowed directions and cycles on builds or reviews      | Covers the declared dependency model                        |
| Modifiability          | Review effort or affected modules for representative changes                    | Covers the sampled changes and development context          |
| Consumer Compatibility | Exercise supported producer and consumer revisions during integration           | Covers the exercised contracts and known consumers          |
| Latency                | Pre-release load test or evaluation of a production latency indicator           | Covers the measured workload, population, and dependencies  |
| Availability           | Evaluate successful outcomes or available time over the agreed service window   | Depends on the service boundary and eligible events or time |
| Recovery               | Rehearse restore or failover and measure recovery time and recovered state      | Covers the exercised incident and affected data             |
| Independent Release    | Rehearse release or rollback with other participants on supported versions      | Covers the exercised changes and versions                   |
| Security Controls      | Verify allowed and denied operations at the trust boundary during integration   | Covers the exercised controls, actors, and paths            |
| Observability          | Trace a representative fault across boundaries in a pre-release rehearsal       | Covers diagnosis for the exercised fault                    |
| Data Ownership         | Verify which identities can write to the authoritative store during integration | Covers access through the tested write paths                |

Exercise distributed failure cases where they affect the driver, such as dependency unavailability, duplicate delivery, or partial results. Use the agreed failure policy to choose a blocking gate, an alert, or a review, and treat runtime signals as release gates only when that policy authorizes it. Record the scope, owner, and expiry of approved exceptions.

Automate repeatable checks where the feedback is valuable. A manual check can be objective if it identifies the inputs, procedure, criterion, cadence, and recorded outcome. If the property cannot be evaluated objectively yet, state the evidence needed, who should obtain it, and how the property will be reviewed in the meantime.

## Track Execution and Results

Describe actual execution under the project's conventions. Use **Planned** for confirmed plans for routine execution, **Active** when evidence shows the check operates at its trigger or cadence, and **Suspended** when routine execution is paused. If routine execution is unplanned or its status is unconfirmed, state that explicitly. Record the result separately as **Pass**, **Fail**, **Not Run**, or **Unknown**.

A trial can yield a result before a recurring check is configured. Report the trial's outcome and evidence within its tested scope. An active check can fail. Flag stale or missing results when a decision depends on them.

For example, a build check can enforce that the Ordering module uses the Catalog module's public interface. Specify which dependency forms the check can see and who handles exceptions. If it ran once locally, report that trial separately from any proposed build enforcement. Revisit the check when its driver, dependencies, or evidence quality changes.
