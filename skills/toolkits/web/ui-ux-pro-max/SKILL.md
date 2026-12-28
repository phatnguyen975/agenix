---
name: ui-ux-pro-max
description: "UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixing interfaces, including pages, components, design systems, accessibility, interaction, responsive layout, typography, color, charts, and stack-specific UI implementation. Searchable local data: 80 searchable styles (51 active), 194 product palettes and reasoning profiles, 74 font pairings, 141 UX guidelines, 105 icons, 20 GSAP presets, 25 chart types, and 23 stacks."
license: MIT
metadata:
  author: nextlevelbuilder
---

# UI/UX Pro Max

Search the local UI/UX catalog for styles, color palettes, typography, layouts, and interaction patterns. Evaluate each recommendation against the user's task and the target platform.

## When to Apply

- **New product or redesign** — Compare design directions against the product's audience and goals.
- **Existing interface** — Review a user flow, resolve a specific UX issue, or find implementation guidance for the project's stack. Preserve approved design decisions.

Skip this skill for work that does not affect the interface or how people interact with it.

## Rule Categories by Priority

Use this order as a starting point. Prioritize issues that block the user's task, including inaccessible charts or navigation. Use `--domain` for a focused search.

| Priority | Category              | Impact   | Domain                | Key checks                                                          | Avoid                                            |
| -------- | --------------------- | -------- | --------------------- | ------------------------------------------------------------------- | ------------------------------------------------ |
| 1        | Accessibility         | Critical | `ux`                  | Text contrast, accessible names, keyboard access, visible focus     | Unlabeled controls, hidden focus                 |
| 2        | Touch and interaction | Critical | `ux`                  | Platform target sizes, spacing, immediate feedback                  | Hover-only actions, overlapping hit areas        |
| 3        | Performance           | High     | `ux`                  | Responsive images, reserved space, CLS ≤ 0.1 at the 75th percentile | Lazy-loading the LCP image, repeated layout work |
| 4        | Style selection       | High     | `style`, `product`    | Product fit, coherent iconography                                   | Mixing unrelated styles                          |
| 5        | Responsive layout     | High     | `ux`                  | Reflow, text scaling, content-driven breakpoints                    | Page overflow, disabled zoom                     |
| 6        | Typography and color  | Medium   | `typography`, `color` | Readable type, semantic colors, contrast in each theme              | Low contrast, hard-coded theme values            |
| 7        | Animation             | Medium   | `ux`, `gsap`          | Purposeful timing, continuity, reduced motion                       | Blocking interactions, excessive motion          |
| 8        | Forms and feedback    | Medium   | `ux`                  | Visible labels, field errors, recovery                              | Placeholder-only labels, lost input              |
| 9        | Navigation            | High     | `ux`                  | Clear location, predictable back behavior                           | Hidden routes, unexpected resets                 |
| 10       | Charts and data       | Low      | `chart`               | Labels, non-color cues, text alternatives                           | Hover-only details, color-only encoding          |

Use the [Quick Reference](references/quick-reference.md) for checks by category and the [mobile app checklist](references/pro-rules.md) for native controls, touch feedback, and safe areas.

## Running the Search Tool

Resolve `<skill-dir>` to the absolute directory containing this `SKILL.md` and `<project-root>` to the target project's root. Replace each placeholder before running a command. Keep paths quoted and run from the project without changing directories.

The search tool requires Python 3.9 or later and only the standard library. If needed, substitute `python3` or `py -3` for `python`.

```bash
python "<skill-dir>/scripts/search.py" --help
```

## Query Contract

Choose the smallest search mode that fits the request.

1. **New product or system-wide visual direction** → use `--design-system`.
2. **Targeted concern or component bug** → use one explicit `--domain`.
3. **Implementation question in a known stack** → use `--stack`. For a component bug in a known stack, run the `--domain` search from item 2 first, then `--stack` for implementation details.

