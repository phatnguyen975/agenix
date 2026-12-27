# States and Variants

Use the [semantic tokens](semantic-tokens.md) and [primitive scales](primitive-tokens.md) for these CSS examples.

## Interactive States

| State    | Trigger                  | Feedback                              |
| -------- | ------------------------ | ------------------------------------- |
| Default  | Ready for use            | Base appearance                       |
| Hover    | Pointer over the control | Hover treatment                       |
| Focus    | Focus enters the control | Visible keyboard indicator            |
| Active   | Activation in progress   | Press feedback                        |
| Disabled | Action unavailable       | Muted treatment and disabled behavior |
| Pending  | Work in progress         | Progress indicator and status         |

### Combined States

Specify combinations per property. A disabled action should not appear actionable on hover. A focused invalid field needs both a focus indicator and an error message. Keep persistent selection separate from the transient `:active` state. Use `aria-pressed` for a toggle button that stays pressed.

### State Transitions

```css
/* Standard transition for interactive elements */
.interactive {
  transition-property: color, background-color, border-color, box-shadow;
  transition-duration: var(--duration-fast);
  transition-timing-function: ease-in-out;
}

@media (prefers-reduced-motion: reduce) {
  .interactive {
    transition: none;
  }
}
```

| Transition    | Duration | Easing      |
| ------------- | -------- | ----------- |
| Color changes | 150ms    | ease-in-out |
| Background    | 150ms    | ease-in-out |
| Transform     | 200ms    | ease-out    |
| Opacity       | 150ms    | ease        |
| Shadow        | 200ms    | ease-out    |

## Focus States

### Focus Ring

```css
.focusable:focus-visible {
  outline: var(--ring-width) solid var(--ring-color);
  outline-offset: var(--ring-offset);
}
```

Test the outline against adjacent surfaces and in forced colors. Check that sticky content and clipping do not hide focus.

### Focus Within

```css
/* Container focus when child is focused */
.container:focus-within {
  border-color: var(--color-ring);
}
```

## Disabled States

Use native `disabled` where supported. To keep an unavailable control discoverable in the tab order, `aria-disabled="true"` can expose its state. [Suppress activation](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-disabled) in code for all input methods. CSS alone cannot block keyboard activation.

```css
button:disabled,
button[aria-disabled="true"] {
  background: var(--color-muted);
  color: var(--color-muted-foreground);
  cursor: not-allowed;
}
```

## Pending States

### Spinner Placement

| Component | Spinner Position       |
| --------- | ---------------------- |
| Button    | Replace icon or center |
| Input     | Trailing position      |
| Card      | Center overlay         |
| Page      | Center of viewport     |

### Progress Feedback

Keep an accessible label, prevent duplicate requests and retain a predictable focus position. If a region is updating, clear `aria-busy` when complete. Place the status message outside the busy region so that feedback can be announced immediately.

## Error States

```css
[aria-invalid="true"] {
  border-color: var(--color-error);
}

.error-message {
  color: var(--color-error);
}
```

Identify the field and explain recovery in text. Associate the message with the field. Preserve the focus outline, update the error as validation changes and remove the invalid state after correction.

## Variant Patterns

### Color Variants

```css
/* Pattern for color variants */
.component {
  --component-bg: var(--color-primary);
  --component-fg: var(--color-primary-foreground);
  background: var(--component-bg);
  color: var(--component-fg);
}

.component.secondary {
  --component-bg: var(--color-secondary);
  --component-fg: var(--color-secondary-foreground);
}

.component.destructive {
  --component-bg: var(--color-destructive);
  --component-fg: var(--color-destructive-foreground);
}
```

### Size Variants

```css
/* Pattern for size variants */
.component {
  --component-height: 40px;
  --component-padding: var(--space-4);
  --component-font: var(--font-size-sm);
  min-block-size: var(--component-height);
  padding-inline: var(--component-padding);
  font-size: var(--component-font);
}

.component.sm {
  --component-height: 32px;
  --component-padding: var(--space-3);
  --component-font: var(--font-size-xs);
}

.component.lg {
  --component-height: 48px;
  --component-padding: var(--space-6);
  --component-font: var(--font-size-base);
}
```

## Accessibility Requirements

### Color Contrast

Check [WCAG 2.2 text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) for each applicable state and theme.

| Level AA check                                                             | Minimum ratio |
| -------------------------------------------------------------------------- | ------------- |
| Normal text                                                                | 4.5:1         |
| Large text (at least `18pt` or `14pt` bold)                                | 3:1           |
| Visual cues needed to identify controls and states against adjacent colors | 3:1           |

Inactive controls are exempt from these contrast minima. Keep them legible where practical. Pair color with text, shape or another cue.

### State Examples

```html
<button type="submit" disabled>Submit</button>

<!-- Pending state with a separate status region -->
<section aria-label="Results" aria-busy="true"></section>
<p role="status">Updating results...</p>

<label for="email">Email address</label>
<input
  id="email"
  type="email"
  aria-invalid="true"
  aria-describedby="error-msg"
/>
<span id="error-msg" class="error-message"
  >Enter an address like name@example.com.</span
>
```
