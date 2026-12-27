# Tailwind Integration

Use this mapping only when the project uses Tailwind. Keep the project's stylesheet and theme selector authoritative. The examples assume the [starter](../templates/design-tokens-starter.json) has been compiled to CSS and loaded. Its color variables hold complete CSS colors.

## Tailwind CSS v4

Use [inline theme variables](https://tailwindcss.com/docs/theme#referencing-other-variables) for aliases. Pick distinct utility names so a property never references itself. Add the theme block to the existing Tailwind entry point.

```css
@import "tailwindcss";

@theme inline {
  --color-action: var(--color-primary);
  --color-action-hover: var(--color-primary-hover);
  --color-on-action: var(--color-primary-foreground);
  --color-focus: var(--color-ring);
  --spacing-section-gap: var(--spacing-section);
}
```

## Tailwind CSS v3

Merge the following into the existing [theme extension](https://v3.tailwindcss.com/docs/customizing-colors). Keep content discovery and plugins intact.

```js
const extend = {
  colors: {
    action: "var(--color-primary)",
    "action-hover": "var(--color-primary-hover)",
    "on-action": "var(--color-primary-foreground)",
    focus: "var(--color-ring)",
  },
  spacing: {
    "section-gap": "var(--spacing-section)",
  },
};
```

For a direct mapping instead, the generator's `--format tailwind` option emits a CommonJS object with a `colors` property. Its keys mirror the semantic roles, so use `bg-primary` instead of `bg-action`. Keep the generated CSS available at runtime.

## Component Classes

With either manual mapping, use a native button and keep the focus indicator visible. Use the hover role for the enabled state.

```html
<button
  type="button"
  class="inline-flex min-h-10 items-center justify-center rounded-md px-4 py-2
         bg-action text-on-action enabled:hover:bg-action-hover
         focus-visible:outline focus-visible:outline-2
         focus-visible:outline-offset-2 focus-visible:outline-focus"
>
  Save changes
</button>
```

## Theme and Component Library Checks

- Switch the existing theme selector and inspect computed styles in both themes. With the starter, `.dark` supplies the overrides.
- For shadcn/ui or another component library, inspect how the installed version consumes each role. Map foreground and background pairs together. Only wrap a variable in `hsl()` if it contains HSL channels.
- Check the built utilities, including spacing and interaction states. Test opacity modifiers with the actual color representation and verify contrast after compositing.
