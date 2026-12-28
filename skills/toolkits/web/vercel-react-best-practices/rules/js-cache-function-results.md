---
title: Cache Repeated Function Calls
impact: MEDIUM
impactDescription: avoid redundant computation
tags: javascript, cache, memoization, performance
---

## Cache Repeated Function Calls

Cache expensive pure computations within the current operation when many inputs repeat. Avoid mutating shared state during render.

**Incorrect (redundant computation):**

```tsx
function ProjectList({ projects }: { projects: Project[] }) {
  return (
    <div>
      {projects.map((project) => {
        // Repeated names trigger the same computation
        const slug = slugify(project.name);

        return <ProjectCard key={project.id} slug={slug} />;
      })}
    </div>
  );
}
```

**Correct (cached results):**

```tsx
function ProjectList({ projects }: { projects: Project[] }) {
  const slugs = new Map<string, string>();
  return (
    <div>
      {projects.map((project) => {
        // Computed only once per unique project name
        const slug = slugs.get(project.name) ?? slugify(project.name);
        slugs.set(project.name, slug);

        return <ProjectCard key={project.id} slug={slug} />;
      })}
    </div>
  );
}
```

This cache lasts for one render. Include every input that affects the result in the cache key.

Reference: [How we made the Vercel Dashboard twice as fast](https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast)
