---
name: ui-styling
description: Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, and canvas-based visual designs. Use when building user interfaces, implementing design systems, creating responsive layouts, adding accessible components (dialogs, dropdowns, forms, tables), customizing themes and colors, implementing dark mode, generating visual designs and posters, or establishing consistent styling patterns across applications.
license: Apache-2.0
metadata:
  author: nextlevelbuilder
---

# UI Styling

Use the project's design tokens, component library, and build tools. Choose the relevant techniques for the work at hand. Canvas guidance also applies to visual composition when no framework is involved.

## When to Use This Skill

- Building React interfaces in projects using Next.js, Vite, or similar tooling
- Implementing accessible components (dialogs, forms, tables, navigation)
- Styling with utility-first CSS approach
- Creating responsive, mobile-first layouts
- Implementing dark mode and theme customization
- Building design systems with consistent tokens
- Generating visual designs, posters, or brand materials
- Rapid prototyping with immediate visual feedback
- Adding complex UI patterns (data tables, charts, command palettes)

## Core Stack

### Component Layer: shadcn/ui

- Editable components using Radix UI or Base UI primitives, depending on the project
- Copy-paste distribution model (components live in your codebase)
- TypeScript and JavaScript support
- Composable primitives for complex UIs
- CLI-based installation and management

### Styling Layer: Tailwind CSS

- Utility-first CSS framework
- Static CSS generation at build time
- Mobile-first responsive design
- Consistent design tokens (colors, spacing, typography)
- Source scanning for complete class names

### Visual Design Layer: Canvas

- Visual hierarchy through scale, contrast, alignment, and space
- Consistent typography and color across a composition or series
- Poster and editorial layouts when requested

## Quick Start

### shadcn/ui Setup

Check the project's Tailwind version, component aliases, and primitive library first. These examples use npm and Radix-based components. Use the project's package manager and compatible CLI version. Run `init` only for a new setup.

```bash
npx shadcn@latest init
```

Review generated files and dependencies. Add only the components you need.

```bash
npx shadcn@latest add button card
```

Adapt the example imports to the project's configured aliases.

```tsx
import { Button } from "@/components/ui/button";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";

export function Dashboard() {
  return (
    <div className="container mx-auto p-6 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
      <Card className="transition-shadow hover:shadow-lg">
        <CardHeader>
          <CardTitle className="text-2xl font-bold">Analytics</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <p className="text-muted-foreground">View your metrics</p>
          <Button variant="default" className="w-full">
            View Details
          </Button>
        </CardContent>
      </Card>
    </div>
  );
}
```

### Tailwind CSS v4 with Vite

Add the Tailwind plugin alongside existing Vite plugins and import Tailwind in the application stylesheet.

```bash
npm install -D tailwindcss @tailwindcss/vite
```

```javascript
// vite.config.ts
import tailwindcss from "@tailwindcss/vite";
export default { plugins: [tailwindcss()] };
```

```css
/* src/index.css */
@import "tailwindcss";
```

## Reference Guide

- [shadcn/ui components](references/shadcn-components.md) covers inputs, navigation, overlays, feedback, and data display.
- [Theming](references/shadcn-theming.md) covers semantic colors, light and dark modes, and component variants.
- [Accessibility](references/shadcn-accessibility.md) covers keyboard interaction, focus, labels, validation, and announcements.
- [Tailwind utilities](references/tailwind-utilities.md) lists layout, spacing, typography, color, and sizing classes.
- [Responsive design](references/tailwind-responsive.md) covers mobile-first layouts, viewport breakpoints, and container queries.
- [Tailwind customization](references/tailwind-customization.md) covers theme variables, utilities, variants, plugins, and legacy configuration.
- [Canvas design](references/canvas-design-system.md) covers hierarchy, spacing, composition, and visual assets.

## Utility Scripts

Both helpers use Python 3.10+ and the standard library. Only development checks need [Python packages](scripts/requirements.txt). Run them from the target project root. In these shell examples, set `UI_STYLING` to the absolute path of this skill's directory.

### [Component Installer](scripts/shadcn_add.py)

The installer requires `components.json`, Node.js, and `npx`. Check the command with `--dry-run` before removing that flag. The helper strips a leading caret or tilde from the declared version. Its fallback is `2.3.0`. Use the project's CLI directly if versions or aliases differ. Review existing files before using `--overwrite`.

```bash
python "$UI_STYLING/scripts/shadcn_add.py" --list
python "$UI_STYLING/scripts/shadcn_add.py" button card dialog --dry-run
```

### [Tailwind Configuration Generator](scripts/tailwind_config_gen.py)

Prefer CSS theme variables for new v4 projects. For projects using a configuration file, preview the generated TypeScript or add `--js` for CommonJS. Remove `--validate-only` to write the file. Check the content paths and plugin compatibility before use.

```bash
python "$UI_STYLING/scripts/tailwind_config_gen.py" --colors brand:blue --fonts display:Inter --validate-only
```

Tailwind v4 requires an explicit `@config` after the stylesheet imports. Resolve the path relative to that stylesheet. This example assumes both files share a directory.

```css
@import "tailwindcss";
@config "./tailwind.config.ts";
```

For standard config names, the generator checks sibling `.js`, `.cjs`, `.mjs`, `.ts`, `.cts`, and `.mts` files. Use `--force` only after reviewing conflicts. It can replace the target and leaves other files in place.

## Best Practices

1. Compose small components and extract repeated styles into shared variants.
2. Start with the narrow layout and add breakpoints where content needs them.
3. Pair semantic surface and foreground tokens. Verify contrast and focus in each theme.
4. Map dynamic choices to complete class names so Tailwind can detect them.
5. Test keyboard navigation, validation, and responsive behavior with realistic content.

## Common Patterns

### Form Validation

This example assumes the project already has the shadcn/ui `Form` helpers, React Hook Form, Zod, and the Zod resolver. Use a client component where required.

```tsx
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import * as z from "zod";
import {
  Form,
  FormField,
  FormItem,
  FormLabel,
  FormControl,
  FormMessage,
} from "@/components/ui/form";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";

const schema = z.object({
  email: z.string().email(),
});

export function EmailForm({
  onSubmit,
}: {
  onSubmit: (data: z.infer<typeof schema>) => void;
}) {
  const form = useForm({
    resolver: zodResolver(schema),
    defaultValues: { email: "" },
  });

  return (
    <Form {...form}>
      <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-6">
        <FormField
          control={form.control}
          name="email"
          render={({ field }) => (
            <FormItem>
              <FormLabel>Email</FormLabel>
              <FormControl>
                <Input autoComplete="email" type="email" {...field} />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
        <Button type="submit" className="w-full">
          Continue
        </Button>
      </form>
    </Form>
  );
}
```

### Responsive Layout with Dark Mode

```tsx
<div className="min-h-screen bg-white dark:bg-gray-900">
  <div className="container mx-auto px-4 py-8">
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <Card className="bg-white dark:bg-gray-800 border-gray-200 dark:border-gray-700">
        <CardContent className="p-6">
          <h3 className="text-xl font-semibold text-gray-900 dark:text-white">
            Content
          </h3>
        </CardContent>
      </Card>
    </div>
  </div>
</div>
```

## Resources

- [shadcn/ui documentation](https://ui.shadcn.com/docs)
- [Tailwind CSS documentation](https://tailwindcss.com/docs)
- [Radix Primitives](https://www.radix-ui.com/primitives/docs/overview/introduction)
