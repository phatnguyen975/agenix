# Repository Layout

## Identify Build and Release Boundaries

Use the distinctions below when a directory, package, target, or deliverable could be mistaken for a different kind of boundary. For existing code, derive them from source roots, manifests, release configuration, and actual consumers. For a new structure, use the confirmed deliverables and describe the planned relationships.

| Boundary             | What to Identify                                                                             |
| -------------------- | -------------------------------------------------------------------------------------------- |
| Build Target         | A build system's named unit of work or output and the definition that controls it            |
| Package              | A grouping recognized by the language or package tooling and how it exposes or consumes code |
| Release Unit         | What is deployed, published, or distributed, who owns it, and which targets it includes      |
| Architectural Module | Source responsibility, owning unit or package, and the mechanism that controls access        |

A separately built target may contribute to more than one release unit, and an architectural module may span several packages. Identify what ships to whom when deliverables share source or build definitions.

## Map Source and Release Layout

Use an annotated directory tree to show how significant paths relate. Locate the source roots, entry points, and build definitions that contribute to each release unit. Include shared code, tests, tooling, and generated artifacts when their placement affects a decision. Annotate significant nodes with their purpose, ownership, or intended access.

For a small codebase, one tree may cover all significant paths. Add a focused subtree for an affected unit or module when its internal layout needs explanation. Use consistent paths across views and label each view as observed or proposed. Add a table only when readers need extra detail about the paths, such as what is built or shipped from them.

## Place Files and Directories

1. **Find the owner.** Trace the file's responsibility to its owning module or release unit. For an existing codebase, inspect the applicable instructions, manifests, and nearby code. For a new codebase, use the proposed ownership and confirmed toolchain constraints.
2. **Choose the placement.** Follow the applicable rule or use a location serving the same responsibility. Where no precedent exists, choose the simplest path that makes ownership clear and satisfies toolchain discovery. A framework-required entry point can delegate to the responsible module through its intended interface.
3. **Keep structure proportionate.** Place new files in the owning location where it fits. Add a directory or package when it clarifies a new responsibility, separates lifecycles, or serves a toolchain requirement. Apply [shared-code criteria](dependency-rules.md#assign-ownership-for-shared-code) before moving local helpers or assets into a common location.
4. **Check the proposed path.** Identify how the file is discovered, what may import it, where its tests belong, and whether consumers or documented paths would change. If a boundary or governing rule must change, record the choice and consequences using the Design workflow.

For example, a new invoice export should begin with the unit that owns invoice behavior. A framework-required route can call an invoice-owned operation, and the export template and fixtures can live with their responsible code or tests. Creating a root-level export package becomes a separate choice if independently owned consumers or build constraints justify it.

## Map Contributor Instructions

Define where a human or coding agent starts and how they find the design, governing rules, and local checks. Use the project's existing instruction format and discovery mechanism. Introduce a narrower instruction scope where a directory or release unit has materially different placement rules, interface restrictions, or checks. Keep common rules in their governing location.

For a proposed scope, record its path, applicable parent guidance, owned responsibilities, and links to the design and conventions that apply. Identify entry points and representative paths for new code and tests when they help navigation. Use verified commands or link to their maintained source, and label planned paths and checks. When relying on automatic loading or override behavior, confirm the selected host's actual support and provide an explicit navigation path for other readers.

Use a representative change to check the route from root guidance to the owning directory, allowed interface, test location, and governing check. If a change crosses boundaries, follow the guidance for both sides. Keep scope proposals in the design and create the instruction files when the requested work authorizes them.
