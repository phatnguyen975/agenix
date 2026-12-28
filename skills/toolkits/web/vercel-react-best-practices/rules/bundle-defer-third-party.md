---
title: Defer Non-Critical Third-Party Libraries
impact: MEDIUM
impactDescription: loads after hydration
tags: bundle, third-party, analytics, defer
---

## Defer Non-Critical Third-Party Libraries

Defer nonessential libraries if missing early events is acceptable. In Next.js, `ssr: false` skips prerendering. Gate rendering on an Effect to wait for hydration.

**Eager (included on the initial route):**

```tsx
import { Analytics } from "@vercel/analytics/react";

export default function RootLayout({ children }) {
  return (
    <html>
      <body>
        {children}
        <Analytics />
      </body>
    </html>
  );
}
```

**Correct (loads after hydration):**

```tsx
"use client";

import { useEffect, useState } from "react";
import dynamic from "next/dynamic";

const Analytics = dynamic(
  () => import("@vercel/analytics/react").then((m) => m.Analytics),
  { ssr: false },
);

export function DeferredAnalytics() {
  const [ready, setReady] = useState(false);
  useEffect(() => setReady(true), []);
  return ready ? <Analytics /> : null;
}
```

Render `<DeferredAnalytics />` in place of `<Analytics />` in the layout. See [Next.js lazy loading](https://nextjs.org/docs/app/guides/lazy-loading).
