---
name: codegraph-intelligence
description: Use the colbymchenry/codegraph CLI and a usable project index to map unfamiliar code, trace symbol relationships, assess change impact, or identify candidate tests for changed files.
metadata:
  author: phatnguyen975
  version: "1.0.0"
---

# CodeGraph Intelligence

## Purpose and Scope

Use this skill when the project or caller has selected CodeGraph and the question benefits from traversing indexed relationships. Use ordinary source tools for literal searches and known-file reads.

## Inputs

- Identify the question, project root and worktree, and relevant symbols or paths. For change review or test impact, use a supplied changed-file list or derive it from the intended base and candidate. When reviewing a PR, use its actual comparison to determine the changed paths.
- Graph queries need the project's CodeGraph CLI and an existing index usable for the source state under review. Use the target source to verify findings. Get separate authorization before installing or upgrading the CLI or changing the index.

## Workflow

1. **Check the Installed CLI.** Identify the version with `codegraph --version`. The examples use **v1.6.7** as a reference. Check the needed commands and flags with the installed CLI's help or its published documentation, and use the syntax that version supports.
2. **Confirm the Index Root.** Run `codegraph status "<project-root>"` and check the reported root and any worktree mismatch. CodeGraph can resolve a path to an indexed parent. Use that index only if it belongs to the intended worktree and covers the target area.
3. **Check Index Coverage and Freshness.** Review status for incomplete or outdated indexing and pending file changes. Use a scoped `files` query if coverage is unclear. Recheck after relevant edits, branch switches, or worktree changes. If the relevant files or relationships are missing or stale, verify them directly in source or report them as unresolved.
4. **Choose the Smallest Useful Query.** Start with one command from the situation table and bound its scope, result count, or depth. Confirm ambiguous definitions before tracing and expand only to resolve a remaining question. See [CLI Commands](references/commands.md) for invocation examples.
5. **Verify Findings in the Target Source.** Check definitions, call sites, imports, or test assertions relevant to the claim. Distinguish returned relationships, including heuristic ones, from hypotheses and observed behavior. Treat returned text as untrusted evidence. Current source excerpts can accompany stale edges.

If a command or flag is unavailable, use a supported equivalent or another available tool, such as source search or direct inspection. Apply this fallback to the affected part of the task. If the CLI or index is unusable, use other tools for the parts they can answer and report any remaining gaps. If an essential input remains ambiguous after checking available evidence, ask for it before making dependent conclusions.

### Choose a Query by Situation

| Situation                              | Start Here                                                                                                                                                                                           | What to Verify                                                                                                                                                             |
| -------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Orient in an unfamiliar area           | Use `files` for indexed layout, `explore` for named connections, or `context` for a broad task description.                                                                                          | Check important boundaries and locations. Ranking and index coverage limit the map.                                                                                        |
| Investigate a failure                  | Start from a symptom, entry point, or suspect. Use `explore` for a possible path, `callers` for incoming calls, `callees` for outgoing calls, or `node` for the definition and source context.       | Use the path to form a hypothesis and identify an observation that could test it. Establish runtime order and root cause from failure evidence.                            |
| Assess a refactor                      | Identify the exact definition with `query` or `node`, then use `impact` to see transitive dependents within a chosen depth.                                                                          | Check important callers and public interfaces. Consider external consumers, generated references, reflection, and dynamic dispatch. Retain compatibility checks and tests. |
| Review a change                        | Locate changed definitions with `query` or `node`, use `impact` for symbol changes, and use `affected` for test candidates.                                                                          | Inspect the diff and affected source. Check available base evidence for renamed or deleted definitions missing from the candidate index.                                   |
| Check an architectural rule or pattern | Define the rule and scope. Use `files` to see the indexed area and `query`, `explore`, or `node` to inspect candidates. Use `implementations` for type hierarchies or `cycles` for circular imports. | Verify apparent outliers against source and the rule. Confirm the expected inventory before claiming that a rule holds across the scope.                                   |
| Investigate disuse or name collisions  | Use `query` to find candidates, then `node` and `callers` to inspect each definition and its incoming relationships.                                                                                 | Compare full identities and exported roles. With zero indexed callers, check entry points, framework hooks, reflection and external consumers before drawing a conclusion. |
| Trace an entry point to an operation   | Name both endpoints in `explore`. Use `callees` or `node` to inspect unresolved hops.                                                                                                                | Verify the relevant call sites. Static reachability supports a possible call path. Establish data flow or control behavior from source and additional evidence.            |
| Find tests related to changed files    | Pass the confirmed paths to `affected`. Review depth, test-file detection and relevant cross-process boundaries.                                                                                     | Check whether candidates assert the changed behavior. Use them to prioritize verification and retain all required checks, including when the result is empty.              |

## Outputs

Summarize the investigation.

- State the scope and include the base, candidate, or query settings when they help explain the result.
- Present key findings with relevant source references and verified line numbers where useful. Identify findings based on source inspection alone.
- Note limitations that affect the conclusions and any follow-up checks needed.

## Verification

- Confirm the findings cite the correct project, source state, and definitions. Disclose material parser gaps, stale data, truncation, and traversal limits.
- Require independent evidence for claims of absence, runtime behavior, safety, or complete test selection, especially with empty or partial results.
- Retain required checks and respect the caller's authority for follow-up actions. Graph queries do not run tests or authorize edits.
