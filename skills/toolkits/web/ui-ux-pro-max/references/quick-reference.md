# UI/UX Quick Reference

Use the relevant categories for the task and target platform. Numbers are starting points unless tied to a standard. Check web accessibility against [WCAG 2.2](https://www.w3.org/TR/WCAG22/). For mobile apps, follow the [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) or [Material Design](https://m3.material.io/).

## Contents

- [1. Accessibility (CRITICAL)](#1-accessibility-critical)
- [2. Touch & Interaction (CRITICAL)](#2-touch--interaction-critical)
- [3. Performance (HIGH)](#3-performance-high)
- [4. Style Selection (HIGH)](#4-style-selection-high)
- [5. Layout & Responsive (HIGH)](#5-layout--responsive-high)
- [6. Typography & Color (MEDIUM)](#6-typography--color-medium)
- [7. Animation (MEDIUM)](#7-animation-medium)
- [8. Forms & Feedback (MEDIUM)](#8-forms--feedback-medium)
- [9. Navigation Patterns (HIGH)](#9-navigation-patterns-high)
- [10. Charts & Data (LOW)](#10-charts--data-low)

## Quick Reference

### 1. Accessibility (CRITICAL)

- `color-contrast` - Check normal text at 4.5:1 and large text at 3:1 against the actual background (WCAG AA).
- `focus-states` - Keep a clearly visible keyboard focus indicator on every interactive control.
- `alt-text` - Describe meaningful images in context. Give decorative web images empty `alt` text.
- `aria-labels` - Give icon-only controls an accessible name using native labels or `aria-label` where appropriate.
- `icon-context` - Hide decorative icons next to equivalent visible text from assistive technology. Meaningful icons need a text alternative. Icon controls need an accessible name and applicable state.
- `keyboard-nav` - Support keyboard operation and a logical focus order that preserves meaning.
- `form-labels` - Associate visible labels with their fields using native labeling mechanisms.
- `skip-links` - Skip to main content for keyboard users.
- `heading-hierarchy` - Nest headings according to content structure and avoid skipping levels when opening subsections.
- `color-not-only` - Don't convey info by color alone (add icon/text).
- `dynamic-type` - Support system text scaling. Check for truncation and overlap at large text sizes.
- `reduced-motion` - Respect the system's reduced motion setting. Use `prefers-reduced-motion` on the web.
- `voiceover-sr` - Meaningful accessibilityLabel/accessibilityHint. Logical reading order for VoiceOver/screen readers.
- `escape-routes` - Provide cancel/back in modals and multi-step flows.
- `keyboard-shortcuts` - Preserve system and a11y shortcuts. Offer keyboard alternatives for drag-and-drop.
- `focus-not-obscured` - Keep focused controls at least partially visible around sticky UI and overlays (WCAG 2.2 AA).
- `focus-not-obscured-enhanced` - Keep the entire focused component visible (WCAG 2.2 AAA).
- `focus-appearance` - Check that the focus indicator covers at least the area of a 2 CSS pixel perimeter and changes contrast by at least 3:1 where required (WCAG 2.2 AAA).
- `dragging-alternative` - Provide a single-pointer alternative to dragging unless essential or controlled by the user agent. Check keyboard operation separately.
- `web-target-size` - Web pointer targets need 24 × 24 CSS px or a documented exception. Do not substitute native units (WCAG 2.2 AA).
- `consistent-help` - Repeated help mechanisms stay in the same relative order across a page set (WCAG 2.2 A).
- `redundant-entry` - Reuse information already provided in the same process unless re-entry is essential, required for security, or the information is no longer valid.
- `accessible-authentication` - Support password managers and paste. Offer an alternative or assistance for cognitive tests as required by WCAG 2.2 AA.
- `auto-rotation-controls` - Let users pause automatic rotation. Stop on keyboard focus and respect reduced motion.
- `contextual-live-badge-updates` - Announce a changed count/status as a complete contextual phrase without moving focus. Use one appropriate live/status region and atomic updates only when needed.

### 2. Touch & Interaction (CRITICAL)

- `touch-target-size` - Aim for 44 × 44 pt on iOS and 48 × 48 dp on Android. Extend small hit areas without overlap.
- `touch-spacing` - Separate adjacent controls enough to avoid accidental taps. Check web exceptions against `web-target-size`.
- `hover-vs-tap` - Use click/tap for primary interactions. Don't rely on hover alone.
- `loading-buttons` - Show progress and prevent duplicate requests while preserving a usable focus position.
- `error-feedback` - Clear error messages near problem.
- `cursor-pointer` - Use native controls and consistent cursor feedback on the web.
- `gesture-conflicts` - Avoid horizontal swipe on main content. Prefer vertical scroll.
- `tap-delay` - Use native click handling and preserve pinch zoom. Apply `touch-action` only when needed for a specific gesture.
- `standard-gestures` - Use standard platform gestures consistently. Don't redefine (e.g. swipe-back, pinch-zoom).
- `system-gestures` - Don't block system gestures (Control Center, back swipe, etc.).
- `press-feedback` - Show immediate pressed feedback with a highlight, ripple, or other platform cue.
- `haptic-feedback` - Use haptics for significant actions where supported. Avoid overuse.
- `gesture-alternative` - Don't rely on gesture-only interactions. Always provide visible controls for critical actions.
- `safe-area-awareness` - Keep primary touch targets away from notch, Dynamic Island, gesture bar and screen edges.
- `no-precision-required` - Avoid requiring pixel-perfect taps on small icons or thin edges.
- `swipe-clarity` - Swipe actions must show clear affordance or hint (chevron, label, tutorial).
- `drag-threshold` - Use a movement threshold before starting drag to avoid accidental drags.

### 3. Performance (HIGH)

- `image-optimization` - Serve responsive images with suitable compression and dimensions. Load the LCP image eagerly.
- `image-dimension` - Declare width/height or use aspect-ratio to prevent layout shift (Core Web Vitals: CLS).
- `font-loading` - Use font-display: swap/optional to avoid invisible text (FOIT). Reserve space to reduce layout shift.
- `font-preload` - Preload only critical fonts. Avoid overusing preload on every variant.
- `critical-css` - Prioritize above-the-fold CSS (inline critical CSS or early-loaded stylesheet).
- `lazy-loading` - Lazy load non-hero components via dynamic import / route-level splitting.
- `bundle-splitting` - Split code by route/feature (React Suspense / Next.js dynamic) to reduce initial load and TTI.
- `third-party-scripts` - Load third-party scripts async/defer. Audit and remove unnecessary ones.
- `reduce-reflows` - Avoid frequent layout reads/writes. Batch DOM reads then writes.
- `content-jumping` - Reserve space for async content to avoid layout jumps (Core Web Vitals: CLS).
- `lazy-load-below-fold` - Use `loading="lazy"` for offscreen images and iframes that are unlikely to appear in the initial viewport.
- `virtualize-lists` - Consider virtualization when profiling shows a bottleneck. Preserve focus, navigation, and accessibility.
- `main-thread-budget` - Keep per-frame work under ~16ms for 60fps. Move heavy tasks off main thread.
- `progressive-loading` - Match loading feedback to the wait. Avoid flashing placeholders or unnecessary shimmer.
- `input-latency` - Measure interaction latency on representative devices and address long main-thread tasks.
- `tap-feedback-speed` - Show immediate pressed feedback independently of network completion.
- `debounce-throttle` - Use debounce/throttle for high-frequency events (scroll, resize, input).
- `offline-support` - Provide offline state messaging and basic fallback (PWA / mobile).
- `network-fallback` - Offer degraded modes for slow networks (lower-res images, fewer animations).

### 4. Style Selection (HIGH)

- `style-match` - Match style to product type (use `--design-system` for recommendations).
- `consistency` - Use same style across all pages.
- `no-emoji-icons` - Use consistent, recognizable icons for controls. Emoji rendering varies across platforms.
- `color-palette-from-product` - Choose palette from product/industry (search `--domain color`).
- `effects-match-style` - Shadows, blur, radius aligned with chosen style (glass / flat / clay etc.).
- `platform-adaptive` - Follow platform conventions for navigation, controls, typography, and motion.
- `state-clarity` - Make hover/pressed/disabled states visually distinct while staying on-style (Material state layers).
- `elevation-consistent` - Use a consistent elevation/shadow scale for cards, sheets, modals. Avoid random shadow values.
- `dark-mode-pairing` - Design light/dark variants together to keep brand, contrast, and style consistent.
- `icon-style-consistent` - Use one icon set/visual language (stroke width, corner radius) across the product.
- `system-controls` - Prefer native/system controls over fully custom ones. Only customize when branding requires it.
- `blur-purpose` - Use blur to indicate background dismissal (modals, sheets), not as decoration.
- `primary-action` - Make the primary action clear within each task or decision group.

### 5. Layout & Responsive (HIGH)

- `viewport-meta` - width=device-width initial-scale=1 (never disable zoom).
- `mobile-first` - Prioritize the most constrained layout and adapt it to the user's likely devices.
- `breakpoint-consistency` - Introduce breakpoints where content or interactions need a layout change.
- `readable-font-size` - Start near 1rem for web body text. Check readability with zoom and system text scaling.
- `line-length-control` - Constrain long text columns and let shorter lines reflow naturally on narrow screens.
- `horizontal-scroll` - Avoid page-wide horizontal scrolling. Contain wide tables or maps in their own accessible regions.
- `spacing-scale` - Use a consistent spacing scale in platform-appropriate units.
- `touch-density` - Keep component spacing comfortable for touch: not cramped, not causing mis-taps.
- `container-width` - Choose maximum widths that suit the content and task.
- `z-index-management` - Define layered z-index scale (e.g. 0 / 10 / 20 / 40 / 100 / 1000).
- `fixed-element-offset` - Fixed navbar/bottom bar must reserve safe padding for underlying content.
- `scroll-behavior` - Avoid nested scroll regions that interfere with the main scroll experience.
- `viewport-units` - For full-height mobile layouts, choose `svh` or `dvh` according to how the layout should respond to browser controls.
- `orientation-support` - Keep layout readable and operable in landscape mode.
- `content-priority` - Show core content first on mobile. Fold or hide secondary content.
- `visual-hierarchy` - Establish hierarchy via size, spacing, contrast — not color alone.
- `compact-label-overflow` - Choose badge, status tag, filter chip, or removable value from its semantics. Keep essential labels available and disclose unavoidable truncation to pointer and keyboard users.
- `chip-collection-reflow` - Wrap the collection before shrinking labels. Make a `+n` overflow summary an operable disclosure instead of hiding values.

### 6. Typography & Color (MEDIUM)

- `line-height` - Start around 1.5 for body text and adjust for the typeface and script.
- `line-length` - For Latin body copy, try 60–75 characters per line where space permits.
- `font-pairing` - Match heading/body font personalities.
- `font-scale` - Consistent type scale (e.g. 12 14 16 18 24 32).
- `contrast-readability` - Darker text on light backgrounds (e.g. slate-900 on white).
- `text-styles-system` - Use platform text styles and support user-selected text sizes.
- `weight-hierarchy` - Choose weights that make headings, body copy, and labels easy to distinguish.
- `color-semantic` - Define semantic color tokens (primary, secondary, error, surface, on-surface) not raw hex in components (Material color system).
- `color-dark-mode` - Dark mode uses desaturated / lighter tonal variants, not inverted colors. Test contrast separately.
- `color-accessible-pairs` - Verify text contrast in each theme. AAA targets 7:1 for normal text and 4.5:1 for large text.
- `color-not-decorative-only` - Functional color (error red, success green) must include icon/text. Avoid color-only meaning.
- `truncation-strategy` - Prefer wrapping over truncation. When truncating use ellipsis and provide full text via tooltip/expand.
- `letter-spacing` - Respect default letter-spacing per platform. Avoid tight tracking on body text.
- `number-tabular` - Use tabular/monospaced figures for data columns, prices, and timers to prevent layout shift.
- `whitespace-balance` - Use whitespace intentionally to group related items and separate sections. Avoid visual clutter.
- `heading-line-balance` - Use balanced wrapping on short headings as a progressive, user-agent-controlled heuristic. Keep natural wrapping readable and avoid blanket nonbreaking spaces.
- `long-token-wrapping` - Let URLs, IDs, and user content reflow with `overflow-wrap: anywhere` and a shrinkable flex/grid text child. Do not apply `word-break: break-all` to normal prose.

### 7. Animation (MEDIUM)

- `duration-timing` - Choose shared motion tokens by distance, complexity, platform, and user context. Test that feedback remains responsive instead of treating one duration range as universal.
- `transform-performance` - Prefer `transform` and `opacity` for motion. Measure layout and paint costs when animating dimensions.
- `loading-states` - Match feedback to the expected wait and platform/component guidance. Avoid both flashing indicators for near-instant work and unexplained long waits.
- `excessive-motion` - Limit simultaneous effects so users can follow the main change.
- `easing` - Use deceleration when arriving, acceleration when leaving, and linear motion for genuinely constant-rate progress or rotation.
- `motion-meaning` - Every animation must express a cause-effect relationship, not just be decorative.
- `state-transition` - Give immediate feedback. Animate state changes only when the transition clarifies what happened.
- `continuity` - Page/screen transitions should maintain spatial continuity (shared element, directional slide).
- `parallax-subtle` - Use parallax sparingly. Must respect reduced-motion and not cause disorientation.
- `spring-physics` - Use spring motion for direct manipulation when it suits the platform and user preferences.
- `exit-faster-than-enter` - Keep exits brief so they do not delay the next action.
- `stagger-sequence` - Keep staggered entrances short and cap the total delay for long lists.
- `shared-element-transition` - Use shared element transitions when they clarify continuity between screens.
- `interruptible` - Animations must be interruptible. User tap/gesture cancels in-progress animation immediately.
- `no-blocking-animation` - Never block user input during an animation. UI must stay interactive.
- `fade-crossfade` - Use crossfade for content replacement within the same container.
- `scale-feedback` - If using press scaling, keep it subtle and restore the original state on release or cancellation.
- `gesture-feedback` - Drag, swipe, and pinch must provide real-time visual response tracking the finger.
- `hierarchy-motion` - Use translate/scale direction to express hierarchy: enter from below = deeper, exit upward = back.
- `motion-consistency` - Unify duration/easing tokens globally. All animations share the same rhythm and feel.
- `opacity-threshold` - Keep text and controls readable throughout transitions when users need to interact.
- `modal-motion` - Modals/sheets should animate from their trigger source (scale+fade or slide-in) for spatial context.
- `navigation-direction` - Follow platform navigation conventions and adapt directional motion to the reading direction.
- `layout-shift-avoid` - Animations must not cause layout reflow or CLS. Use transform for position changes.
- `cancellable-state-transitions` - Rapid state changes must cancel/replace prior micro-interactions safely, set the new final state explicitly, and never depend on an animation-end event for correctness.

### 8. Forms & Feedback (MEDIUM)

- `input-labels` - Visible label per input (not placeholder-only).
- `error-placement` - Show a specific error below the related field and connect it with `aria-describedby`.
- `submit-feedback` - Loading then success/error state on submit.
- `ime-composition-enter` - For custom Enter shortcuts, distinguish IME confirmation from submission. Check `isComposing` and the legacy 229 fallback when needed. Preserve modified Enter and newline behavior, and provide a submit button.
- `required-indicators` - Communicate required fields visually and programmatically.
- `empty-states` - Helpful message and action when no content.
- `toast-dismiss` - Auto-dismiss only nonessential confirmations. Keep important information and actions available.
- `confirmation-dialogs` - Confirm before destructive actions.
- `input-helper-text` - Provide persistent helper text below complex inputs, not just placeholder.
- `disabled-states` - Use native disabled semantics and a clear visual state. Explain constraints when they may be unclear.
- `progressive-disclosure` - Reveal complex options progressively. Don't overwhelm users upfront.
- `inline-validation` - Validate after meaningful input or submission, then clear errors as the user fixes them.
- `input-type-keyboard` - Use semantic input types and `inputmode` for appropriate keyboards. Keep numeric identifiers as text.
- `password-toggle` - Provide show/hide toggle for password fields.
- `autofill-support` - Use autocomplete / textContentType attributes so the system can autofill.
- `undo-support` - Allow undo for destructive or bulk actions (e.g. "Undo delete" toast).
- `success-feedback` - Confirm completed actions with brief visual feedback (checkmark, toast, color flash).
- `error-recovery` - Error messages must include a clear recovery path (retry, edit, help link).
- `multi-step-progress` - Multi-step flows show step indicator or progress bar. Allow back navigation.
- `form-autosave` - Consider saving drafts for long forms when data sensitivity and retention rules allow it.
- `sheet-dismiss-confirm` - Confirm before dismissing a sheet/modal with unsaved changes.
- `error-clarity` - Error messages must state cause + how to fix (not just "Invalid input").
- `field-grouping` - Group related fields logically (fieldset/legend or visual grouping).
- `read-only-distinction` - Read-only state should be visually and semantically different from disabled.
- `focus-management` - After failed submission with multiple errors, focus the error summary. Without a summary, focus the first invalid field.
- `error-summary` - Put a focusable summary at the top after failed submit, link each item to its invalid field, and retain inline field errors.
- `touch-friendly-input` - Give inputs a comfortable hit area using the target platform's sizing guidance.
- `destructive-emphasis` - Destructive actions use semantic danger color (red) and are visually separated from primary actions.
- `toast-accessibility` - Keep focus in place. Use `aria-live="polite"` for nonurgent status updates.
- `aria-live-errors` - Associate errors with fields. Announce asynchronous errors without duplicating focus or live region announcements.
- `contrast-feedback` - Check error and success text against text contrast thresholds and supplement color with words or icons.
- `timeout-feedback` - Request timeout must show clear feedback with retry option.
- `error-clears-on-fix` - Clear the message, styling, and `aria-invalid` when the value becomes valid. Keep the error summary in sync.
- `no-premature-validation` - Do not flag a field before the user has entered something and left it. Report empty required fields on submit (Baymard, NN/g, GOV.UK).
- `keep-input-on-error` - Preserve entered values on failure where safe. Explain any sensitive fields that must be re-entered.
- `submit-not-pre-disabled` - Keep submission available for validation when practical and prevent duplicate requests while pending.
- `unsaved-changes-guard` - Warn before discarding unsaved changes when the user could lose work.
- `forgiving-formats` - Accept common formatting variations when they preserve meaning. Keep significant characters and whitespace intact.
- `allow-paste` - Never block paste, including password, confirmation and one-time-code fields.
- `persistent-errors` - Errors stay until fixed or dismissed. Auto-dismissing toasts are only for non-critical confirmations.
- `dialog-focus` - Move focus into a modal on open, keep Tab inside, close on Escape and return focus to the opener on close (WAI-ARIA APG).

### 9. Navigation Patterns (HIGH)

- `bottom-nav-limit` - For compact Material navigation bars, use three to five top-level destinations with clear labels.
- `drawer-usage` - Use drawer/sidebar for secondary navigation, not primary actions.
- `back-behavior` - Back navigation must be predictable and consistent. Preserve scroll/state.
- `deep-linking` - Provide stable links for shareable destinations and enforce permissions when opening them.
- `tab-bar-ios` - iOS: use bottom Tab Bar for top-level navigation.
- `top-app-bar-android` - Android: use Top App Bar with navigation icon for primary structure.
- `nav-label-icon` - Use clear text labels for unfamiliar destinations and accessible names for icon controls.
- `nav-state-active` - Current location must be visually highlighted (color, weight, indicator) in navigation.
- `nav-hierarchy` - Primary nav (tabs/bottom bar) vs secondary nav (drawer/settings) must be clearly separated.
- `modal-escape` - Provide a clear way to dismiss dialogs and sheets. Follow platform gestures when available.
- `search-accessible` - Keep search easy to reach when it is a primary task. Respect privacy when offering recent queries.
- `breadcrumb-web` - Use breadcrumbs when a hierarchical location helps users orient themselves.
- `state-preservation` - Navigating back must restore previous scroll position, filter state, and input.
- `gesture-nav-support` - Support system gesture navigation (iOS swipe-back, Android predictive back) without conflict.
- `tab-badge` - Use badges on nav items sparingly to indicate unread/pending. Clear after user visits.
- `overflow-menu` - When actions exceed available space, use overflow/more menu instead of cramming.
- `bottom-nav-top-level` - Bottom nav is for top-level screens only. Never nest sub-navigation inside it.
- `adaptive-navigation` - Choose a bar, rail, or sidebar based on available width and the number of destinations.
- `back-stack-integrity` - Never silently reset the navigation stack or unexpectedly jump to home.
- `navigation-consistency` - Keep repeated navigation in a consistent relative order across related screens.
- `avoid-mixed-patterns` - Don't mix Tab + Sidebar + Bottom Nav at the same hierarchy level.
- `modal-vs-navigation` - Modals must not be used for primary navigation flows. They break the user's path.
- `focus-on-route-change` - On client-side route changes, communicate the new view and move focus to a meaningful starting point when needed.
- `persistent-nav` - Core navigation must remain reachable from deep pages. Don't hide it entirely in sub-flows.
- `destructive-nav-separation` - Dangerous actions (delete account, logout) must be visually and spatially separated from normal nav items.
- `empty-nav-state` - When a nav destination is unavailable, explain why instead of silently hiding it.

### 10. Charts & Data (LOW)

- `chart-type` - Match chart type to data type (trend → line, comparison → bar, proportion → pie/donut).
- `color-guidance` - Use accessible color palettes. Avoid red/green only pairs for colorblind users.
- `data-table` - Provide table alternative for accessibility. Charts alone are not screen-reader friendly.
- `pattern-texture` - Supplement color with patterns, textures, or shapes so data is distinguishable without color.
- `legend-visible` - Provide a nearby legend when series are not directly labeled.
- `tooltip-on-interact` - Provide tooltips/data labels on hover (Web) or tap (mobile) showing exact values.
- `axis-labels` - Label axes with units and readable scale. Avoid truncated or rotated labels on mobile.
- `responsive-chart` - Charts must reflow or simplify on small screens (e.g. horizontal bar instead of vertical, fewer ticks).
- `empty-data-state` - Show meaningful empty state when no data exists ("No data yet" + guidance), not a blank chart.
- `loading-chart` - Show a loading state distinct from empty results. Respect reduced motion.
- `animation-optional` - Chart entrance animations must respect prefers-reduced-motion. Data should be readable immediately.
- `large-dataset` - Aggregate or sample dense data when needed. Preserve meaningful outliers and provide access to detail.
- `number-formatting` - Use locale-aware formatting for numbers, dates, currencies on axes and labels.
- `touch-target-chart` - Make chart interactions usable without precision tapping. Provide an equivalent list or control for crowded points.
- `no-pie-overuse` - Avoid pie/donut for >5 categories. Switch to bar chart for clarity.
- `contrast-data` - Data lines/bars vs background ≥3:1. Data text labels ≥4.5:1.
- `legend-interactive` - If the legend filters series, use keyboard-operable buttons and expose toggle state.
- `direct-labeling` - For small datasets, label values directly on the chart to reduce eye travel.
- `tooltip-keyboard` - Tooltip content must be keyboard-reachable and not rely on hover alone.
- `sortable-table` - For sortable web tables, use buttons in column headers and set `aria-sort` on the currently sorted header.
- `axis-readability` - Axis ticks must not be cramped. Maintain readable spacing, auto-skip on small screens.
- `data-density` - Limit information density per chart to avoid cognitive overload. Split into multiple charts if needed.
- `trend-emphasis` - Emphasize data trends over decoration. Avoid heavy gradients/shadows that obscure the data.
- `gridline-subtle` - Grid lines should be low-contrast (e.g. gray-200) so they don't compete with data.
- `focusable-elements` - Interactive chart elements (points, bars, slices) must be keyboard-navigable.
- `screen-reader-summary` - Summarize the chart's key insight in text and provide access to important values.
- `error-state-chart` - Data load failure must show error message with retry action, not a broken/empty chart.
- `export-option` - For data-heavy products, offer CSV/image export of chart data.
- `drill-down-consistency` - Drill-down interactions must maintain a clear back-path and hierarchy breadcrumb.
- `time-scale-clarity` - Label time granularity clearly. Offer switching when users need to compare intervals.
- `map-attribution` - Keep the web map's tile and data attribution (and the Mapbox logo with Mapbox tiles) visible on load. Never hide it with CSS (OSMF, Mapbox).
- `map-text-alternative` - Name the map region and add a text summary plus a feature list or table that follows the filters.
- `map-keyboard-no-drag` - Support keyboard and single-pointer navigation without dragging. Offer zoom controls and accessible alternatives to map markers.
- `map-not-color-alone` - Map status and categories need an icon, shape, pattern or label as well as hue. Use colorblind-safe schemes.
- `normalized-choropleth` - Choropleth fills show rates or densities, never raw counts. Show totals with proportional symbols.
- `map-color-ramps` - Use a perceptually ordered color scale for quantitative data. Check it against the basemap.
- `map-popup-text` - Render untrusted popup values as text. Avoid interpolating them into HTML.
- `map-clustering` - Cluster dense points at low zoom with counts. Serve large geodata as vector tiles instead of huge GeoJSON.
- `map-reduced-motion` - Keep camera flights non-essential and skip custom map animation loops under prefers-reduced-motion.
