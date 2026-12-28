---
name: vercel-composition-patterns
description: React composition patterns that scale. Use when refactoring components with boolean prop proliferation, building flexible component libraries, or designing reusable APIs. Triggers on tasks involving compound components, render props, context providers, or component architecture. Includes React 19 API changes.
license: MIT
metadata:
  author: vercel
---

# React Composition Patterns

Use composition to keep React component APIs clear as variants and shared state evolve. Start with props and `children`. Consider context when several layers pass along state or actions they never use.

## When to Apply

- Refactor components with conflicting mode flags or many layout options.
- Design reusable component APIs and compound components.
- Review where state lives and how related components coordinate.
- Choose between children, render props, and context for a specific use case.

## Quick Reference

Read only the rules relevant to the current decision. Check the project's supported React versions before adopting an API. Each rule has its own impact rating within its category.

### 1. Component Architecture (HIGH)

- [Avoid Boolean Prop Proliferation](rules/architecture-avoid-boolean-props.md) — Replace conflicting mode flags with explicit compositions. Keep independent options simple.
- [Use Compound Components](rules/architecture-compound-components.md) — Let callers arrange related parts that share behavior.

### 2. State Management (MEDIUM)

- [Decouple State Management from UI](rules/state-decouple-implementation.md) — Isolate state management when the same UI needs different implementations.
- [Define Generic Context Interfaces](rules/state-context-interface.md) — Agree on the state, actions, and metadata that consumers need.
- [Lift Shared State](rules/state-lift-state.md) — Move shared state to the closest common owner. Keep unrelated state local.

### 3. Implementation Patterns (MEDIUM)

- [Create Explicit Component Variants](rules/patterns-explicit-variants.md) — Name recurring variants by purpose, such as `ThreadComposer` or `EditMessageComposer`.
- [Prefer Children Over Render Props](rules/patterns-children-over-render-props.md) — Use children for structure and render callbacks when the caller needs data from the component.

### 4. React 19 APIs (MEDIUM)

- [React 19 API Changes](rules/react19-no-forwardref.md) — Check version support for `ref` as a prop and conditional context reads with `use`. Keep `forwardRef` for React 18 compatibility. `useContext` remains supported.

## How to Use

Identify the combinations callers actually need and the components that share state. Choose the simplest API that supports them. When refactoring, verify existing call sites, supported variants, and interactions such as editing, submitting, and focusing an input.

The TSX examples illustrate individual patterns and omit application-specific types, imports, and supporting components.
