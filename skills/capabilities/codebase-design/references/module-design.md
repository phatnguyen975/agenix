# Module Design

## Derive Modules from Responsibilities

Start with responsibilities, rules, and changes the product must support. Trace representative operations through the code, where available, and identify the decisions that tend to change independently. Group the code that implements a shared decision or invariant under its owner. Expose the operations consumers need through a deliberate boundary. [Parnas's Decomposition Criteria](https://cse.hkust.edu.hk/~charlesz/comp610/paper/p1053-parnas.pdf#page=6)

A boundary may be a namespace, package, build module, or source subtree with an explicit import rule. Choose the mechanism the project can maintain and relate it to real source paths. Use established domain language where it explains ownership, and distinguish a domain boundary from its source-code realization.

## Choose Whether to Split, Merge, or Retain

Consider the expected change path, consumer needs, and the cost of crossing the boundary. Check whether the same code changes together because it owns one responsibility or because existing interfaces leak decisions. Use source, representative scenarios, and change history when available. These signals inform the choice without setting a universal size or coupling threshold.

| Signal                                                      | Consider                                        | What to Check                                                          |
| ----------------------------------------------------------- | ----------------------------------------------- | ---------------------------------------------------------------------- |
| Responsibilities can change independently                   | Split or narrow a boundary                      | Who owns shared invariants and coordination?                           |
| Different consumers need different parts of one interface   | Narrow or separate the exposed interfaces       | Can one cohesive implementation still own both?                        |
| Modules change together and exchange implementation details | Merge or relocate the shared decision           | Would a better interface preserve meaningful ownership?                |
| A facade mainly forwards calls                              | Remove it or make its responsibility explicit   | Does it protect stable callers from a volatile boundary?               |
| A module is hard to navigate                                | Regroup its internals or split a responsibility | Which likely changes become easier and which crossings would increase? |

For example, order creation and retrieval may belong to one module when they depend on the same invariant and persistence representation. A notification provider can live behind a seam in that module or belong to a separate notification module if it has its own lifecycle and consumers. Compare those choices using actual change and ownership needs.

## Define the Public Surface

For each relevant module, state its responsibility, owner when established, intended consumers, and the smallest surface those consumers need. Identify actual or proposed exports, entry paths, events, or commands and which implementation decisions stay private. Distinguish interfaces used only inside the project from those supported across release boundaries when their guarantees differ. Mark a module as internal to its owning scope when it has no interface for outside consumers.

An interface includes behavior and guarantees along with names and types. Keep representations, technology-specific errors, and mutable state inside the owner when consumers can use a stable operation. Document only the guarantees that affect the boundary and link to the owning contract for details.

| Collaboration           | Source Design Implication                                                                          |
| ----------------------- | -------------------------------------------------------------------------------------------------- |
| Direct Use              | A caller uses the callee's intended entry point and relies on its contract                         |
| Coordination            | An orchestrator may depend on participant interfaces while participants remain independently owned |
| Event Publication       | Identify who owns the event contract and which consumers rely on it                                |
| Replaceable Integration | Choose a meaningful port and adapter when the caller needs to isolate an external implementation   |

Confirm the selected surface with a representative consumer and use the [dependency model](dependency-rules.md#define-the-dependency-model) to describe actual and permitted edges. Choose a [control](structural-enforcement.md#select-an-enforcement-mechanism) for boundaries that need protection. If a module is represented chiefly by paths and review, document that limitation.
