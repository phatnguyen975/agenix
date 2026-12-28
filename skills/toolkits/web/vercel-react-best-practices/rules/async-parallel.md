---
title: Promise.all() for Independent Operations
impact: CRITICAL
impactDescription: reduces latency by running independent operations concurrently
tags: async, parallelization, promises, waterfalls
---

## Promise.all() for Independent Operations

When async operations have no interdependencies, execute them concurrently using `Promise.all()`.

**Incorrect (three sequential requests):**

```typescript
const user = await fetchUser();
const posts = await fetchPosts();
const comments = await fetchComments();
```

**Correct (three overlapping requests):**

```typescript
const [user, posts, comments] = await Promise.all([
  fetchUser(),
  fetchPosts(),
  fetchComments(),
]);
```

`Promise.all()` rejects on the first rejection. Other operations keep running. Handle partial failures separately if the results are independently useful.
