---
title: Track Pending Actions with useTransition
impact: LOW
impactDescription: tracks pending work during a transition
tags: rendering, transitions, useTransition, loading, state
---

## Track Pending Actions with useTransition

In React 19+, use `isPending` for the lifetime of an async Action. Keep controlled input updates synchronous. Track request status separately if you need per-request progress or cancellation.

**Incorrect (overlapping requests can clear the loading flag early):**

```tsx
function SearchResults() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<Result[]>([]);
  const [isLoading, setIsLoading] = useState(false);

  const handleSearch = async (value: string) => {
    setIsLoading(true);
    setQuery(value);
    const data = await fetchResults(value);
    setResults(data);
    setIsLoading(false);
  };

  return (
    <>
      <input
        aria-label="Search"
        value={query}
        onChange={(e) => handleSearch(e.target.value)}
      />
      {isLoading && <Spinner />}
      <ResultsList results={results} />
    </>
  );
}
```

**Correct (useTransition with built-in pending state):**

```tsx
import { useRef, useTransition, useState } from "react";

function SearchResults() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<Result[]>([]);
  const latest = useRef(0);
  const [isPending, startTransition] = useTransition();

  const handleSearch = (value: string) => {
    setQuery(value); // Update input immediately

    const request = ++latest.current;
    startTransition(async () => {
      try {
        const data = await fetchResults(value);
        if (request === latest.current) {
          startTransition(() => setResults(data));
        }
      } catch (error) {
        if (request === latest.current) throw error;
      }
    });
  };

  return (
    <>
      <input
        aria-label="Search"
        value={query}
        onChange={(e) => handleSearch(e.target.value)}
      />
      {isPending && <Spinner />}
      <ResultsList results={results} />
    </>
  );
}
```

Wrap updates after `await` in another `startTransition`. Transitions can overlap and do not cancel requests. The counter ignores stale responses. Handle errors from the current Action with an Error Boundary.

Reference: [useTransition](https://react.dev/reference/react/useTransition)
