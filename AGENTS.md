# Agenix — Plugin Instructions

This repository contains the Agenix plugin: workflow, capability and toolkit skills, shared rules, templates, portable Python helpers and host manifests. Maintain the plugin directly here and exercise live workflows only in isolated, disposable test repositories.

Write all repository documentation, skills, templates, code, comments and commit messages in English, and respond in the user's conversation language. Generated project artifacts follow the consuming project's own language and formatting rules.

## Repository Map

Read the authoritative source for the area you are changing before editing, and keep catalogs and manifests synchronized when files are added, moved or retired.

| Path                                 | Purpose                                                                                                                               |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------- |
| [docs/AGENIX.md](docs/AGENIX.md)     | Product specification covering scope, workflow phases, lifecycle rules, tracking, evidence, publication and release criteria          |
| [skills/README.md](skills/README.md) | Catalog of workflow, capability and toolkit skills, including upstream sources and pinned revisions                                   |
| `skills/workflows/`                  | Entry points (`SKILL.md`, `agents/openai.yaml`) and phase-specific procedures and assets for `guide` and `setup` through `ship`       |
| `skills/capabilities/`               | Reusable standalone engineering method skills                                                                                         |
| `skills/toolkits/`                   | Platform-specific toolkit skills (currently `toolkits/web/`) with upstream provenance and licenses                                    |
| `references/`                        | Shared runtime rules loaded by workflow skills (`workflow-control`, `project-content`, `work-items`, `verification`, `git`, trackers) |
| `templates/`                         | Shared project instruction, feature record and local/native tracking templates                                                        |
| `scripts/`                           | Portable deterministic Python helpers (`validate-artifacts.py`, `verify-status.py`, `jira.py`), `helpers/` modules and `tests/`       |
| Host plugin manifests and adapters   | Host-specific discovery and packaging metadata for Claude Code, Codex, Antigravity and OpenCode                                       |

## Maintenance Boundaries

- **Single source of truth.** Define each runtime rule and template once under `references/` or `templates/` and link to it from callers. Keep [docs/AGENIX.md](docs/AGENIX.md) as repository product documentation rather than a runtime dependency of installed skills.
- **Workflow skills.** Keep routing and shared phase rules in `SKILL.md`, step-specific procedures in `references/` and phase-only templates or workflows in `assets/`. Keep `guide` strictly read-only with implicit discovery allowed, and require explicit invocation (`disable-model-invocation: true` and `allow_implicit_invocation: false`) for every executable workflow.
- **Capabilities and toolkits.** Preserve existing skills under `skills/capabilities/` and `skills/toolkits/` unless a task explicitly updates, adds or retires them. Keep `LICENSE`, required notices and [skills/README.md](skills/README.md) provenance entries synchronized for every imported skill.
- **Runtime isolation.** Resolve the read-only plugin installation root and the consuming project worktree independently. Installed workflows must operate without this repository checkout or chat history.
- **Portable helpers.** Keep `scripts/` deterministic, standard-library-first and compatible with Python 3.11+ and pinned [scripts/requirements.txt](scripts/requirements.txt) across Windows, Linux and macOS, passing explicit arguments without shell evaluation so UTF-8 and spaces in paths work safely. Keep code clean without unnecessary inline comments or test-environment notes.
- **Host packaging.** Keep plugin identity, version, registered skill directories and invocation rules consistent across all supported host manifests and adapters, excluding `.agenix/` and maintainer-only files from runtime discovery and packages.

## Verification and Safety

Run the relevant checks after changes and report exact commands, observed outcomes and any checks that could not run.

- **Python helpers (`scripts/`).** Run `python -B -m unittest discover -s scripts/tests -t scripts -p "test_*.py"`, plus Ruff lint/format and static type checking when available. Add or update unit tests whenever helper behavior or schemas change.
- **Markdown, YAML and templates.** Validate modified non-template Markdown files with `records.document()` from `scripts/helpers/records.py`, verify relative links, heading anchors, UTF-8 encoding and YAML syntax, and confirm workflow descriptions match across `SKILL.md`, `agents/openai.yaml` and [skills/README.md](skills/README.md).
- **Live workflow tests.** Run end-to-end tests only in isolated, disposable Git repositories and authorized test trackers. Verify target repository, branch, remote, account and tracker project before any live write.
- **Secrets and privacy.** Never place credentials, tokens or authorization headers in prompts, logs, fixtures, code, commits or packages. Keep `.agenix/` ignored and untracked.
- **Git authority.** Preserve unrelated staged, unstaged and untracked changes. Require explicit maintainer approval before commits, pushes, merges, releases or destructive Git operations.

## Documentation and Formatting

Apply these standards to Markdown across repository documentation, workflow skills, references and templates while preserving required frontmatter and machine-readable fields.

- **Clarity.** Write for readers without chat history in direct, active voice without filler or repetition. Keep each paragraph focused on one idea and at most four sentences, distinguish verified facts from assumptions and verify material external claims against primary sources.
- **Structure.** Use title case for headings and table headers while preserving exact case for identifiers and product names. Use paragraphs for explanations, bullets for unordered items, numbered lists for sequences, tables for mappings, Mermaid for diagrams and tree characters in fenced `text` blocks for directory layouts.
- **Syntax.** Use inline code for identifiers, filenames, paths, commands and literal values, avoiding adjacent backtick spans. Use fenced code blocks with language tags, two trailing spaces for intentional line breaks, relative paths for repository links and explicit URLs externally.
- **Final check.** Reread every changed Markdown file in full against related documents and templates to resolve contradictions, duplication, stale terms and broken paths or anchors before finishing.
