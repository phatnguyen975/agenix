# Design and Demonstrate the Web Interface

## Inputs and Applicability

Run `architecture ui` after stack approval for projects with a web interface (`web-frontend` or `full-stack`). Read the product language from root `AGENTS.md`, user journeys, supported browsers and targets, client architecture and accessibility goals; require `architecture data` first only when shared UI interactions depend on persistence decisions. Skip this step for projects without a web interface.

## Method

1. **Settle the visual direction.** Run [UI/UX Pro Max](../../../toolkits/web/ui-ux-pro-max/SKILL.md) (`--design-system` or targeted `--domain` searches) to gather grounded palette, typography, layout and UX options for the product's audience and domain. Apply [Frontend Design](../../../toolkits/web/frontend-design/SKILL.md) to evaluate those options against product identity, real content and primary tasks. Present the recommended direction (and viable alternatives with trade-offs) and wait for user confirmation before specifying the design system or building the demo; preserve existing approved choices on amendments unless a redesign is requested.
2. **Specify the design system.** Apply [Design System](../../../toolkits/web/design-system/SKILL.md) to translate the confirmed visual direction into semantic design tokens, supported themes, shared component specifications (distinguishing caller-chosen variants from runtime states), interaction and keyboard/ARIA rules and mobile-first responsive breakpoints. Render `docs/blueprint/ui-design/README.md` with the [UI design template](../assets/ui-design-template.md), reserving feature-specific screens and acceptance flows for `spec ui`.
3. **Build a replayable demo.** Create a standalone static demonstration alongside `docs/blueprint/ui-design/README.md` using realistic synthetic content in the product language, independent of live services, personal data and production packages:

| Path                                 | Purpose                                                                                                            |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------ |
| `index.html`, `styles.css`, `app.js` | Render the tokens, themes, responsive shell and shared components with scenario selection, interaction and reset.  |
| `assets/`                            | Store any local fonts, icons or images required for deterministic offline replay.                                  |
| `data/scenarios.json`                | Define each scenario's stable ID, title, fixture path, user actions, expected visible states and reset behavior.   |
| `data/fixtures/<fixture>.json`       | Supply deterministic fixture data, reusing validated contract examples when available and isolating invalid cases. |

Serve `docs/blueprint/ui-design/` over local HTTP and resolve all assets and fixtures relative to `index.html`. Ensure switching or resetting a scenario restores its initial state cleanly.

## Outputs and Checks

1. **Replay in real browsers.** Start the local HTTP server and use [Playwright CLI](../../../toolkits/web/playwright-cli/SKILL.md) (or another approved browser tool) to replay every scenario in target browsers across mobile and desktop viewports and supported themes. Exercise loading, empty, error, recovery and success states, verify reset restores the initial state, store raw snapshots and screenshots under `.agenix/evidence/architecture-ui/` (never committing private evidence) and stop the local server when finished. Never claim browser checks passed if replay could not run; report the blocker and pause approval.
2. **Audit accessibility and visual quality.** Apply [Accessibility](../../../toolkits/web/accessibility/SKILL.md) to check WCAG 2.2 roles, accessible names, states, keyboard navigation, visible focus order, contrast, 200% zoom reflow, touch targets and reduced motion. Inspect screenshots across viewports for missing assets, hierarchy, clipping, overflow and long or translated labels, and check applicable performance budgets.
3. **Reconcile evidence and obtain approval.** Fix discrepancies between the demo and `docs/blueprint/ui-design/README.md` and rerun affected checks. Record the tested revision, themes, browsers, viewports, scenarios, observed results and residual limitations in `docs/blueprint/ui-design/README.md`. Present the README, local demo access, replay evidence (including verified screenshots) and any visual or UX judgments requiring human review, then wait for approval before finalizing approval metadata.

## Next Action

After approval, recommend `architecture data` if owned persistence still needs design; otherwise recommend `architecture conventions`. Retain the approved demo at its approved revision as design history and verify future implementation changes on the actual frontend.
