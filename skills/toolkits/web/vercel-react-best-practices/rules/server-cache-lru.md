---
title: Cross-Request LRU Caching
impact: HIGH
impactDescription: caches across requests
tags: server, cache, lru, cross-request
---

## Cross-Request LRU Caching

Use a bounded LRU cache for reusable public data when some staleness is acceptable. Include all inputs that affect the result in the key. Keep request-specific data out of shared caches.

**Implementation:**

```typescript
import { LRUCache } from "lru-cache";

const cache = new LRUCache<string, Product>({
  max: 1000,
  ttl: 5 * 60 * 1000, // 5 minutes
});

export async function getPublicProduct(id: string) {
  const cached = cache.get(id);
  if (cached) return cached;

  const product = await fetchPublicProduct(id);
  if (product) cache.set(id, product);
  return product;
}
```

Hits depend on the same warm instance serving both requests before expiry or eviction. Invalidate entries when the underlying data changes. Use a shared cache if multiple instances need the same entries.

Reference: [https://github.com/isaacs/node-lru-cache](https://github.com/isaacs/node-lru-cache)
