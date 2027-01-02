# Verification and Evidence

Plan verification against observable acceptance criteria before writing code. Workflows execute checks and record observed results; the read-only verifier evaluates recorded evidence without modifying repository or tracker state.

## Verification Methods

Define each task's observable `criteria` and `verification` block (`method`, `level`, `environment`, `checks` and conditional `exception` or `procedure`) during `build tasks`. Choose `level` from `unit | component | contract | integration | system | e2e` to match the risk, give every prerequisite task a local automated check and reserve human-only manual tasks (`checks: []`) for leaf tasks with no dependents.

| Method       | Required Discipline                                                                                                                                                        |
| ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `test-first` | Default. Write the acceptance check, observe the intended assertion fail, implement the behavior and refactor with checks passing. Environment errors do not count as red. |
| `test-after` | Requires an approved task-specific `exception` during planning. Agree on expected results first and complete automated checks during `build implement`.                    |
| `manual`     | Requires a reproducible `procedure` with expected observation and reviewer defined in advance. Record the human judgment and run any applicable automated checks.          |

Execute task checks through their verified operation IDs in `docs/project/environment.yaml`, which owns working directories, runtimes, services, fixtures, reset and cleanup. Isolate every check from production resources and real users, report missing capabilities or permissions and obtain explicit approval before changing tools, assertions or test modes.

During independent ticket development, use contract-based mocks to exercise real client request and response paths, validating mock payloads against shared contracts and keeping mocks out of production code. Test changes against the real runtime or interface boundary during implementation, and require specified real integrations for whole-feature acceptance.

## Evidence and Decisions

Store shared phase decisions on the phase PR. Store ticket results and decisions in the local ticket YAML (`results` and `decisions`) or, in remote modes, in the parent ticket discussion, linking them from the delivery PR so commits never need to reference post-publication identifiers.

When approved intermediate steps stay local on a shared phase branch without a draft PR, each checkpoint commit identifies the approved candidate. If a later session lacks that approval context, confirm the exact local revision with the human before building on it and record the combined decisions on the phase PR upon publication.

- **Check results.** Record the tested commit SHA or tree hash as `revision`, `check`, `verdict` (`pass | fail | blocked`), `observed` outcome and optional `environment` and `references`; include browser, viewport and scenario for UI checks.
- **Human decisions.** Record the reviewed `revision`, decision `outcome` covering scope, findings, accepted risks and pending actions, `confirmed-by`, ISO 8601 `confirmed-at` and durable `references`.
- **Delivery trail.** Link reviewed content, implementation commits, PR head, tested integration and actual default-branch revision, preserving prior results and decisions as append-only history when a candidate changes.

Inspect the actual output behind every evidence reference before relying on it. Reuse prior results only while the candidate, relevant inputs and environment remain equivalent; rerun affected checks after changes and renew approvals for material differences.

| Observation                                                           | Action                                                                                                                   |
| --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Required check passed on the current candidate                        | Confirm only the criteria that check actually exercised.                                                                 |
| Check or human assessment failed                                      | Preserve the failure on the tested revision, identify its owner and distinguish product defects from environment errors. |
| Required job, review or merge is pending                              | Report when it can finish and what remains blocked until it does.                                                        |
| Evidence is missing, stale, skipped, empty, inaccessible or unrelated | Withhold verification and report the exact missing proof.                                                                |

## Read-Only Status Assessment

Run [verify-status.py](../scripts/verify-status.py) with `--project "<worktree>"` and one full Agenix ID. Without `--repository`, it validates local declarations and dependency graphs offline; pass `--repository "<owner>/<repo>"` matching project settings and `origin` for live GitHub or Jira reads, and `--evidence` to supply approved evidence references as a JSON object keyed by full Agenix ID via a UTF-8 file (`--input "<path>"` under `.agenix/scratch/`, preferred over shell text pipes) or UTF-8 bytes on standard input:

```shell
python -B "<installation>/scripts/verify-status.py" --project "<worktree>" F003-T02 --repository "<owner>/<repo>" --evidence --input "<worktree>/.agenix/scratch/F003-T02-evidence.json"
```

