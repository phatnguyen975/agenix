# <Module or Release Unit Name>

<Replace placeholders with confirmed scope facts, preserve existing team guidance outside
managed sections, omit inapplicable sections or tables and remove all angle-bracket
authoring instructions when rendering.>

<Briefly state what this scope does, link its parent scope and root AGENTS.md, and note
that local guidance supplements them without relaxing project safeguards or permissions.>

## Responsibilities and Boundaries

<State what this scope owns and explicitly excludes, its public interfaces and consumers,
owned data (when applicable) and allowed dependencies. Link applicable contracts,
architectural decisions and engineering conventions.>

## Structure and Constraints

<Identify key directories, entry points, lifecycle rules, generated files or local
constraints contributors must follow in this scope. Omit this section when the layout is
self-explanatory and no local constraints apply.>

## Verification

<Link relevant test locations and docs/project/environment.yaml, noting any local
prerequisites not covered by root AGENTS.md. Omit this section when root AGENTS.md
already covers every check for this scope.>

| Operation ID   | When to Run                    | Notes                                      |
| -------------- | ------------------------------ | ------------------------------------------ |
| <Operation ID> | <Change or verification stage> | <Test path, required service or condition> |

## Child Scopes

Read the matching child scope instructions before editing files under a child scope.

| Scope                      | Instructions                              | Ownership                                             |
| -------------------------- | ----------------------------------------- | ----------------------------------------------------- |
| <Directory path or module> | <Relative link to the scope instructions> | <Responsibilities and boundaries owned by this scope> |

<Add one row per nested child scope. Omit this entire section when this scope has no
nested child scopes.>
