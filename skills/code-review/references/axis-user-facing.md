# Axis: User-Facing

Review the direct experience for affected users, tasks, platform capabilities, input methods, and locales. Distinguish semantics supported by inspection from visual or interaction outcomes that require runtime or human evidence. Describe affected flows and any device, locale, manual, or runtime evidence still needed. Make conformance claims only to the extent supported by the assessed criteria and evidence.

## Interaction and States

- Clear labels, navigation, commands, scope, expected outcome, and next action.
- Normal, loading, empty, success, error, disabled, offline, and permission-denied states as applicable.
- Specific validation messages, useful recovery, preserved input, visible progress, and action outcomes that reflect actual completion.
- Repeated submissions, slow responses, back navigation, and proportionate safeguards for destructive or irreversible actions.
- CLI prompts, help, diagnostics, and appropriate non-interactive use. Refer breaking flags or machine-readable output to [Compatibility](axis-implementation.md#compatibility).

## Accessibility and Responsive Behavior

- Applicable project target and platform semantics. Use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) as a review reference for web surfaces when a target is absent.
- Semantic structure, accessible names, roles, states, values, form instructions, error association, and status announcements.
- Visible label text included in the accessible name under [Label in Name](https://www.w3.org/TR/WCAG22/#label-in-name).
- Keyboard access, logical focus order, visible and unobscured focus, focus restoration, interactions inside dialogs, menus, and keyboard traps.
- Pointer target dimensions and spacing under [Target Size](https://www.w3.org/TR/WCAG22/#target-size-minimum), including exceptions, and alternatives under [Dragging Movements](https://www.w3.org/TR/WCAG22/#dragging-movements).
- Usable layouts with long text, zoom, text enlargement, and supported viewports. Account for the [Reflow](https://www.w3.org/TR/WCAG22/#reflow) conditions, including 320 CSS pixels of width for applicable vertically scrolling content and the exception for essential two-dimensional layouts.
- Text alternatives, captions and other media equivalents, color-independent meaning, [text contrast](https://www.w3.org/TR/WCAG22/#contrast-minimum), reduced-motion preferences, and flashing limits.
- Access to authentication, including password managers, paste, and alternatives for cognitive tests under [Accessible Authentication](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum).
- Platform accessibility APIs and conventions for custom controls or native applications, including assistive-technology support.

## Localization and Formatting

- Translation-ready strings, interpolation, plural forms, grammatical differences, and context for translators.
- Dates, numbers, units, currencies, time zones, calendars, and sorting under the relevant locale and domain rules.
- Right-to-left and mixed-direction text, text expansion, Unicode normalization, grapheme boundaries, and locale-specific input.
- Consistency across messages, validation, help, accessibility labels, and linked documentation in affected languages and formats.
