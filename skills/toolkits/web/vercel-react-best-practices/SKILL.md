---
name: vercel-react-best-practices
description: React and Next.js performance optimization guidelines from Vercel Engineering. This skill should be used when writing, reviewing, or refactoring React/Next.js code to ensure optimal performance patterns. Triggers on tasks involving React components, Next.js pages, data fetching, bundle optimization, or performance improvements.
license: MIT
metadata:
  author: vercel
---

# Vercel React Best Practices

Use these 70 rules to identify and address performance problems in React and Next.js. Start with the user interaction or page load that needs to improve.

## When to Apply

- Plan data fetching and code loading for a new component or route.
- Investigate slow responses, large bundles, redundant requests, or sluggish interactions.
- Review a change for performance regressions in the affected code.

## How to Use

1. Check the project's React and React DOM versions, framework, router, and runtime. Identify what runs on the server and what ships to the browser.
2. Open only the rules relevant to the problem. Use category priority as a starting point. Prioritize measured bottlenecks, especially before adding caches or memoization.
3. Adapt examples to the project's APIs and dependencies. Preserve authorization, request isolation, loading and error states, and keyboard behavior.
4. Compare the same scenario before and after the change. Check request timing, transferred bytes, or React Profiler commits as appropriate. Distinguish measured results from estimates.

## Rule Categories by Priority

| Priority | Category                  | Impact      | Prefix       |
| -------- | ------------------------- | ----------- | ------------ |
| 1        | Eliminating Waterfalls    | CRITICAL    | `async-`     |
| 2        | Bundle Size Optimization  | CRITICAL    | `bundle-`    |
| 3        | Server-Side Performance   | HIGH        | `server-`    |
| 4        | Client-Side Data Fetching | MEDIUM-HIGH | `client-`    |
| 5        | Re-render Optimization    | MEDIUM      | `rerender-`  |
| 6        | Rendering Performance     | MEDIUM      | `rendering-` |
| 7        | JavaScript Performance    | LOW-MEDIUM  | `js-`        |
| 8        | Advanced Patterns         | LOW         | `advanced-`  |

## Quick Reference

### 1. Eliminating Waterfalls (CRITICAL)

- [Check inexpensive synchronous conditions before fetching remote values](rules/async-cheap-condition-before-await.md).
- [Move `await` into the branch that needs the result](rules/async-defer-await.md).
- [Run independent operations with `Promise.all()`](rules/async-parallel.md).
- [Start each operation as soon as its inputs are ready](rules/async-dependencies.md).
- [Overlap independent work in API routes while respecting authorization](rules/async-api-routes.md).
- [Stream independent content with `Suspense`](rules/async-suspense-boundaries.md).

### 2. Bundle Size Optimization (CRITICAL)

- [Check barrel import costs before switching to public subpaths](rules/bundle-barrel-imports.md).
- [Prefer statically analyzable import and file-system paths to avoid broad bundles and traces](rules/bundle-analyzable-paths.md).
- [Load heavy Next.js Client Components on demand with `next/dynamic`](rules/bundle-dynamic-imports.md).
- [Defer nonessential third-party code until after hydration](rules/bundle-defer-third-party.md).
- [Load optional modules when the feature is activated](rules/bundle-conditional.md).
- [Preload likely targets on hover or focus](rules/bundle-preload.md).

### 3. Server-Side Performance (HIGH)

- [Authenticate and authorize every Server Action](rules/server-auth-actions.md).
- [Deduplicate work within a Server Component request using `cache`](rules/server-cache-react.md).
- [Bound cross-request caches and isolate data by scope](rules/server-cache-lru.md).
- [Avoid duplicate data in props sent by Server Components](rules/server-dedup-props.md).
- [Reuse immutable static assets across requests](rules/server-hoist-static-io.md).
- [Keep mutable request data out of module scope](rules/server-no-shared-module-state.md).
- [Minimize data passed to Client Components](rules/server-serialization.md).
- [Restructure components to parallelize fetches](rules/server-parallel-fetching.md).
- [Start nested requests as each parent resolves](rules/server-parallel-nested-fetching.md).
- [Defer nonessential work with `after()` in Next.js 15.1+](rules/server-after-nonblocking.md).

### 4. Client-Side Data Fetching (MEDIUM-HIGH)

