# Prototype Feature Interactions

## Inputs and Applicability

Run `spec <feature-id> ui` for a feature with web interactions after approval of behavior and applicable interfaces, requiring `data` first only when an unresolved data decision affects the interaction. Read `docs/features/<feature-id>/spec.md`, the product language from root `AGENTS.md`, `docs/blueprint/ui-design/README.md`, applicable UI and security conventions, contracts, data decisions and adjacent feature flows.

## Method

1. **Map the journey.** Apply [Frontend Design](../../../toolkits/web/frontend-design/SKILL.md) to turn approved scenarios into screens, actions, transitions and observable states tied to `AC-*` IDs, reusing the approved visual language, product language, components, themes and responsive rules. Use [UI/UX Pro Max](../../../toolkits/web/ui-ux-pro-max/SKILL.md) for open interaction choices and [Design System](../../../toolkits/web/design-system/SKILL.md) for component gaps, resolving open feature interaction trade-offs with the human before building and routing shared design changes to `architecture ui` before relying on them.
2. **Build an independent prototype.** Create `docs/features/<feature-id>/ui-prototype/` with `index.html`, `styles.css`, `app.js` and local `assets/` using realistic synthetic content in the product language. Simulate entry from and exit to other features with explicit stubs or scenarios, keeping all runtime resources inside this directory and independent of live services, private data and production packages.
3. **Make scenarios repeatable.** Define stable scenario IDs, criterion IDs, fixture paths, actions, expected states and reset behavior in `data/scenarios.json`. Store synthetic inputs under `data/fixtures/`, reusing validated contract examples for payloads and isolating intentionally invalid cases; load fixtures relative to `index.html` and make reset restore the initial data and UI state.
4. **Document feature decisions.** Render `docs/features/<feature-id>/ui-prototype/README.md` from the [UI prototype template](../assets/ui-prototype-template.md), keeping its replay instructions and results table. Link shared guidance and adjacent features, identify simulated boundaries and describe only the behavior, states and layout decisions specific to this feature.

## Outputs and Checks

1. **Replay in real browsers.** Validate the manifest, fixtures and their references to `AC-*` IDs, then serve only `docs/features/<feature-id>/ui-prototype/` over local HTTP. Use [Playwright CLI](../../../toolkits/web/playwright-cli/SKILL.md) or an approved alternative to exercise each scenario across target browsers, mobile and desktop viewports and supported themes, verifying entry, exit, applicable loading, empty, success, error and recovery states plus clean reset. Never claim browser checks passed if replay could not run; report the blocker and pause approval.
2. **Check accessibility and layout.** Apply [Accessibility](../../../toolkits/web/accessibility/SKILL.md) to WCAG 2.2 roles, accessible names, keyboard navigation, focus order, contrast, 200% zoom reflow, touch targets, reduced motion and error feedback, and verify semantic token and component alignment against `docs/blueprint/ui-design/README.md`. Inspect screenshots at layout breakpoints for clipped controls, missing assets and unreadable wrapping, correcting discrepancies and repeating affected checks.
3. **Record evidence and request approval.** Save raw snapshots and screenshots in the [private workspace](../../../../references/project-content.md#private-workspace) under `.agenix/evidence/<feature-id>-spec-ui/` (never committing private evidence) and stop the local server afterward, including on failure. Record the tested revision, verified themes, results and gaps in `ui-prototype/README.md`, then present the README, local prototype access, replay evidence (including verified screenshots) and any visual or UX judgments requiring human review.

## Next Action

Recommend `spec <feature-id> data` if data impact still needs approval; otherwise complete the [final applicable step](../SKILL.md#final-applicable-step). Retain the approved prototype at its approved revision as design history and verify future implementation changes on the actual frontend.
