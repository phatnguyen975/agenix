# CLI Commands

Choose a query from the [situation table](../SKILL.md#choose-a-query-by-situation). These examples and defaults follow the [CLI guide](https://github.com/colbymchenry/codegraph/blob/v1.6.7/site/src/content/docs/reference/cli.md) and [affected-test options](https://github.com/colbymchenry/codegraph/blob/v1.6.7/README.md#codegraph-affected) for the reference release. Check `codegraph help <command>` on the installed version for supported syntax, flags, and defaults.

## Invocation Examples

Pass the intended project path to `status` and the confirmed index root to queries. A project path selects an index. Within that index, use a command-specific filter, an explicit target, or the relevant subset of results to limit the investigation. Use file paths relative to the index root and pass each path as one argument.

| Command Example                                                              | Relevant Options                                                                             |
| ---------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `codegraph status "<project-root>" --json`                                   | Pass the project path as a positional argument.                                              |
| `codegraph files --path "<project-root>" --filter "<directory>"`             | Use `--json` to inspect file metadata and indexing errors.                                   |
| `codegraph query "<name>" --path "<project-root>" --json`                    | Use `--kind` and `--limit` to narrow symbol search.                                          |
| `codegraph explore "<question>" --path "<project-root>"`                     | Name a relevant file or symbol in the question.                                              |
| `codegraph context "<task>" --path "<project-root>" --format json`           | Use `--max-nodes` to bound symbol context or `--no-code` to omit source excerpts.            |
| `codegraph node "<symbol>" --path "<project-root>" --file "<relative-file>"` | Use `--file` to narrow the query to a file when resolving a symbol.                          |
| `codegraph node "<relative-file>" --path "<project-root>"`                   | Pass a file path to read that file with line numbers.                                        |
| `codegraph callers "<symbol>" --path "<project-root>" --json`                | Use `--file` to narrow definitions and `--limit` to cap results.                             |
| `codegraph callees "<symbol>" --path "<project-root>" --json`                | Use `--file` and `--limit` as for `callers`.                                                 |
| `codegraph impact "<symbol>" --path "<project-root>" --json`                 | Set `--depth` for the scope of the investigation. Use `--file` to narrow definitions.        |
| `codegraph implementations "<type>" --path "<project-root>" --json`          | Use `--depth` to include indirect implementations or subtypes.                               |
| `codegraph cycles "<project-root>" --json`                                   | Scan the selected index for import cycles. Use the reported cycles to interpret exit code 1. |
| `codegraph affected "<relative-file>" --path "<project-root>" --json`        | Pass one or more changed paths. `--depth` defaults to 5.                                     |

## Index and Symbol Checks

- Use `files --json` to check individual paths and indexing errors alongside language-level counts from `status`.
- Narrow ambiguous names by qualification or file and check the returned definition. Reduce the traversal depth or narrow the definition when `impact` reports truncation.
- Read stderr warnings alongside JSON. Check `changedOnDisk` in `callers`, `callees`, and `impact`, and verify line numbers in listed files.

## Changed Files and Test Candidates

- For `affected`, pass paths as separate arguments or use `--stdin` with one path per line. Query a renamed file by its new path. Use available base evidence for dependencies on renamed or deleted paths missing from the candidate index.
- `--filter` replaces built-in test detection with a glob. Use it when the project needs a custom test-file pattern. Account for relevant omissions due to the filter or traversal depth.
- `affected` stops at process boundaries by default. Use `--cross-tier` when the question requires following indexed links across HTTP, queue, or event boundaries. Check relevant provider and client evidence for boundaries outside the graph.
