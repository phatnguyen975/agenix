---
name: accessibility
description: Audit and improve web accessibility following WCAG 2.2 guidelines. Use when asked to "improve accessibility", "a11y audit", "WCAG compliance", "screen reader support", "keyboard navigation", or "make accessible".
license: MIT
metadata:
  author: web-quality-skills
---

# Accessibility (a11y)

Use this skill to specify accessibility checks, audit a web interface or verify a fix. Start with the user's task and the states they must reach, including errors and recovery.

## Evidence-led audit workflow

1. **Scope the check.** Record the target WCAG version and level, page or component, task, build and supported environments. For design work, turn applicable [criteria](references/WCAG.md) into observable expectations. Mark checks that need a rendered interface as pending.
2. **Inspect the source.** Trace semantics, labels, reading order, event handlers and focus changes. Report definite source defects even when the page cannot run. Leave runtime behavior unverified until observed.
3. **Exercise the interface.** Inspect names, roles, states and relationships in the accessibility tree. Run an available tool such as axe or Lighthouse on the relevant states. Use a snapshot for an open dialog or other state a reload would discard. Trace reported nodes to their source and confirm the impact.
4. **Check manually.** Follow the [testing checklist](#testing-checklist) for the affected task. A clean scan cannot establish conformance or predict what a screen reader announces.
5. **Report and retest.** For each finding, give the criterion and level, location, steps, expected and observed behavior, user impact and suggested fix. When asked to implement, fix the source and repeat the same checks. Distinguish verified results, exceptions with reasons and untested states. Record browser, viewport, tool and assistive technology where used.

## WCAG Principles: POUR

| Principle          | Description                                       |
| ------------------ | ------------------------------------------------- |
| **P**erceivable    | Content can be perceived through different senses |
| **O**perable       | Interface can be operated by all users            |
| **U**nderstandable | Content and interface are understandable          |
| **R**obust         | Content works with assistive technologies         |

## Conformance levels

Level A covers all A criteria. AA includes A and AA. AAA includes all three levels. Use the requested target. If none is specified, label any working assumption.

A scoped audit supports findings about the tested surface. A [conformance claim](https://www.w3.org/TR/WCAG22/#conformance-reqs) requires full pages and complete processes, accessibility-supported technologies and non-interference.

## Perceivable

### Text alternatives (1.1.1)

Give informative images an equivalent text alternative. Describe the action of a linked image, hide purely decorative images from assistive technology and provide the key data behind complex graphics.

```html
<!-- ❌ Missing alt -->
<img src="chart.png" />

<!-- ✅ Descriptive alt -->
<img src="chart.png" alt="Bar chart showing 40% increase in Q3 sales" />

<!-- ✅ Decorative image (empty alt) -->
<img src="decorative-border.png" alt="" />

<!-- ✅ Complex image with longer description -->
<figure>
  <img
    src="infographic.png"
    alt="Quarterly sales in 2024"
    aria-describedby="infographic-desc"
  />
  <figcaption id="infographic-desc">
    Sales rose from 100 units in Q2 to 140 in Q3 and held steady in Q4.
  </figcaption>
</figure>
```

**Icon buttons need accessible names.** If a control has a visible text label, include that text in its accessible name (2.5.3).

```html
<!-- ❌ No accessible name -->
<button>
  <svg width="24" height="24"><!-- menu icon --></svg>
</button>

<!-- ✅ Using aria-label -->
<button aria-label="Open menu">
  <svg width="24" height="24" aria-hidden="true"><!-- menu icon --></svg>
</button>

<!-- ✅ Using visually hidden text -->
<button>
  <svg width="24" height="24" aria-hidden="true"><!-- menu icon --></svg>
  <span class="visually-hidden">Open menu</span>
</button>
```

**Visually hidden class:**

```css
.visually-hidden {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip-path: inset(50%);
  white-space: nowrap;
  border: 0;
}
```

### Color contrast (1.4.3, 1.4.6, 1.4.11)

| Text                                   | AA minimum | AAA enhanced |
| -------------------------------------- | ---------- | ------------ |
| Normal                                 | 4.5:1      | 7:1          |
| Large (at least `18pt` or `14pt` bold) | 3:1        | 4.5:1        |

For typical Latin text, `18pt` equals `24px` and `14pt` is about `18.67px`. Compare the unrounded ratio against the threshold using actual foreground and background colors, including transparency. Check each theme and state. Incidental text, inactive controls and logotypes have exceptions.

At AA, visual cues needed to identify controls, states or meaningful graphics generally need 3:1 against adjacent colors. Check the [non-text contrast exceptions](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) before reporting.

```css
/* ❌ Low contrast (2.85:1) */
.low-contrast {
  color: #999;
  background: #fff;
}

/* ✅ Sufficient contrast (12.63:1) */
.high-contrast {
  color: #333;
  background: #fff;
}
```

**Don't rely on color alone:**

```html
<!-- ❌ Only color indicates error -->
<input class="error-border" />
<style>
  .error-border {
    border-color: red;
  }
</style>

<!-- ✅ Color + icon + text -->
<div class="field-error">
  <label for="contact-email">Email</label>
  <input
    type="email"
    id="contact-email"
    aria-invalid="true"
    aria-describedby="email-error"
  />
  <span id="email-error" class="error-message">
    <svg width="16" height="16" aria-hidden="true"><!-- error icon --></svg>
    Please enter a valid email address
  </span>
</div>
```

### Resize and reflow (1.4.4, 1.4.10, 1.4.12)

- Resize text to 200% and check for clipped text, lost controls or broken functionality.
- Test vertically scrolling pages at `320` CSS pixels wide and horizontally scrolling content at `256` CSS pixels high. Preserve information and functionality without two-dimensional scrolling except where the layout requires it, such as a map or data table.
- Apply user overrides together where the writing system supports them. Test line height of `1.5`, paragraph spacing of `2em`, letter spacing of `0.12em` and word spacing of `0.16em`. Check for overlap and truncation.

### Media alternatives (1.2)

Check caption accuracy, timing, speakers and meaningful sounds. For prerecorded synchronized video, Level A allows audio description or an equivalent media alternative. At AA, provide audio description for important visuals missing from the soundtrack and captions for live synchronized audio. Verify actual playback in the target player.

```html
<!-- Video with captions -->
<video controls>
  <source src="video.mp4" type="video/mp4" />
  <track
    kind="captions"
    src="captions.vtt"
    srclang="en"
    label="English"
    default
  />
</video>

<!-- Audio with transcript -->
<audio controls>
  <source src="podcast.mp3" type="audio/mp3" />
</audio>
<details>
  <summary>Transcript</summary>
  <p>Full transcript text...</p>
</details>
```

## Operable

### Keyboard accessible (2.1)

Test every action by keyboard, including alternatives to pointer gestures. The exception in 2.1.1 concerns functions that intrinsically depend on the path of movement, such as freehand drawing. Prefer native controls. Buttons support `Enter` and `Space`, while links activate with `Enter`.

```html
<!-- ❌ Non-interactive element with click only: not focusable, no keyboard activation -->
<div class="card" onclick="handleAction()">Open</div>

<!-- ✅ Best: use a native button -->
<button type="button" onclick="handleAction()">Open</button>
```

For custom controls, implement the expected [keyboard interaction](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) and verify activation occurs once. Avoid positive `tabindex` values.

**No keyboard traps.** Verify a keyboard exit from every component. If the exit requires unfamiliar keys, provide instructions. A [modal dialog](references/A11Y-PATTERNS.md#modal-focus-trap) keeps the background unavailable while open and offers a keyboard dismissal path.

### Focus visible (2.4.7)

Keep native focus indicators or provide a visible replacement. Check against surrounding colors, including forced colors and every theme. A control's text color may disappear against the page background.

```css
/* Example for a light background. Verify the actual adjacent colors. */
:focus-visible {
  outline: 2px solid #005fcc;
  outline-offset: 2px;
}
```

### Focus not obscured (2.4.11) — new in 2.2

At AA, author-created content must not entirely hide the focused component. At AAA (2.4.12), no part may be hidden. Check the component separately from its focus indicator. For [user-opened overlays](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html), check whether the user can reveal focus without advancing it.

Match scroll offsets to actual sticky bars and verify both directions at different zoom levels.

```css
/* ✅ Account for sticky headers when scrolling to focused elements */
:target {
  scroll-margin-top: 80px;
}

/* ✅ Ensure focused items clear fixed/sticky bars */
:focus {
  scroll-margin-top: 80px;
  scroll-margin-bottom: 60px;
}
```

### Skip links (2.4.1)

Check for a way to bypass repeated blocks. A [skip link](references/A11Y-PATTERNS.md#skip-link) provides direct keyboard access to main content. Verify where the next `Tab` lands after activation.

### Target size (2.5.8) — new in 2.2

At AA, check whether a `24 × 24` CSS pixel square fits inside the pointer target. For undersized targets, center a circle of diameter `24` CSS pixels on each bounding box. For the spacing exception, these circles must avoid other targets and each other's interiors. Also check equivalent controls on the page, inline targets, unmodified browser sizing and essential presentation. See [target size examples](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).

```css
/* ✅ Minimum target size */
button,
[role="button"],
input[type="checkbox"] + label,
input[type="radio"] + label {
  display: inline-flex;
  min-width: 24px;
  min-height: 24px;
}

/* ✅ Comfortable target size (recommended 44×44) */
.touch-target {
  min-width: 44px;
  min-height: 44px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}
```

### Dragging movements (2.5.7) — new in 2.2

Provide a click or tap alternative to dragging, such as [move buttons](references/A11Y-PATTERNS.md#dragging-movements). Keyboard shortcuts alone do not satisfy this check. Exceptions cover essential dragging and unmodified browser behavior.

### Timing (2.2)

For a content time limit, let users disable it beforehand, adjust it to at least ten times the default beforehand, or extend it. For extension, warn users with at least 20 seconds to act and permit at least ten simple extensions. Check [timing exceptions](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html) for real-time events, essential limits and durations over 20 hours.

### Motion and flashing (2.2.2, 2.3)

- For nonessential automatic movement, blinking or scrolling lasting over five seconds alongside other content, provide pause, stop or hide controls. Automatic updates alongside content also need a control or adjustable frequency, even for shorter periods.
- Avoid more than three flashes in any one-second period. For Level A, higher rates require evidence that the general and red flash thresholds are met.
- Respect reduced motion preferences. Disable nonessential interaction animation without hiding content or breaking state changes (2.3.3, AAA).

```css
@media (prefers-reduced-motion: reduce) {
  .panel {
    animation: none;
    transition: none;
  }
}
```

## Understandable

### Page and passage language (3.1.1, 3.1.2)

```html
<html lang="en">
  <head>
    <title>French greetings</title>
  </head>
  <body>
    <p>The French word for hello is <span lang="fr">bonjour</span>.</p>
  </body>
</html>
```

### Consistent navigation (3.2.3)

```html
<!-- Navigation should be consistent across pages -->
<nav aria-label="Main">
  <ul>
    <li><a href="/" aria-current="page">Home</a></li>
    <li><a href="/products">Products</a></li>
    <li><a href="/about">About</a></li>
  </ul>
</nav>
```

### Consistent help (3.2.6) — new in 2.2

Keep repeated help options such as contact details, chat or FAQ links in the same relative order within a set of pages unless the user initiates a change.

### Form labels (3.3.2)

Provide visible labels or instructions for user input and associate them programmatically. Group related controls with a `<fieldset>` and `<legend>` where appropriate. See the [form labels pattern](references/A11Y-PATTERNS.md#form-labels) for explicit, implicit, and instructional examples.

### Error handling (3.3.1, 3.3.3)

Identify invalid fields in text and suggest corrections when known and safe. Associate the message with the field and choose one clear notification path. See [error handling](references/A11Y-PATTERNS.md#error-handling).

### Redundant entry (3.3.7) — new in 2.2

Within a single process, populate required repeat information automatically or let users select values they entered or received earlier. Exceptions apply when repetition is essential, needed for security or the information is no longer valid.

```html
<!-- ✅ Auto-fill shipping address from billing -->
<fieldset>
  <legend>Shipping address</legend>
  <label>
    <input type="checkbox" id="same-as-billing" checked />
    Same as billing address
  </label>
  <!-- Fields auto-populated when checked -->
</fieldset>
```

### Accessible authentication (3.3.8) — new in 2.2

Check each authentication step, including one-time codes. If it requires recall, transcription or puzzle solving, verify at least one of the following conditions.

- A mechanism such as paste or password manager support actually assists with the test
- An alternative avoids the cognitive test, such as a passkey
- The test uses object recognition or non-text content the user supplied (AA only, AAA removes this exception)

```html
<!-- ✅ Allow paste in password fields -->
<label for="password">Password</label>
<input type="password" id="password" autocomplete="current-password" />

<!-- ✅ Offer passwordless alternatives -->
<button type="button">Sign in with passkey</button>
<button type="button">Email me a login link</button>
```

## Robust

### ARIA usage (4.1.2)

**Prefer native elements:**

```html
<!-- ❌ Role and focus alone do not implement keyboard activation -->
<div role="button" tabindex="0">Click me</div>

<!-- ✅ Native button -->
<button>Click me</button>

<!-- ❌ Missing focus and interaction behavior -->
<div role="checkbox" aria-checked="false">Option</div>

<!-- ✅ Native checkbox -->
<label><input type="checkbox" /> Option</label>
```

**When ARIA is needed,** use the correct roles and states. See the [ARIA tabs pattern](references/A11Y-PATTERNS.md#aria-tabs) for a complete tablist example.

### Live regions (4.1.3)

Expose status messages such as result counts or save confirmations without moving focus. Use [live regions](references/A11Y-PATTERNS.md#live-regions-and-notifications) selectively and verify announcements with assistive technology.

## Testing checklist

Use the applicable checks for each state, including loading, success, validation failure and recovery.

- [ ] **Structure.** Check page title, language, landmarks, headings, table headers, reading order, links and meaningful alternatives.
- [ ] **Keyboard.** Complete the flow with `Tab`, `Shift+Tab` and control-specific keys. Check bypass navigation, focus order, visible focus, overlays and focus return.
- [ ] **Screen reader.** Navigate by structure and controls. Verify names, states, instructions, errors and announcements with a supported [screen reader](references/A11Y-PATTERNS.md#screen-reader-commands).
- [ ] **Presentation.** Check contrast, color-independent cues, forced colors, [text resizing, spacing and reflow](#resize-and-reflow-144-1410-1412).
- [ ] **Pointer and touch.** Check target spacing, alternatives to dragging and gestures, and whether hover or focus content stays reachable and can be dismissed where required.
- [ ] **Media and time.** Check alternatives, playback controls, reduced motion, flashing and time limits.
- [ ] **Input.** Check autocomplete, error recovery, repeated entry, authentication and confirmation of high-impact submissions.

## Common issues by impact

Prioritize by the consequence for the user, frequency and available workarounds. Report WCAG level separately from severity.

- **Blocked task.** A keyboard trap prevents checkout or an inaccessible authentication step prevents sign-in.
- **Major difficulty.** A user has to search the entire form to locate an error.
- **Extra effort.** Repeated navigation slows access to content despite an available alternative route.

## References

- [WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/)
- [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/)
- [Deque axe Rules](https://dequeuniversity.com/rules/axe/)
- [WCAG criteria reference](references/WCAG.md)
- [Accessibility code patterns](references/A11Y-PATTERNS.md)
