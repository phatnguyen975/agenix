---
title: Prevent Waterfall Chains in API Routes
impact: CRITICAL
impactDescription: reduces latency by running independent operations concurrently
tags: api-routes, server-actions, waterfalls, parallelization
---

## Prevent Waterfall Chains in API Routes

In API routes and Server Actions, start independent operations immediately, even if you don't await them yet.

**Incorrect (config waits for auth, data waits for both):**

```typescript
export async function GET(request: Request) {
  const session = await auth();
  if (!session?.user?.id) return new Response(null, { status: 401 });
  const config = await fetchConfig();
  const data = await fetchData(session.user.id);
  return Response.json({ data, config });
}
```

**Correct (auth and config start immediately):**

```typescript
export async function GET(request: Request) {
  const resultPromise = auth().then(async (session) => {
    if (!session?.user?.id) return null;
    return { data: await fetchData(session.user.id) };
  });
  const [config, result] = await Promise.all([fetchConfig(), resultPromise]);
  if (!result) return new Response(null, { status: 401 });
  const { data } = result;
  return Response.json({ data, config });
}
```

Only start configuration work before authorization if it is public and independent of the session.
