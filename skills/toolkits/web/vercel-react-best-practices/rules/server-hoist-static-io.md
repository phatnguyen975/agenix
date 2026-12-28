---
title: Hoist Static I/O to Module Level
impact: HIGH
impactDescription: avoids repeated file/network I/O per request
tags: server, io, performance, next.js, route-handlers, og-image
---

## Hoist Static I/O to Module Level

**Impact: HIGH (avoids repeated file/network I/O per request)**

Reuse immutable assets within a warm server instance when startup cost and memory use are acceptable. The examples assume the Next.js Node.js runtime and a font included in the deployment.

**Incorrect (reads font file on every request):**

```tsx
// app/api/og/route.tsx
import { ImageResponse } from "next/og";
import { readFile } from "node:fs/promises";
import { join } from "node:path";

export async function GET(request: Request) {
  const fontData = await readFile(
    join(process.cwd(), "public/fonts/Inter.ttf"),
  );

  return new ImageResponse(
    <div style={{ fontFamily: "Inter" }}>Hello World</div>,
    { fonts: [{ name: "Inter", data: fontData }] },
  );
}
```

**Correct (synchronous fs at module level):**

```tsx
// app/api/og/route.tsx
import { ImageResponse } from "next/og";
import { readFileSync } from "fs";
import { join } from "path";

// Synchronous read at module level - blocks only during module init
const fontData = readFileSync(join(process.cwd(), "public/fonts/Inter.ttf"));

export async function GET(request: Request) {
  return new ImageResponse(
    <div style={{ fontFamily: "Inter" }}>Hello World</div>,
    { fonts: [{ name: "Inter", data: fontData }] },
  );
}
```

**Incorrect (reads config on every call):**

```typescript
import fs from "node:fs/promises";

export async function processRequest(data: Data) {
  const config = JSON.parse(await fs.readFile("./config.json", "utf-8"));
  const template = await fs.readFile("./template.html", "utf-8");

  return render(template, data, config);
}
```

**Correct (hoists config and template to module level):**

```typescript
import fs from "node:fs/promises";

// Use top-level await only in modules that support it.
const [config, template] = await Promise.all([
  fs.readFile("./config.json", "utf-8").then(JSON.parse),
  fs.readFile("./template.html", "utf-8"),
]);

export async function processRequest(data: Data) {
  return render(template, data, config);
}
```

When to use this pattern:

- Loading fonts for OG image generation
- Loading static logos, icons, or watermarks
- Reading configuration files that don't change at runtime
- Loading email templates or other static templates
- Any static asset that's the same across all requests

When not to use this pattern:

- Assets that vary per request or user
- Files that may change during runtime (use caching with TTL instead)
- Large files that would consume too much memory if kept loaded
- Sensitive data that shouldn't persist in memory

Each instance initializes its own copy. A failed read can prevent startup. Load optional assets lazily and handle retries.