- [Use SWR for automatic request deduplication](rules/client-swr-dedup.md).
- [Deduplicate global event listeners](rules/client-event-listeners.md).
- [Use passive touch and wheel listeners when scrolling can proceed](rules/client-passive-event-listeners.md).
- [Version and minimize `localStorage` data](rules/client-localstorage-schema.md).

### 5. Re-render Optimization (MEDIUM)

- [Defer reads used only in callbacks](rules/rerender-defer-reads.md).
- [Extract expensive work into memoized components](rules/rerender-memo.md).
- [Keep default values passed to memoized children stable](rules/rerender-memo-with-default-value.md).
- [Depend on the specific values an Effect reads](rules/rerender-dependencies.md).
- [Subscribe to derived values when only those values affect rendering](rules/rerender-derived-state.md).
- [Calculate derived values during render](rules/rerender-derived-state-no-effect.md).
- [Use functional updates when the next state depends on previous state](rules/rerender-functional-setstate.md).
- [Pass an initializer to `useState` for expensive initial values](rules/rerender-lazy-state-init.md).
- [Skip `useMemo` for cheap primitive expressions](rules/rerender-simple-expression-in-memo.md).
- [Split hooks with independent dependencies](rules/rerender-split-combined-hooks.md).
- [Put interaction logic in event handlers](rules/rerender-move-effect-to-event.md).
- [Use `startTransition` for non-urgent updates](rules/rerender-transitions.md).
- [Defer expensive renders with `useDeferredValue`](rules/rerender-use-deferred-value.md).
- [Use refs for frequent updates that do not affect rendering](rules/rerender-use-ref-transient-values.md).
- [Define components outside their parents](rules/rerender-no-inline-components.md).

### 6. Rendering Performance (MEDIUM)

- [Try animating a wrapper when SVG transforms are slow](rules/rendering-animate-svg-wrapper.md).
- [Use `content-visibility` for long lists](rules/rendering-content-visibility.md).
- [Extract static JSX outside components](rules/rendering-hoist-jsx.md).
- [Reduce SVG coordinate precision](rules/rendering-svg-precision.md).
- [Match the server output and initial client render](rules/rendering-hydration-no-flicker.md).
- [Suppress only unavoidable hydration differences](rules/rendering-hydration-suppress-warning.md).
- [Preserve hidden UI state with `Activity` in React 19.2+](rules/rendering-activity.md).
- [Use explicit conditions when `0` could appear in the UI](rules/rendering-conditional-render.md).
- [Track pending async Actions with `useTransition` in React 19+](rules/rendering-usetransition-loading.md).
- [Prioritize critical resources with resource hints in React DOM 19+](rules/rendering-resource-hints.md).
- [Choose `defer` or `async` for external classic scripts](rules/rendering-script-defer-async.md).

### 7. JavaScript Performance (LOW-MEDIUM)

- [Group layout reads and writes separately](rules/js-batch-dom-css.md).
- [Build a `Map` for repeated key lookups](rules/js-index-maps.md).
- [Cache object properties in loops](rules/js-cache-property-access.md).
- [Cache repeated pure computations within a bounded scope](rules/js-cache-function-results.md).
- [Reuse storage reads with explicit invalidation](rules/js-cache-storage.md).
- [Combine repeated array passes in hot paths](rules/js-combine-iterations.md).
- [Check array length before expensive comparison](rules/js-length-check-first.md).
- [Return early from functions](rules/js-early-exit.md).
- [Reuse regular expressions when safe](rules/js-hoist-regexp.md).
- [Find extrema in one pass](rules/js-min-max-loop.md).
- [Use `Set` or `Map` for repeated lookups](rules/js-set-map-lookups.md).
- [Use `toSorted()` to preserve the original array](rules/js-tosorted-immutable.md).
- [Use `flatMap` to map and filter in one pass](rules/js-flatmap-filter.md).
- [Defer non-critical work to browser idle time](rules/js-request-idle-callback.md).

### 8. Advanced Patterns (LOW)

- [Exclude Effect Events from dependency arrays in React 19.2+](rules/advanced-effect-event-deps.md).
- [Keep subscriptions stable when event handlers change](rules/advanced-event-handler-refs.md).
- [Run one-time client initialization outside repeated mounts](rules/advanced-init-once.md).
- [Read the latest callback inside an Effect with `useEffectEvent` in React 19.2+](rules/advanced-use-latest.md).

## Acknowledgments

Originally created by [@shuding](https://x.com/shuding) at [Vercel](https://vercel.com).
