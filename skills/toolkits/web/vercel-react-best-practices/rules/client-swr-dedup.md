---
title: Use SWR for Automatic Deduplication
impact: MEDIUM-HIGH
impactDescription: automatic deduplication
tags: client, swr, deduplication, data-fetching
---

## Use SWR for Automatic Deduplication

SWR enables request deduplication, caching, and revalidation across components sharing the same cache provider and key. Include all inputs that affect the response in the key.

**Incorrect (no deduplication, each instance fetches):**

```tsx
function UserList() {
  const [users, setUsers] = useState([]);
  useEffect(() => {
    fetch("/api/users")
      .then((r) => r.json())
      .then(setUsers);
  }, []);
  return <List users={users} />;
}
```

**Correct (multiple instances share one request):**

```tsx
import useSWR from "swr";

function UserList() {
  const { data: users } = useSWR("/api/users", fetcher);
  return <List users={users ?? []} />;
}
```

**For [immutable data](https://swr.vercel.app/docs/revalidation#disable-automatic-revalidations):**

```tsx
import useSWRImmutable from "swr/immutable";

function StaticContent() {
  const { data } = useSWRImmutable("/api/config", fetcher);
  return data ? <Content config={data} /> : null;
}
```

**For [mutations](https://swr.vercel.app/docs/mutation):**

```tsx
import useSWRMutation from "swr/mutation";

function UpdateButton() {
  const { trigger } = useSWRMutation("/api/user", updateUser);
  return <button onClick={() => trigger()}>Update</button>;
}
```

Reference: [https://swr.vercel.app](https://swr.vercel.app)
