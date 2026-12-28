---
title: Use Set/Map for Repeated Lookups
impact: LOW-MEDIUM
impactDescription: avoids repeated linear scans
tags: javascript, set, map, data-structures, performance
---

## Use Set/Map for Repeated Lookups

Convert arrays to Set/Map for repeated membership checks.

**Incorrect (O(n) per check):**

```typescript
const allowedIds = ["a", "b", "c"];
items.filter((item) => allowedIds.includes(item.id));
```

**Correct (typically constant time per check after setup):**

```typescript
const allowedIds = new Set(["a", "b", "c"]);
items.filter((item) => allowedIds.has(item.id));
```
