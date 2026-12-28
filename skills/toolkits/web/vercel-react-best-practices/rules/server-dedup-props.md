---
title: Avoid Duplicate Serialization in RSC Props
impact: LOW
impactDescription: reduces network payload by avoiding duplicate serialization
tags: server, rsc, serialization, props, client-components
---

## Avoid Duplicate Serialization in RSC Props

**Impact: LOW (reduces network payload by avoiding duplicate serialization)**

When a Client Component needs both the original and a derived list, consider sending just the original. Creating a second array adds data to the RSC payload even when some nested references are shared.

**Incorrect (sends two arrays):**

```tsx
<ClientList usernames={usernames} usernamesOrdered={[...usernames].sort()} />
```

**Correct (sends one array):**

```tsx
<ClientList usernames={usernames} />
```

Derive the other order in the Client Component when the cost is small.

```tsx
"use client";

export function ClientList({ usernames }: { usernames: string[] }) {
  const sorted = [...usernames].sort();
  return <List original={usernames} sorted={sorted} />;
}
```

**Operations breaking deduplication (create new references):**

- Arrays: `.toSorted()`, `.filter()`, `.map()`, `.slice()`, `[...arr]`
- Objects: `{...obj}`, `Object.assign({}, obj)`, `structuredClone()`, `JSON.parse(JSON.stringify())`

**Exception:** Pass derived data when transformation is expensive or client doesn't need original.
