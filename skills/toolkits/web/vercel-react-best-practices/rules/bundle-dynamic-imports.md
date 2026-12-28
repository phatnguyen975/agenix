---
title: Dynamic Imports for Heavy Components
impact: CRITICAL
impactDescription: can reduce initial JavaScript
tags: bundle, dynamic-import, code-splitting, next-dynamic
---

## Dynamic Imports for Heavy Components

Use `next/dynamic` to lazy-load large components not needed on initial render.

**Incorrect (editor imported eagerly):**

```tsx
import { MonacoEditor } from "./monaco-editor";

function CodePanel({ code, open }: { code: string; open: boolean }) {
  return open ? <MonacoEditor value={code} /> : null;
}
```

**Correct (Monaco loads on demand):**

```tsx
"use client";

import dynamic from "next/dynamic";

const MonacoEditor = dynamic(
  () => import("./monaco-editor").then((m) => m.MonacoEditor),
  { ssr: false }, // Only for browser-only components
);

function CodePanel({ code, open }: { code: string; open: boolean }) {
  return open ? <MonacoEditor value={code} /> : null;
}
```
