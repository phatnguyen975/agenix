---
title: Animate SVG Wrapper Instead of SVG Element
impact: LOW
impactDescription: can reduce repainting
tags: rendering, svg, css, animation, performance
---

## Animate SVG Wrapper Instead of SVG Element

If profiling shows costly repaints while animating an SVG, try moving the transform to a tightly sized wrapper.

**Before (animating the SVG):**

```tsx
function LoadingSpinner() {
  return (
    <svg className="animate-spin" width="24" height="24" viewBox="0 0 24 24">
      <circle
        cx="12"
        cy="12"
        r="10"
        fill="none"
        stroke="currentColor"
        strokeDasharray="46 17"
      />
    </svg>
  );
}
```

**Alternative (animating the wrapper):**

```tsx
function LoadingSpinner() {
  return (
    <div className="inline-block animate-spin">
      <svg width="24" height="24" viewBox="0 0 24 24">
        <circle
          cx="12"
          cy="12"
          r="10"
          fill="none"
          stroke="currentColor"
          strokeDasharray="46 17"
        />
      </svg>
    </div>
  );
}
```

Check the target browsers. GPU acceleration depends on the browser and page composition.
