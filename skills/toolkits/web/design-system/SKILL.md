---
name: design-system
description: Define, extend, or review web design tokens, themes, and component specifications. Use for semantic color roles, spacing and typography scales, CSS custom properties, component variants and states, or design-to-code handoff.
license: MIT
metadata:
  author: nextlevelbuilder
---

# Design System

Translate an approved visual direction into reusable tokens and observable component behavior. Start with the existing system, supported themes, usage contexts and accessibility targets. Identify the source of truth and the affected consumers before changing shared values.

## When to Use

- **Create** a small foundation for the components in scope. Choose scales, name semantic roles and demonstrate representative states.
- **Extend** an existing system. Reuse a role when its purpose matches. Introduce a new role when two uses need to evolve independently, even if their values match today.
- **Review** a design or implementation. Trace each discrepancy to the token, component or usage responsible. Report impact and a proposed correction. Keep review-only work read-only.

## Token Architecture

Use [three layers](references/token-architecture.md) where they clarify ownership. A component can consume a semantic role directly until it needs its own customization.

| Layer                                       | Decision                                         | Example           |
| ------------------------------------------- | ------------------------------------------------ | ----------------- |
| [Primitive](references/primitive-tokens.md) | Which raw values and scales are available?       | Blue 600          |
| [Semantic](references/semantic-tokens.md)   | What purpose does the value serve in each theme? | Primary action    |
| [Component](references/component-tokens.md) | Which part or state needs a stable override?     | Button background |

```css
:root {
  --color-blue-600: #2563eb;
  --color-primary: var(--color-blue-600);
  --button-bg: var(--color-primary);
}
```

Document each role, its intended pairings and any theme overrides. Define typography by role, size, weight and line height. Use a consistent spacing scale and check how it behaves with long labels, zoom and narrow layouts. Preserve established naming and units when adapting the examples.

## Component Specifications

For each affected component, define purpose, anatomy, variants, sizing, interaction, keyboard behavior, accessible name and responsive limits. Distinguish a variant chosen by the caller from a state reached during use. Specify which states can coexist.

Example for a primary action using the [starter tokens](templates/design-tokens-starter.json):

| State          | Visual treatment                                              | Behavior to verify                                    |
| -------------- | ------------------------------------------------------------- | ----------------------------------------------------- |
| Default        | `--button-bg` with `--button-fg`                              | The label describes the action.                       |
| Hover          | `--button-hover-bg`                                           | The action remains discoverable without hover.        |
| Pressed        | `--button-active-bg`                                          | Press feedback ends on release or cancellation.       |
| Keyboard focus | Visible outline using `--color-ring` on a contrasting surface | Focus remains visible during hover and activation.    |
| Disabled       | Muted treatment                                               | Activation is blocked.                                |
| Pending        | Stable label and progress feedback                            | Block duplicate submissions and announce the outcome. |

See [component specifications](references/component-specs.md) for examples and [states and variants](references/states-and-variants.md) for implementation details. Consult [Tailwind integration](references/tailwind-integration.md) only for projects using Tailwind.

## Optional Tools

Use existing project tooling when it owns the token format. The bundled tools run independently. Resolve script and starter paths from this skill's directory. Pass explicit paths for project inputs and outputs. The commands below assume the skill directory as the working directory.

### Generate and Embed CSS

With Node.js 20 or later, preview the starter without writing files:

```sh
node scripts/generate-tokens.cjs --config templates/design-tokens-starter.json
```

- Use trusted input. The [generator](scripts/generate-tokens.cjs) accepts the [local JSON format](references/token-architecture.md#json-format). Use `--output "<output.css>"` only for an intended generated file. It replaces existing output. Use `--format tailwind` for a Tailwind v3 color mapping.
- The [embedding helper](scripts/embed-tokens.cjs) prints a trusted stylesheet unchanged. Add `--style` to wrap it in a style element. Check relative asset URLs and the page's inline style policy before embedding.

### Review Token Usage

Replace the placeholders with the paths in scope.

```sh
node scripts/validate-tokens.cjs --dir "<source-directory>"
python scripts/html-token-validator.py "<html-file-or-directory>"
```

- The [source scanner](scripts/validate-tokens.cjs) looks for hex, RGB and HSL colors and common `px` and `rem` lengths in CSS, SCSS, JS, TS, JSX, TSX, Vue and Svelte files. It skips zero lengths, `1px`, stylesheets named `tokens.css` or ending in `-tokens.css` or `.tokens.css` and common build directories. Repeat `--ignore <directory-name>` to exclude additional directories.
- The [HTML scanner](scripts/html-token-validator.py) requires Python 3.12 or later. It checks inline styles and style blocks for literal colors and font families. It accepts UTF-8 files or directories containing `.html` files.
- Both scanners are read-only heuristics. They ignore common CSS comments, URLs and token fallbacks. They can miss complex expressions and flag intentional literals. Review matches against the token source. Exit codes are `0` for no matches, `1` for findings and `2` for input or usage errors.

## Verification and Handoff

1. Trace aliases to concrete values in each theme. Check for missing references, cycles and collisions after name conversion.
2. Verify representative states in the rendered interface. Check foreground and background pairs, focus visibility, keyboard interaction, reduced motion and layout at supported sizes. Record untested states explicitly.
3. Return the selected roles, state behavior, affected consumers, migration needs and evidence in the caller's format. Keep one authoritative definition and regenerate derived outputs from it.
