# Build and Run the Project Skeleton

## Inputs and Applicability

Run `scaffold runtime` for every project after structure approval. Read `docs/blueprint/codebase-design.md`, `docs/blueprint/tech-stack.md` (including compatibility trials deferred to `scaffold`), `docs/blueprint/conventions/` and any applicable `system-design.md` or `ui-design/README.md`. Identify which entry points and checks can run independently and which require disposable services.

## Method

1. **Configure toolchain and static checks.** Pin approved runtime and tool versions on target platforms, configure reproducible dependency installation with lockfiles, build or packaging pipelines, and wire the formatter, linter, type checker and structural boundary checks defined in `codebase-design.md` and `conventions/`. Update `.gitignore` for build outputs, caches and local environment files while keeping `/.agenix/` ignored and preserving existing manifests or rules.
2. **Build the runnable skeleton.** Create the approved directory layout and minimal runnable entry points (such as server health/readiness routes, CLI entry points, library public exports or infrastructure root modules) without adding feature business logic. Implement fail-fast configuration loading, safe non-secret defaults, clean shutdown and required logging hooks, using `.env.example` strictly for safe application placeholders and keeping real secrets out of Git.
3. **Wire the web shell.** For web interfaces, implement the approved design tokens, theme setup and responsive shell from `docs/blueprint/ui-design/README.md`, applying [UI Styling](../../../toolkits/web/ui-styling/SKILL.md) where Tailwind or shadcn/ui applies and [React Best Practices](../../../toolkits/web/vercel-react-best-practices/SKILL.md) for React or Next.js loading. Keep design demos, feature prototypes, test fixtures and `.agenix/` excluded from production builds and packages.

## Outputs and Checks

Run dependency setup, every configured static and structural check and each build or packaging operation, resolving any errors and verifying deferred compatibility assumptions from `tech-stack.md` (routing any incompatible tool or version back to `architecture stack` rather than swapping silently). Inspect built outputs to confirm expected exports or entry points and exclusion of non-production files, then exercise every service-independent entry point as a real consumer — importing built libraries, running CLI commands or starting the application, verifying its observable readiness check and confirming clean shutdown.

For a visible web shell that runs independently, use [Playwright CLI](../../../toolkits/web/playwright-cli/SKILL.md) or an approved alternative to exercise the running frontend across target viewports and themes, stopping the local server when finished. Apply [Accessibility](../../../toolkits/web/accessibility/SKILL.md) to check roles, contrast, keyboard focus and reflow, store raw browser artifacts under `.agenix/evidence/scaffold-runtime/` and record browser, viewport, scenario and observed result.

Confirm [test-first evidence](../../../capabilities/tdd/SKILL.md#verification) for executable skeleton behavior, create `docs/project/environment.yaml` with initial `permissions` and verified `setup`, `build`, `check` and `start` operations, and validate it. Name any deferred startup or test checks with their required service dependencies, then present the candidate, evidence and limitations for human approval.

## Next Action

After runtime approval, recommend `scaffold services` if startup or checks require disposable dependencies. Otherwise, recommend `scaffold tests`.
