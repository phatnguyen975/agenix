# UI Prototype: <Feature Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this prototype>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

<Replace placeholders with confirmed feature UI decisions, keep two trailing spaces on
each metadata line except the last, omit inapplicable sections, tables or bullets and
remove all angle-bracket authoring instructions when rendering. Route shared design
system changes to architecture ui.>

## Scope and Design Basis

<State the user goal, participating roles, scope exclusions and simulated boundaries
for this prototype. Link the governing scenarios in ../spec.md, shared rules in
../../../blueprint/ui-design/README.md and applicable interface, data or inherited
feature-flow documents at their source.>

## Screens and Flows

<Map each user action to its destination or observable result, grouping rows under H3
journeys only when a feature has several distinct flows. For entry and exit across
features, link the adjacent flow and specify what the stub receives or returns,
including any context that must survive the transition.>

| Screen or Route | Entry Condition | User Action | Destination or Result | Criteria |
| --------------- | --------------- | ----------- | --------------------- | -------- |
| <View>          | <Initial state> | <Action>    | <Next view or effect> | <AC IDs> |

## Runtime States

<Describe relevant loading, empty, success, validation, permission denial, failure and
recovery states. Include visible copy, available actions and what persists after retry,
cancellation or navigation. Omit this section if the flow table already covers every
state.>

| Screen or Route | State and Trigger | Visible Response | Recovery or Next Action | Criteria |
| --------------- | ----------------- | ---------------- | ----------------------- | -------- |
| <View>          | <State and cause> | <UI feedback>    | <Action and result>     | <AC IDs> |

## Feature Components and Accessibility

<Specify feature-specific component composition, layout or responsive behavior,
accessible names, keyboard behavior, focus movement and live-region announcements,
linking the affected screens and criteria. Reuse shared tokens and components from
../../../blueprint/ui-design/README.md and omit this section when shared guidance
covers all interactions.>

## Prototype and Replay

<Document how to run and verify the standalone static prototype in this directory
before approval, loading fixtures relative to index.html and keeping the prototype
independent of live services, personal data and production packages.>

- **Prototype Files:** <Relative links to index.html and data/scenarios.json>
- **Local Server:** <Command run from this ui-prototype/ directory and local HTTP URL>
- **Replay and Reset:** <How to select scenario IDs, switch themes if supported, trigger
  states and restore the initial data and UI state>

<Record the tested revision, verified themes, required human judgments and observed
browser verification results, distinguishing real browser observations from simulated
integrations.>

| Browser and Viewport | Scenarios | Criteria | States Verified      | Result and Gaps    |
| -------------------- | --------- | -------- | -------------------- | ------------------ |
| <Browser and size>   | <IDs>     | <AC IDs> | <Verified UI states> | <Outcome and gaps> |
