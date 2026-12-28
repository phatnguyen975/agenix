# Native Mobile UI Review

Use these checks for iOS and Android apps, including React Native and Flutter. Follow the target platform's conventions for gestures, text scaling, safe areas, and interaction feedback. For web or desktop, use the [Quick Reference](quick-reference.md).

## Contents

- [Icons & Visual Elements](#icons--visual-elements)
- [Interaction (App)](#interaction-app)
- [Light/Dark Mode Contrast](#lightdark-mode-contrast)
- [Layout & Spacing](#layout--spacing)
- [Pre-Delivery Checklist](#pre-delivery-checklist)

## Icons & Visual Elements

| Rule                             | Standard                                                                                                                           | Avoid                                                                         | Why It Matters                                                                          |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| **No Emoji as Structural Icons** | Use vector-based icons (e.g., Lucide, react-native-vector-icons, @expo/vector-icons).                                              | Using emojis (🎨 🚀 ⚙️) for navigation, settings, or system controls.         | Emoji rendering varies by platform and font.                                            |
| **Scalable Assets**              | Prefer platform vectors for icons. Supply suitable pixel densities for raster assets.                                              | Raster PNG icons that blur or pixelate.                                       | Ensures scalability, crisp rendering, and dark/light mode adaptability.                 |
| **Contextual Semantics**         | Hide redundant decorative icons from assistive technology. Label meaningful icons and expose each control's name, role, and state. | Treating one icon name as permanently decorative, meaningful, or interactive. | The same glyph can serve different purposes in different components.                    |
| **Stable Interaction States**    | Use color, opacity, or elevation transitions for press states without changing layout bounds.                                      | Changes to padding or dimensions that move surrounding content.               | Prevents unstable interactions and preserves smooth motion/perceived quality on mobile. |
| **Correct Brand Logos**          | Use official brand assets and follow their usage guidelines (spacing, color, clear space).                                         | Guessing logo paths, recoloring unofficially, or modifying proportions.       | Preserves brand recognition and asset integrity.                                        |
| **Consistent Icon Sizing**       | Define icon sizes as design tokens (e.g., icon-sm, icon-md = 24pt, icon-lg).                                                       | Mixing arbitrary values like 20pt / 24pt / 28pt randomly.                     | Maintains rhythm and visual hierarchy across the interface.                             |
| **Stroke Consistency**           | Use consistent stroke weights at each optical size.                                                                                | Mixing thick and thin stroke styles arbitrarily.                              | Inconsistent strokes reduce perceived polish and cohesion.                              |
| **Filled vs Outline Discipline** | Use one icon style per hierarchy level.                                                                                            | Mixing filled and outline icons at the same hierarchy level.                  | Maintains semantic clarity and stylistic coherence.                                     |
| **Icon Alignment**               | Align icons to text baseline and maintain consistent padding.                                                                      | Misaligned icons or inconsistent spacing around them.                         | Prevents subtle visual imbalance that reduces perceived quality.                        |
| **Icon Contrast**                | Meaningful icons and control boundaries need at least 3:1 against adjacent colors; decorative icons must not carry information.    | Low-contrast icons that carry meaning or state.                               | Applies the non-text contrast role instead of a text-size rule.                         |

## Interaction (App)

| Rule                            | Do                                                                                                                 | Don't                                                         |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------- |
| **Tap feedback**                | Show the pressed state immediately using native feedback                                                           | No visual response on tap                                     |
| **Animation timing**            | Use shared tokens chosen for distance, complexity, platform, and user context                                      | One duration/easing copied to every transition                |
| **Accessibility focus**         | Keep focus order logical and controls clearly named                                                                | Unlabeled controls or confusing focus traversal               |
| **Disabled state clarity**      | Use disabled semantics (platform disabled state), reduced emphasis, and no tap action                              | Controls that look tappable but do nothing                    |
| **Touch target minimum**        | Aim for at least 44 × 44 pt on iOS or 48 × 48 dp on Android. Expand small hit areas without overlap                | Tiny tap targets or icon-only hit areas without padding       |
| **Gesture conflict prevention** | Keep one primary gesture per region and avoid nested tap/drag conflicts                                            | Overlapping gestures causing accidental actions               |
| **Semantic native controls**    | Prefer native interactive primitives (`Button`, `Pressable`, platform equivalents) with proper accessibility roles | Generic containers used as primary controls without semantics |

## Light/Dark Mode Contrast

| Rule                              | Do                                                                                      | Don't                                                      |
| --------------------------------- | --------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| **Surface readability (light)**   | Keep cards/surfaces clearly separated from background with sufficient opacity/elevation | Overly transparent surfaces that blur hierarchy            |
| **Text contrast (light)**         | Aim for at least 4.5:1 for normal text and 3:1 for large text                           | Low-contrast gray body text                                |
| **Text contrast (dark)**          | Check the same ratios on actual dark surfaces, including secondary text                 | Muted normal text that falls below the text threshold      |
| **Border and divider visibility** | Ensure separators are visible in both themes (not just light mode)                      | Theme-specific borders disappearing in one mode            |
| **State contrast parity**         | Distinguish pressed, focused, selected, and disabled states in each supported theme     | Defining interaction states for one theme only             |
| **Token-driven theming**          | Use semantic color tokens mapped per theme across app surfaces/text/icons               | Hardcoded per-screen hex values                            |
| **Scrim and modal legibility**    | Measure the composed result and use a scrim strong enough to isolate foreground content | Reusing one opacity without checking the actual background |

## Layout & Spacing

| Rule                                     | Do                                                                                       | Don't                                                     |
| ---------------------------------------- | ---------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| **Safe-area compliance**                 | Respect top/bottom safe areas for all fixed headers, tab bars, and CTA bars              | Placing fixed UI under notch, status bar, or gesture area |
| **System bar clearance**                 | Add spacing for status/navigation bars and gesture home indicator                        | Let tappable content collide with OS chrome               |
| **Consistent content width**             | Keep predictable content width per device class (phone/tablet)                           | Mixing arbitrary widths between screens                   |
| **Spacing rhythm**                       | Use the product's spacing scale for padding, gaps, and sections                          | Random spacing increments with no rhythm                  |
| **Readable text measure**                | Keep long-form text readable on large devices (avoid edge-to-edge paragraphs on tablets) | Full-width long text that hurts readability               |
| **Section spacing hierarchy**            | Define clear vertical rhythm tiers (e.g., 16/24/32/48) by hierarchy                      | Similar UI levels with inconsistent spacing               |
| **Adaptive gutters by breakpoint**       | Increase horizontal insets on larger widths and in landscape                             | Same narrow gutter on all device sizes/orientations       |
| **Scroll and fixed element coexistence** | Add bottom/top content insets so lists are not hidden behind fixed bars                  | Scroll content obscured by sticky headers/footers         |

## Pre-Delivery Checklist

Check applicable items on supported platforms. Record anything that could not be tested.

### Process

- [ ] Checked the primary task, loading, empty, and error states
- [ ] Tested screen reader navigation with VoiceOver or TalkBack
- [ ] Verified reduced motion and the largest supported system text size

### Visual Quality

- [ ] Structural icons use consistent platform or vector assets
- [ ] All icons come from a consistent icon family and style
- [ ] Official brand assets are used with correct proportions and clear space
- [ ] Pressed-state visuals do not shift layout bounds or cause jitter
- [ ] Semantic theme tokens are used consistently (no ad-hoc per-screen hardcoded colors)

### Interaction

- [ ] All tappable elements provide clear pressed feedback (ripple/opacity/elevation)
- [ ] Touch targets meet the platform guidance above without overlapping
- [ ] Micro-interaction timing uses shared, platform-appropriate tokens and remains responsive in context
- [ ] Disabled states are visually clear and non-interactive
- [ ] Gesture regions avoid nested/conflicting interactions (tap/drag/back-swipe conflicts)

### Light/Dark Mode

- [ ] Normal text reaches 4.5:1 and large text reaches 3:1 in each supported theme
- [ ] Essential icons, control boundaries, and state indicators reach 3:1 against adjacent colors
- [ ] Modal and drawer content remains readable against the actual background

### Layout

- [ ] Safe areas are respected for headers, tab bars, and bottom CTA bars
- [ ] Scroll content is not hidden behind fixed/sticky bars
- [ ] Verified supported screen sizes and orientations, including a narrow layout
- [ ] Horizontal insets/gutters adapt correctly by device size and orientation
- [ ] Components and sections follow the same spacing scale
- [ ] Long-form text measure remains readable on larger devices (no edge-to-edge paragraphs)

### Accessibility

- [ ] Decorative icons next to equivalent visible labels are hidden from assistive technology
- [ ] Meaningful images/icons without equivalent visible text have a text alternative
- [ ] Icon controls have an accessible name and announce applicable selected/pressed/expanded state
- [ ] Form fields have labels, hints, and clear error messages
- [ ] Color is not the only indicator
- [ ] Reduced motion and dynamic text size are supported without layout breakage
- [ ] Sticky UI and overlays do not obscure keyboard focus
- [ ] Dragging and swipe-only interactions have button or keyboard alternatives
- [ ] Authentication supports password managers and paste where applicable
- [ ] Users can pause auto-rotating content and it stops on keyboard focus
- [ ] After a failed submission, users can locate and correct errors without losing valid non-sensitive input
