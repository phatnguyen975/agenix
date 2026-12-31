# Web Interface Design: <Project Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this document>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

<Replace placeholders with confirmed shared UI decisions, keep two trailing spaces on
each metadata line except the last, omit inapplicable sections, tables or bullets and
remove all angle-bracket authoring instructions when rendering. Keep feature-specific
screens and acceptance flows in spec ui.>

## Direction and Audience

<Describe the target users, primary tasks, product languages or locales, supported
browsers and devices, and the chosen visual direction (aesthetic tone, hierarchy,
density and rationale). Link the governing design inputs (docs/PRD.md,
docs/blueprint/domain-model.md, docs/blueprint/tech-stack.md and
docs/blueprint/system-design.md when applicable).>

## Design Tokens and Themes

<Define semantic tokens for typography (families, scale, weights, line-height, numerals
and script fallbacks), color roles, spacing, radius, elevation, iconography, imagery and
motion or reduced-motion rules. Explain supported themes and how users switch them; omit
theme switching if only one theme applies. Group tokens under H3 categories when clearer,
or keep one table for small systems.>

| Token        | Role      | Value                       | Usage and Constraints         |
| ------------ | --------- | --------------------------- | ----------------------------- |
| <Token name> | <Purpose> | <Value or values per theme> | <Usage, pairings or contrast> |

## Shared Components and Interactions

<Define shared interaction, form feedback, loading, empty, success, error and recovery
conventions. Distinguish caller-chosen variants from runtime states and note which states
can coexist.>

| Component | Variants                    | States           | Accessibility and Keyboard |
| --------- | --------------------------- | ---------------- | -------------------------- |
| <Name>    | <Caller variants and sizes> | <Runtime states> | <Name, ARIA and keyboard>  |

## Responsive Layout and Accessibility

<Start from the smallest supported viewport and specify the shared page shell, grid,
breakpoints, navigation adaptation, layout density and reflow as viewport space
increases. State testable accessibility rules (WCAG 2.2 target level, text and UI
contrast, visible focus order, touch target sizes, 200% zoom reflow, reduced motion and
long or translated labels) and any applicable web performance budgets.>

## Demonstration and Replay

<Document how to run and verify the standalone static demo in this directory before design
approval, keeping the demo independent of live services, personal data and production
packages.>

- **Demo Files:** <Relative links to index.html and data/scenarios.json>
- **Local Server:** <Working directory, local HTTP command and local URL>
- **Replay and Reset:** <How to select scenario IDs, switch themes if supported, trigger states and restore the initial state>

<Record the tested revision, verified themes, required manual judgments and observed
browser verification results across target browsers and viewports.>

| Browser and Viewport | Scenarios | States Verified      | Result and Gaps    |
| -------------------- | --------- | -------------------- | ------------------ |
| <Browser and size>   | <IDs>     | <Verified UI states> | <Outcome and gaps> |
