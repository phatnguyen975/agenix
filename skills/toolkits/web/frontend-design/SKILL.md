---
name: frontend-design
description: Design web interfaces that reflect the product's identity and make key tasks easy to find and complete. Use when choosing a visual direction for a new interface or evaluating how well an existing design serves its audience.
license: Apache-2.0
metadata:
  author: anthropics
---

# Frontend Design

Make deliberate, opinionated choices about palette, typography, and layout that are specific to this brief. Take creative risks where they help the audience recognize the product or understand what it offers. Keep familiar controls easy to recognize and use.

## Ground your designs in the subject matter

Identify who will use the interface, in what situation, and what they need to decide or do. Use the brief, existing screens, and known preferences. Ask a focused question if missing context would change the direction. Otherwise, make a reasonable assumption and proceed.

Build with the brief's real content and subject matter throughout. Look for distinctive choices in the product's materials, vocabulary, and working practices. A concert announcement might borrow the tour poster's lettering and color, then set the date and venue in easy-to-scan type. At the venue door, staff need the ticket status and next check-in action to stand out.

For an existing product, reuse its visual language, components, and interaction patterns. Resolve only the choices left open by the brief unless a redesign is requested.

## Design principles

### Composition and hierarchy

Decide what people should notice first, what helps them decide, and where they can act. Use scale, contrast, position, and space to establish that [visual hierarchy](https://www.nngroup.com/articles/principles-visual-design/). Keep supporting details quieter and secondary actions discoverable.

When a page has a hero, lead with what makes the subject distinctive. Choose the form that conveys it best, whether a headline, image, or live demo. On a task screen, give the work itself that space.

Balance visually dominant elements with quieter areas. Repeat alignments and spacing intervals to establish a rhythm. Use tighter spacing within groups and more space between them. Add borders, labels, and dividers where they clarify relationships.

Match the layout and density to the task. A compact [table](https://designsystem.digital.gov/components/table/) keeps comparable values in view. [Cards](https://designsystem.digital.gov/components/card/) give independent items room for a preview. A continuous column supports sustained reading. Use numbered steps for an actual sequence.

### Typography

Typography carries the personality of the page. One family can cover display and body text. If you pair typefaces, give each a distinct role. Check the actual languages, numerals, and fallback fonts the interface will display.

Set a clear type scale with intentional weights, widths, and spacing. Let the shape and line breaks of a headline contribute to the composition. Use emphasis to signal meaning. Check that the headline still reads naturally when it wraps.

For long passages in Latin script, start around [66 characters per line](https://designsystem.digital.gov/components/typography/) where space permits. Tune the measure and `line-height` together with the actual typeface and text. For data, align comparable values and consider tabular numerals for changing figures.

### Color and imagery

Draw color from the brand or subject. Give surfaces, text, actions, and status colors consistent roles. Use accent colors selectively so important distinctions stand out. Check [text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) against the actual background, including image crops and interactive states. Pair color cues with text, shape, or another visible signal.

Choose imagery that shows something specific about the product, its use, or its setting. Decide what must stay in frame as the viewport changes. If the right asset is unavailable, let type, space, or the product itself carry the composition.

### Interaction and motion

Make controls recognizable before interaction. Keep recurring actions in predictable locations across screens. Show focus, selection, progress, and outcomes where relevant. Make actions available by keyboard and touch.

Use motion to explain what changed, such as where a moved item landed. Use automatic motion sparingly and respect reduced motion preferences. Keep the result understandable without animation.

## Plan, review, build, and critique

Use both passes when building an interface. For a proposal, deliver the direction and rationale from the first pass. For a critique, apply the checks in the second pass to the existing interface. Prioritize findings by their impact on the task and suggest specific corrections without changing the implementation.

### 1. Plan and review against the brief

Start with what the user needs to see and do first. For a small change, resolve the specific choice within the existing design. When several directions are plausible, compare ways to organize the same content by varying the focal point, reading order, or density.

Explain how the chosen direction supports the task. Cover only the decisions relevant to the change.

- **Identity.** Explain which details make the design recognizable to the intended audience.
- **Layout.** Describe the visual hierarchy, spacing, and how content adapts to narrower widths.
- **Color and type.** Specify the color roles and type styles for key states. Reuse existing tokens and define only what is missing.

Where identity matters, imagine swapping the logo and headline for those of an unrelated product. If the whole page still fits, revisit the content, composition, or imagery. Keep conventions that help people complete familiar tasks.

### 2. Build and inspect the result

Build the requested interface with representative content. Use semantic elements and native controls where possible. Preserve meaningful reading and focus order as the layout changes.

Inspect the rendered interface and capture screenshots when possible. If the result differs from the plan, check computed styles for conflicting rules or unexpected spacing.

- **First impression.** Check what draws the eye first and whether it matches the intended priority. Remove decoration that competes with the content.
- **Consistency.** Compare related screens and states. Check that the same visual cues carry the same meaning and that repeated controls behave predictably.
- **Fit.** Check [reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) at wide and narrow widths, with zoom, and on both sides of each breakpoint. Try long names, translated labels, and sparse or dense data. Inspect line breaks and image crops even when nothing overflows. Keep short expressions like `09:24` and `8 min` together while surrounding text wraps.
- **Task.** Follow the main path with a keyboard and a pointer. Check visible focus, feedback, and recovery from likely errors. Verify that people can reach the next action after a state change.

When implementing changes, fix problems and repeat the affected checks. Distinguish what you observed from what still needs a rendered interface or user feedback.

## Interface writing

Write in the audience's own terms. A notification setting might say `Email me when a report is ready`. Keep precise technical terms when readers rely on them. Use realistic sample content for prototypes and verify factual claims before publication.

Use active voice by default. Label an action with its outcome, such as `Save changes`. Keep the same vocabulary through the flow. A `Publish` action can show `Publishing…` while pending and `Published` once confirmed.

Explain what went wrong and how to recover. Preserve valid input where possible. Match the next step to the cause of an empty view. Offer `Create your first report` on first use or `Clear filters` when active filters hide all results.

Match the tone to the brand and audience. Prefer plain verbs and sentence case. Use title case where brand or platform conventions call for it. Respect the language’s capitalization rules.