Build each query around **one dominant intent** with 2–5 meaningful terms. Check the returned domain, top match, platform, and any version constraints. If the result is empty or off topic, retry once with a narrower phrase or an explicit domain or stack. If the retry fails, report the missing match and identify any fallback as general guidance. **Do not persist unverified output.**

For accessibility, search one observable outcome at a time, such as `"error summary validation" --domain ux`. If component semantics are missing, try a more specific search such as `"decorative icon aria hidden" --domain icons` before checking the stack. Verify that the result addresses the actual interaction or WCAG criterion.

For compact components, first look up the UX issue, such as `"badge chip label wraps" --domain ux`. Then check the implementation, such as `"chip badge overflow nowrap" --stack html-tailwind`.

For right-to-left layouts, use `--rtl` with `--domain style` or `--domain product`. Review `rtl_level` for directional assumptions. `full` is direction-independent, `partial` needs component checks, and `caveats` flags patterns that depend on reading direction. Use `--rtl=full` to restrict matches. Check icons, charts, and motion in the rendered layout.

## Workflow

### Step 1 — Analyze User Requirements

- **Product and audience** — Identify the primary task, users, and usage context.
- **Visual direction** — Start from existing patterns, brand constraints, and the desired tone.
- **Stack** — Check the project's actual framework, version, and target platform before selecting a stack.

### Step 2 — Generate a Design System

Use `--design-system` when the task needs a coherent product-wide visual direction. For a targeted issue, go directly to Step 3 or Step 4.

This mode combines product, style, color, landing page, and typography matches with reasoning rules. Review the proposed pattern, palette, typography, effects, and anti-patterns before adopting them.

```bash
python "<skill-dir>/scripts/search.py" "beauty spa wellness service" --design-system -p "Serenity Spa"
```

#### Save a Master and Page Overrides

Use `--persist` and `--preview` only for authorized outputs. Set `--output-dir` to the absolute project root.

```bash
python "<skill-dir>/scripts/search.py" "beauty spa wellness service" --design-system --persist -p "Serenity Spa" --output-dir "<project-root>"
```

Generated files live under `design-system/<project-slug>/` in the chosen output directory. Read `MASTER.md` for global decisions. Add `--page "dashboard"` with `--persist` to create `pages/dashboard.md`. Only explicit page differences override the master.

Existing files are skipped individually. Check which files were created and reconcile new output with any existing master. Read the affected files and obtain explicit authorization before using `--force` to overwrite them.

#### Preview the Design

Add `--preview` to render the current recommendation as HTML.

```bash
python "<skill-dir>/scripts/search.py" "beauty spa wellness service" --design-system --persist --preview -p "Serenity Spa" --output-dir "<project-root>"
```

With `--persist`, `preview.html` goes beside the master. Otherwise it goes in `--output-dir` or a temporary file. Opening the preview may request Google Fonts. Set `--lang` for the language tag, `--direction` for text direction, and `--ui-direction` for the surrounding interface. Both direction options accept `ltr` or `rtl`.

#### Export Design Tokens

Use `--tokens` with `--design-system` to print the resolved palette and fonts.

```bash
python "<skill-dir>/scripts/search.py" "beauty spa wellness service" --design-system --tokens dtcg
python "<skill-dir>/scripts/search.py" "beauty spa wellness service" --design-system --tokens css
```

- `dtcg` prints DTCG-style JSON with `$value`, `$type`, and semantic aliases. Check compatibility with the target token processor.
- `css` prints `:root` custom properties such as `--color-primary` and `--font-heading`.
- With `--persist`, either format saves `tokens.json` beside the master. The CSS option also saves `tokens.css`. Tokens apply to the whole design, including the selected color mode.

#### Tune the Design

Add any combination of these optional controls to `--design-system`. Each accepts an integer from 1 to 10.

| Dial         | Low (1–3)                 | Mid (4–7)                      | High (8–10)                                 |
| ------------ | ------------------------- | ------------------------------ | ------------------------------------------- |
| `--variance` | Centered, minimal         | Balanced, modern               | Bold, asymmetric                            |
| `--motion`   | Subtle micro-interactions | Standard scroll/stagger motion | Complex choreography (pin, Flip, SplitText) |
| `--density`  | Spacious (4–96 px)        | Standard (4–64 px)             | Dense (2–32 px)                             |

