# Token Architecture

Three-layer token system for scalable, themeable design systems.

## Layer Overview

```
┌─────────────────────────────────────────┐
│  Component Tokens                       │  Per-component overrides
│  --button-bg, --card-padding            │
├─────────────────────────────────────────┤
│  Semantic Tokens                        │  Purpose-based aliases
│  --color-primary, --spacing-section     │
├─────────────────────────────────────────┤
│  Primitive Tokens                       │  Raw design values
│  --color-blue-600, --space-4            │
└─────────────────────────────────────────┘
```

## Why Three Layers?

| Layer     | Purpose                     | When to Change         |
| --------- | --------------------------- | ---------------------- |
| Primitive | Base values (colors, sizes) | When the scale changes |
| Semantic  | Meaning assignment          | Theme switching        |
| Component | Component customization     | Per-component needs    |

## Layer 1: Primitive Tokens

Define the raw palette, dimensions, type and motion scales once. Use the [primitive examples](primitive-tokens.md) for a larger set. The following CSS is a small, self-contained example.

```css
:root {
  --color-gray-50: #f9fafb;
  --color-gray-900: #111827;
  --color-blue-600: #2563eb;
  --color-blue-700: #1d4ed8;
  --space-4: 1rem;
}
```

## Layer 2: Semantic Tokens

Assign [roles](semantic-tokens.md) to values. Pair surfaces and foregrounds so each theme can preserve contrast.

```css
:root {
  --color-background: var(--color-gray-50);
  --color-foreground: var(--color-gray-900);
  --color-primary: var(--color-blue-600);
  --color-primary-hover: var(--color-blue-700);
  --spacing-component: var(--space-4);
}
```

## Layer 3: Component Tokens

Use [component aliases](component-tokens.md) for parts that may vary independently. A scale step can be used directly where it has no shared semantic role.

```css
:root {
  --button-bg: var(--color-primary);
  --button-hover-bg: var(--color-primary-hover);
  --card-padding: var(--spacing-component);
  --card-fg: var(--color-foreground);
}
```

## Dark Mode

For a page-wide theme, override roles on the root element.

```css
:root.dark {
  --color-background: var(--color-gray-900);
  --color-foreground: var(--color-gray-50);
}
```

For a nested theme, redeclare dependent aliases at the theme boundary or define them on the consuming element. A child inherits the [computed value](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties) of an ancestor's alias. Changing only its dependency on the child can leave the inherited alias unchanged.

## Naming Convention

```
--{category}-{item}-{variant}-{state}

Examples:
--color-primary           # category-item
--color-primary-hover     # category-item-state
--button-hover-bg         # component-state-property
--spacing-section-sm      # category-semantic-variant
```

## Categories

| Category  | Examples                               |
| --------- | -------------------------------------- |
| color     | primary, secondary, muted, destructive |
| space     | 1, 2, 4, 8, section, component         |
| font-size | xs, sm, base, lg, xl                   |
| radius    | sm, default, lg, full                  |
| shadow    | sm, default, lg                        |
| duration  | fast, normal, slow                     |

## File Organization

Keep related definitions together by layer. Choose one editable source and derive other representations from it. Keep generated output separate from hand-authored overrides.

## Migration from Flat Tokens

Before (flat):

```css
:root {
  --button-primary-bg: #2563eb;
  --button-secondary-bg: #f3f4f6;
}
```

After (three-layer):

```css
:root {
  /* Primitive */
  --color-blue-600: #2563eb;
  --color-gray-100: #f3f4f6;

  /* Semantic */
  --color-primary: var(--color-blue-600);
  --color-secondary: var(--color-gray-100);

  /* Component */
  --button-bg: var(--color-primary);
  --button-secondary-bg: var(--color-secondary);
}
```

Inventory consumers before renaming a public token. Migrate usages together or preserve the old name as an alias until all consumers move. Verify both themes before removing the alias.

## JSON Format

The [starter](../templates/design-tokens-starter.json) uses a small CSS-oriented format inspired by [DTCG](https://www.designtokens.org/tr/2025.10/format/). It accepts CSS strings and numbers and implements a subset of the syntax. Use a compatible converter for structured color, dimension and composite objects.

- A leaf has a `$value` string or finite number. `$type` is descriptive metadata. Use a whole-value reference such as `{semantic.color.primary}` to point to a leaf. Keep references acyclic.
- Use letters, digits, underscores and hyphens for keys. Avoid `__proto__`. Paths join with hyphens and preserve case. Check for name collisions after flattening.
- The generator emits only `primitive`, `semantic` and `component` groups. It prefixes primitive names with `--primitive-`. Other top-level groups can supply reference values. For example, `primitive.spacing.4` becomes `--primitive-spacing-4`, while `component.button.hover-bg` becomes `--button-hover-bg`.
- `dark.semantic` overrides existing semantic paths. The generator resolves aliases to literals and emits changed semantic and component values under `.dark`. Use the same component names in both themes.

The hand-authored examples use shorter primitive names such as `--space-4`. Use the generated names when consuming the starter directly. Do not combine both naming schemes in one stylesheet.