Derive expected check names, decisions and mappings from approved inputs independently of the candidate, including entries for required children and prerequisites:

| Evidence Scope         | JSON Fields for Each Keyed Item                                                                                                                                        |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Task                   | Full-SHA `head`, implementation `commit` (optional for `manual` tasks with `checks: []`), string `pr` for a published candidate and `decision` for manual acceptance.  |
| Ticket or feature      | String `pr`, full-SHA `head` and tested `integration`, non-empty `checks` and `post-checks`, optional `integration-checks` and approved `decision`.                    |
| Decision object        | PR comment string `id`, verified `author` and exact `body` naming both the item ID and reviewed `head`; confirm human authority before supplying it.                   |
| Remote task plan       | On the parent ticket, provide approved `tasks` (each with native `key`) and the parent discussion `plan` comment (`id`, `author`, `body`) citing each task ID and URL. |
| Remote ticket metadata | Parsed automatically from the native description (`Covers` and `Dependencies`); supply `covers` or `depends-on` on the ticket proof only to override when needed.      |
| Remote cancellation    | On a canceled remote ticket or task, supply `cancellation` (`reason`, `affected`, `canceled-by`, `canceled-at`, `references`) when verifying parent completion.        |

The verifier resolves task checks through `operations` in `docs/project/environment.yaml` at the reviewed head. It checks all mapped `ci-jobs` and requires the latest local-only result to pass on the implementation commit, its tree or the reviewed head.

In remote modes, include local-only `results` in the task data and confirm each task ID, revision, check, verdict and observation together in a parent discussion comment. Match `plan.body` and task `results` against the tracker's plain-text read-back of parent comments, while `decision` always references the GitHub delivery PR comment.

Read `declared`, `verified`, `ready` and `blockers` separately in the JSON output. The helper checks Git ancestry, merged records, GitHub check runs, tracker mappings and decision comments; inspect job contents, local outputs, manual judgments and branch protections directly before accepting work.

### Post-Merge Repairs

Link the new `fix` ticket to the failed delivery through its existing `references`, using the failure evidence HTTPS URL as `source` and `Repair <original-ticket-id> at <full-merge-sha>` as `focus`. Keep the repair independent of the original ticket's closure.

Supply both tickets' proofs in the same input. On the original ticket, retain `post-checks` and add a `repair` object with the repair ticket `id`, the original merge SHA as `revision` and the exact `failed-jobs` list for CI failures; omit `failed-jobs` for defects outside CI and inspect that failure evidence directly.

The verifier matches the repair reference, checks each listed failure at the original merge (or passing post-checks when `failed-jobs` is omitted) and requires passing original `post-checks` at the verified repair revision. Use the final accepted delivery for feature evidence.

## Completion Criteria

Complete all applicable local checks before publication and classify remaining CI jobs by the earliest stage where they can run; every task must be verifiable before merge, while post-merge checks belong on the ticket or feature. On the [final ticket of a feature](git-publication.md#merge-and-delivery), run whole-feature acceptance against the current default branch once every other required ticket is verified complete. Exercise approved feature journeys, distinct applicable ticket checks, shared quality goals, real integrations and manual acceptance, repeating affected checks if the integration base changes.

1. **Tasks before merge.** Verify required implementation commits referencing the task ID, passing checks including PR jobs and any required human acceptance. Close any remaining remote tasks that awaited human or PR checks once those pass while the parent ticket remains open, and confirm each owning record reports `done`.
2. **Ticket after merge.** Verify the integrated default-branch content and required post-merge jobs. Confirm `done` in the merged local record or close the authorized remote ticket and read back its mapped `done` status.
3. **Feature after ticket verification.** Confirm every required ticket is verified complete, the merged feature record declares `done`, whole-feature acceptance covers the integrated result and all required feature checks passed.

Verify [parent coverage and cancellation decisions](work-items.md#changes-to-approved-work) at every level, record final results on the delivery PR and [reevaluate dependents](work-items.md#dependency-evaluation) after each verified completion. Withhold dependent work and production exposure whenever required evidence or a tracker update remains unconfirmed, even if a record declares `done`.