- `--motion` searches for a GSAP example in the requested intensity tier. Adapt it to the framework and reduced-motion preference.
- `--density` sets the spacing scale. An internal-tool query or a value of at least 7 also favors an app shell and filters blur-heavy styles.

```bash
python "<skill-dir>/scripts/search.py" "internal analytics dashboard" --design-system --variance 8 --motion 7 --density 8 -p "Ops Console"
```

### Step 3 — Search a Specific Domain

Use `--domain` to focus on a single concern. Domain and stack searches accept `-n` for 1–20 results (default 3) and `--full` for untruncated text.

```bash
python "<skill-dir>/scripts/search.py" "badge chip label wraps" --domain ux
```

| Need                            | Domain             | Example                                               |
| ------------------------------- | ------------------ | ----------------------------------------------------- |
| Product type patterns           | `product`          | `"entertainment social" --domain product`             |
| More style options              | `style`            | `"glassmorphism dark" --domain style`                 |
| Color palettes                  | `color`            | `"entertainment vibrant" --domain color`              |
| Font pairings                   | `typography`       | `"playful modern" --domain typography`                |
| Individual Google Fonts         | `google-fonts`     | `"sans serif popular variable" --domain google-fonts` |
| Chart recommendations           | `chart`            | `"real-time dashboard" --domain chart`                |
| UX best practices               | `ux`               | `"error summary validation" --domain ux`              |
| Landing page structure          | `landing`          | `"hero social-proof" --domain landing`                |
| Icon recommendations            | `icons`            | `"decorative icon aria hidden" --domain icons`        |
| GSAP animation presets          | `gsap`             | `"scroll reveal stagger" --domain gsap`               |
| React/Next.js performance       | `react`            | `"rerender memo list" --domain react`                 |
| App/native interface guidelines | `web`              | `"accessibilityLabel touch safe-areas" --domain web`  |
| RTL compatibility               | `style`, `product` | `"dashboard" --domain style --rtl=full`               |

Without an explicit mode the tool infers a domain. If terms overlap, choose it directly, for example `typography` for font pairings or `google-fonts` for individual families.

### Step 4 — Check Stack Guidelines

Run a separate query for the detected stack. Do not combine `--domain` with `--stack` or `--design-system`. The generator ignores `--stack`.

```bash
python "<skill-dir>/scripts/search.py" "chip badge overflow nowrap" --stack html-tailwind
```

**Available stacks:** `react`, `nextjs`, `vue`, `svelte`, `astro`, `nuxtjs`, `nuxt-ui`, `angular`, `laravel`, `swiftui`, `react-native`, `flutter`, `jetpack-compose`, `html-tailwind`, `shadcn`, `threejs`, `javafx`, `wpf`, `winui`, `avalonia`, `uno`, `uwp`, and `pyside6-qss`.

## Example Workflow

For a new AI search homepage built with Next.js, start with the overall direction and then check the relevant UX and implementation details.

```bash
# Step 2: design system
python "<skill-dir>/scripts/search.py" "AI search tool modern minimal" --design-system -p "AI Search"

# Step 3: supplement
python "<skill-dir>/scripts/search.py" "keyboard focus modal" --domain ux

# Step 4: stack guidelines
python "<skill-dir>/scripts/search.py" "suspense streaming bundle" --stack nextjs
```

## Output and Verification

Use `-f ascii` (default) or `-f markdown` for readable design recommendations. Use `--json` for structured results. In design mode, JSON includes the raw design, persistence status, and any requested preview or tokens.

Test relevant states, keyboard and touch interaction, text scaling, and supported themes. For native mobile UI, apply the [pre-delivery checklist](references/pro-rules.md#pre-delivery-checklist). Report what you verified and any remaining limitations.
