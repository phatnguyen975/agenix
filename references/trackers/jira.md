# Jira Cloud

Scope every Jira Cloud operation to the verified site, cloud ID and project key through `jira.py`, rendering descriptions from [native-ticket.md](../../templates/tracking/native-ticket.md) and [native-task.md](../../templates/tracking/native-task.md) under the [remote publication rules](../work-items.md#remote-publication). The helper converts standard Markdown (including `https://` links) into [Atlassian Document Format](https://developer.atlassian.com/cloud/jira/platform/apis/document/structure/) (ADF), preserves headings and link URLs on plain-text read-back and enforces work-item rules, mappings and read-back checks. It sends cloud-scoped HTTPS requests to `https://api.atlassian.com/ex/jira/{cloudId}/rest/api/3` with private authentication, full pagination, bounded retries on `Retry-After` and sanitized responses.

## Access and Configuration

1. **Confirm the target.** During `setup configure`, verify the site URL, cloud ID and project key; during `setup join`, verify those same identifiers against merged `docs/project/settings.yaml`.
2. **Initialize private credentials.** Keep personal credentials in `.agenix/credentials/jira.yaml` under [private workspace rules](../project-content.md#private-workspace), running `jira.py --project "<worktree>" initialize --write` to create a missing file with empty `email` and `api-token` fields while preserving existing values. Never read `.agenix/credentials/jira.yaml` directly to inspect its contents.
3. **Authenticate privately.** Probe access with `jira.py ... identity`; pause only when credentials are missing, empty or rejected, instructing the developer to populate or rotate `email` and an expiring [scoped API token](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/) locally in `.agenix/credentials/jira.yaml` without pasting them in chat. Only the helper reads that file and builds the HTTP Basic header in memory; never place credentials or headers in prompts, arguments, logs, CI or outputs.
4. **Verify and recover.** Confirm caller identity, project ID, permissions and mappings; only `setup configure` persists shared IDs and mappings in `docs/project/settings.yaml`. If a token expires or is revoked, pause affected writes until private replacement and repeat identity, project and permission checks.

## Work Types and Statuses

Map tickets to Jira `Task` and tasks to Jira `Subtask` by default; if either type is missing or ambiguous, propose an existing pair at the same hierarchy levels for human approval, or pause setup if no compatible pair exists. Jira Cloud assigns one owner per item (`assignee`). Resolve a one-to-one `mapping` object with `ticket` and `task` entries, each pinning its Jira work type `id` and a `statuses` map from the six lowercase Agenix statuses to Jira status IDs in the required categories, and save it in `docs/project/settings.yaml` without altering Jira configuration:

| Agenix Status | Jira Status | Jira Category |
| ------------- | ----------- | ------------- |
| `blocked`     | Blocked     | To Do         |
| `ready`       | To Do       | To Do         |
| `in-progress` | In Progress | In Progress   |
| `in-review`   | In Review   | In Progress   |
| `done`        | Done        | Done          |
| `canceled`    | Canceled    | Done          |

During setup, verify required creation and transition fields, automation (including whether a subtask can close while its parent ticket stays open) and `Blocks` link support, recording verified link support in project settings. Report untested transitions until an authorized issue exists.

## CLI Operations

Invoke [jira.py](../../scripts/jira.py) with `--project "<worktree>"`, one named operation, `--site`, `--cloud`, `--key` and a JSON payload passed via a UTF-8 file (`--input "<path>"`, preferred over shell text pipes so backticks and non-ASCII text stay intact) or UTF-8 bytes on standard input (`{}` when no arguments apply); omit `--site`, `--cloud`, `--key`, `--input` and stdin only for `initialize`. Keep human-readable ticket, task and review Markdown drafts under `.agenix/drafts/` and temporary JSON request files under `.agenix/scratch/` per the [private workspace rules](../project-content.md#private-workspace).

Pass the saved `mapping` in the JSON payload for configured projects to pin work type and status IDs. Every Jira API write operation (all writes except `initialize`) additionally requires `--write` plus `actor` (verified account ID from `identity`), `project_id` and `mapping`, rejecting the call if any pinned value drifted:

```shell
python -B "<installation>/scripts/jira.py" --project "<worktree>" get --site "<site-url>" --cloud "<cloud-id>" --key "<project-key>" --input "<worktree>/.agenix/scratch/jira-input.json"
```

| Operation                                                                | Write | JSON Arguments                                                                                                 |
| ------------------------------------------------------------------------ | ----- | -------------------------------------------------------------------------------------------------------------- |
| `initialize`                                                             | Yes   | None; requires `--write` only and omits `--site`, `--cloud`, `--key`, `--input` and stdin                      |
| `identity`, `project`, `work_types`, `statuses`, `mapping`, `link_types` | No    | `{}` (plus optional `mapping` pin)                                                                             |
| `permissions`                                                            | No    | Optional issue `key` (checks project permissions when omitted)                                                 |
| `fields`                                                                 | No    | `role` (`ticket` or `task`)                                                                                    |
| `assignees`                                                              | No    | Optional `account` ID or text `query` (returns `accountId` and `displayName` without email)                    |
| `get`, `children`, `transitions`, `history`, `comments`                  | No    | Issue `key`                                                                                                    |
| `list`                                                                   | No    | Optional `feature` ID and/or Agenix `status`                                                                   |
| `search`, `get_link`, `get_comment`                                      | No    | Agenix `item` (`search`); `link_id` (`get_link`); `key` and `comment_id` (`get_comment`)                       |
| `create`                                                                 | Yes   | `item`, `title` (no ID prefix), `description`, `assignee`, optional `parent` key and `"fresh": true` first try |
| `edit`                                                                   | Yes   | Issue `key` plus `description` and/or `title` (no ID prefix; preserves `<item>: ` prefix)                      |
| `assign`                                                                 | Yes   | Issue `key` and assignable `account` ID, or `null` to unassign                                                 |
| `transition`                                                             | Yes   | Issue `key` and target Agenix `status`                                                                         |
| `comment`                                                                | Yes   | Issue `key` and Markdown `text` (idempotent by author and rendered body)                                       |
| `link`, `unlink`                                                         | Yes   | Issue keys `blocker` and `dependent` (`Blocks` direction); `unlink` also requires verified `link_id`           |

## Verifying Changes

Check project permissions before each batch and issue permissions before mutating an existing item, pausing affected writes whenever saved work type or status IDs drift:

- **Create and edit.** Include `"fresh": true` only on the first approved `create` attempt; omit it on recovery so delayed search indexing cannot create duplicates. At subtask creation, supply the parent key and the parent's current eligible `assignee` account ID, then verify the returned key, project, work type, parent, assignee, status and rendered text.
- **Link and unlink.** `jira.py link` verifies the created `Blocks` link direction (`blocker` blocks `dependent`) by read-back and returns its `link_id`; after an uncertain write, inspect links via `get` or `get_link` before retrying. Call `unlink` only for a verified obsolete link under an approved amendment.
- **Live transitions.** Follow [live status synchronization](../work-items.md#lifecycle-and-live-status) on active tickets and subtasks, including closing an automated subtask to `done` once all of its required checks pass locally. Inspect available transitions and required fields for the acting user, transition by mapped destination status ID and read back status and category; pause on missing, required-field or ambiguous transitions.
- **Ticket closure and cancellation.** Keep the ticket open in `in-review` until post-merge verification completes. Close subtasks that awaited human or PR checks once those pass, and close the ticket (`done`) or cancel any item (`canceled`) only with explicit approval and [verified completion](../verification-and-evidence.md#completion-criteria) or approved cancellation; because both map to Jira's `Done` category, verify the exact mapped status ID.
- **Recovery.** After any lost response or timeout, inspect the issue directly by key along with its links, comments and changelog (`history`), applying [recovery](../workflow-control.md#interruption-and-completion) before retrying.
