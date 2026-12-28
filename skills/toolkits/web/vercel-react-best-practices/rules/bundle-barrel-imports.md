---
title: Avoid Barrel File Imports
impact: CRITICAL
impactDescription: can reduce module loading and build work
tags: bundle, imports, tree-shaking, barrel-files, performance
---

## Avoid Barrel File Imports

A barrel re-exports modules from a single entry point. Large barrels can slow builds or cold starts when the toolchain has to process many unused exports. Check the module graph before changing imports.

**Barrel import (cost depends on the toolchain):**

```tsx
import { Button, TextField } from "@mui/material";
```

Next.js already optimizes several packages, including `lucide-react` and `@mui/material`. Check the [optimizePackageImports documentation](https://nextjs.org/docs/app/api-reference/config/next-config-js/optimizePackageImports) for the installed version before considering experimental configuration.

**Direct imports (when public subpaths are supported):**

```tsx
import Button from "@mui/material/Button";
import TextField from "@mui/material/TextField";
// Loads only what you use
```

Use documented package exports with type declarations. Private paths can break across releases.

Reference: [How we optimized package imports in Next.js](https://vercel.com/blog/how-we-optimized-package-imports-in-next-js)
