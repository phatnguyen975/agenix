# Agenix Workflow Refactor Instructions

These instructions apply throughout the Agenix repository during the workflow refactor. Work directly on the plugin and exercise its workflows in isolated test projects.

Discuss maintainer work in Vietnamese and write repository documentation and instructions in English. Generated project content follows the consuming project's approved [language choices](docs/AGENIX.md#project-and-scope-instructions) and formatting conventions.

## Approved Decisions

- [Agenix](docs/AGENIX.md) defines product behavior, artifact contracts, supported environments and human authority.
- The [refactor plan](docs/PLAN.md) defines implementation order, resource ownership, skill selection and verification.
- Treat existing code and documentation as evidence of the current implementation. Follow the approved decisions when older materials differ. Use archived drafts under `.agenix/` only for historical comparison.

If an approved decision needs to change, explain the impact, recommend an option and describe the trade-offs. Obtain the user's decision before revising the owning document or starting dependent work. Continue unaffected work within the request.

## Start and Resume

1. Confirm the repository root, worktree, branch and remote. Inspect staged, unstaged and untracked changes and preserve unrelated work.
2. Locate the requested work in the [implementation order](docs/PLAN.md#implementation-order). Read its completion check, relevant proposal sections and prior verification results. Recheck any evidence affected by changes since the last session.
3. Inspect the affected resources, callers, templates and tests. Compare the checkout with the [target layout](docs/PLAN.md#source-layout) and confirm which tools and helpers are available.
4. Define the expected result and a check that can detect failure. Resolve routine questions from the repository and current official documentation. Ask about unresolved decisions that affect scope, correctness or authority.

## Implementation Boundaries

| Area                                              | Refactor Guidance                                                                                                                                                                              |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `skills/capabilities/` and `skills/toolkits/web/` | Preserve both trees in full. Read the relevant skill instructions and apply project-specific constraints in the calling workflow.                                                              |
| `skills/workflows/`                               | Follow the [workflow entry structure](docs/PLAN.md#workflow-entries). Keep routing in the entry point and step-specific logic in its owning procedure.                                         |
| `references/`, `templates/` and `scripts/`        | Give each [shared rule](docs/PLAN.md#shared-responsibilities), reusable format and deterministic check one owner. Keep phase-specific assets with their phase.                                 |
| `skills/README.md` and related guidance           | Update the catalog and consumers with each verified replacement. Retire superseded resources only after their replacements pass the planned checks.                                            |
| Host adapters, manifests and catalogs             | Follow the [host installation plan](docs/PLAN.md#host-installation). Keep the refactor isolated from published packages until the [release criteria](docs/AGENIX.md#release-criteria) are met. |

Build shared rules and helpers before phase skills. Implement and verify one invocation at a time using the verified outputs of earlier work. Define detailed procedures, templates and schemas when their owning phase begins. Correct defects at their source and rerun affected checks before advancing.

- **Skill selection.** Follow the [mapping for the invocation](docs/PLAN.md#skill-selection). Use the primary method for the applicable case. With **Direct**, the workflow or helper performs the work. Load supporting skills only when their conditions apply and preserve their substantive checks.
- **Runtime resources.** Resolve the read-only installation and the consuming project independently. Installed workflows must work without the maintainer checkout, plan or conversation history. Verify resource lookup outside the source tree.
- **Workflow behavior.** Require [explicit invocation](docs/AGENIX.md#invocation) for executable workflows and keep `guide` read-only. Enforce [approval boundaries](docs/AGENIX.md#approval-boundaries). End each invocation with results, evidence, blockers and the next eligible action, then wait for the user.
- **Tracking.** Apply the same [lifecycle and readiness rules](docs/AGENIX.md#lifecycle-and-readiness) across [tracking adapters](docs/PLAN.md#tracking-adapters). Verify completion from the required evidence before unlocking dependent tickets or features.

## Verification and Test Isolation

Follow the [refactor checks](docs/PLAN.md#refactor-checks) for the current stage. Test each invocation's success path and a relevant failure or interruption. Use isolated fixtures for rules and helpers, then exercise applicable integrations against real test services. Distinguish simulated outcomes, observed results and unverified behavior.

- **Agenix repository.** Obtain explicit approval for maintainer commits, pushes, merges and releases. Approval of the plan or a sandbox operation grants no publication authority here.
- **Disposable targets.** Use the [designated test environment](docs/PLAN.md#test-environment) under `.agenix/testing/`. Before writes, verify the sandbox Git root, branch, remote, account and applicable tracker project. Target the independent clone explicitly and limit live operations to the authorized test resources.
- **Credentials.** Follow the [Jira access procedure](docs/PLAN.md#jira-access) inside the sandbox. Only the helper reads credentials. Keep secrets and authorization headers out of prompts, logs, fixtures, evidence, version control and packages.
- **Recovery and cleanup.** Reconcile uncertain writes before retrying. Follow the [tracking mode and cleanup sequence](docs/PLAN.md#tracking-modes-and-cleanup). Preserve verified inputs, unresolved work and private credentials between cases. Leave final token revocation and removal of the test repository and Jira project to the maintainer.

## Content and Formatting

Apply these rules when writing or revising Markdown in repository documentation, workflow skills, references and templates. Preserve required frontmatter, machine-readable fields and format conventions specific to each file type.

### Content Quality

- Write for readers without chat history. Explain decisions, prerequisites and consequences in enough detail to act on them. Summarize background that does not affect the work.
- Define each rule once and link to its [authoritative source](docs/AGENIX.md#sources-of-truth) wherever it applies. Use consistent terminology and stable identifiers across files.
- When a decision changes, rewrite the affected sections and examples around the approved design. Remove obsolete instructions and explanations of superseded behavior.
- Verify material technical claims against current primary sources. Distinguish assumptions and recommendations from approved decisions.

### Writing Style

- Use direct, natural language, active voice and precise verbs. Remove filler, slogans and repeated explanations.
- State requirements explicitly, identify recommendations and specify when conditional instructions apply.
- Keep each paragraph focused on one idea and at most four sentences. Merge related short paragraphs when they read better together and split dense passages at logical boundaries.

### Markdown Formatting

- Use title case for headings and table headers. Preserve the exact spelling and case of identifiers and product names.
- Use paragraphs for explanations, bullets for unordered items, numbered lists for sequences and tables for mappings or comparisons.
- Use inline code for identifiers, filenames, paths, commands and literal values. Use fenced code blocks with the appropriate language tag for multiline examples.
- Use Mermaid for diagrams and tree characters in fenced `text` blocks for directory layouts.
- Follow the established metadata format for the document type. Use two trailing spaces for intentional line breaks within a paragraph or blockquote.
- Use descriptive link text, relative paths for repository content and explicit URLs for external sources. Link to the relevant section when available.

### Final Review

Reread each changed Markdown file in full and compare it with related documents and examples. Resolve contradictions, omissions, duplication and stale references. Check Markdown structure, paths, links, anchors and UTF-8.

## Review and Handoff

Review the full intended change, including new files and affected consumers. Verify that protected skill trees remain unchanged and private files stay out of shared artifacts. Check [coverage and release requirements](docs/PLAN.md#coverage-and-release) before claiming support for a host or tracking mode.

Keep a concise verification record with the relevant plan stage. Include the tested revision, expected and observed results, evidence and remaining gaps. Report changes, checks, limitations and the next eligible step in Vietnamese. Mark a stage complete only when its completion checks pass.
