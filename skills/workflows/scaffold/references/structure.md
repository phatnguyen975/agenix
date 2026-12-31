# Design the Codebase Structure

## Inputs and Applicability

Run `scaffold structure` first for every project. Read the approved `docs/project/settings.yaml`, `docs/features/catalog.yaml` and applicable `docs/blueprint/` records (`domain-model.md`, `system-design.md`, `tech-stack.md`, `database-design.md`, `ui-design/README.md`, `conventions/` and `test-strategy.md`), comparing them with any existing source, packaging, tests and contributor guidance while distinguishing observed layout from proposed design.

## Method

1. **Define release units and module boundaries.** Apply [Codebase Design](../../../capabilities/codebase-design/SKILL.md) to align release units, workspaces or packages and internal modules with the approved domain, system, data and client boundaries. Assign each module's ownership, public surface, allowed dependency directions, shared-code rules and compatibility obligations; for shared React component APIs, apply [React Composition Patterns](../../../toolkits/web/vercel-composition-patterns/SKILL.md). Resolve consequential layout trade-offs (such as single-package versus monorepo or primary grouping) with the user before finalizing the tree.
2. **Map source, tests and support assets.** Assign owning boundaries for source roots, entry points, build manifests, configuration loaders, `.env.example`, shared contract links (`docs/contracts/`) and generated outputs. Place test suites (by test level), fixtures, contract doubles, migrations, reference data and disposable service definitions under their owners, keeping design demos, feature prototypes, test fixtures and `.agenix/` excluded from production builds and packages.
3. **Specify structural controls.** Define enforceable dependency rules, public-surface access controls and generated-file freshness checks with stable IDs, naming the automated compiler, package-boundary, linter or CI mechanism to wire in `scaffold runtime` and `scaffold ci` and stating any manual-only gaps.
4. **Select instruction scopes.** Identify which modules or release units below the repository root need their own `README.md`, defining their parent-child hierarchy, responsibilities and boundaries while leaving README creation and updates to the `Scope Instructions` section of root `AGENTS.md` to `scaffold instructions`.
5. **Record the design.** Render `docs/blueprint/codebase-design.md` from the [codebase design template](../../../capabilities/codebase-design/assets/codebase-design-template.md) in the repository language, omitting inapplicable sections (such as transition steps for greenfield projects) and authoring prompts. Link `docs/blueprint/codebase-design.md` in the root `AGENTS.md` documentation map, leaving source directory creation, manifests and tooling installation to `scaffold runtime`.

## Outputs and Checks

Apply [codebase design verification](../../../capabilities/codebase-design/SKILL.md#verification) by tracing a representative feature change from its public interface through implementation, dependencies, tests and release unit, checking for cycles or missing ownership, verifying how planned controls catch a boundary violation and tracing instruction routing from root `AGENTS.md` through planned child scopes.

Validate `docs/blueprint/codebase-design.md` and root `AGENTS.md` separately with [`--record`](../../../../references/project-content.md#artifact-validation), then present the design, key trade-offs, planned structural controls and selected instruction scopes for approval. Update approval metadata only after human confirmation and revalidate `docs/blueprint/codebase-design.md`.

## Next Action

Recommend `scaffold runtime` after structure approval.
