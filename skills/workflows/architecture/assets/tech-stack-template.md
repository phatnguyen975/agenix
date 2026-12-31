# Technology Stack: <Project Name>

> **Status:** <Review state of this revision, such as Draft or Approved>  
> **Owner:** <Person or role accountable for maintaining this document>  
> **Revision:** <Current document revision under the project convention>  
> **Last Updated:** <Date this revision was last updated, YYYY-MM-DD>

<Replace placeholders with confirmed project choices, keep two trailing spaces on each
metadata line except the last, omit inapplicable sections or tables and remove all
angle-bracket authoring instructions when rendering.>

## Design Basis

<Summarize the supported targets, product boundaries and binding technical, security,
operational or maintenance constraints that drive technology selection. Link the
governing design inputs (docs/PRD.md, docs/blueprint/domain-model.md and
docs/blueprint/system-design.md when applicable).>

## Client Architecture

<Omit this section when the project has no web client or when system-design.md already
covers all client decisions. For frontend-only projects, complete the full client
architecture here before selecting dependent libraries. Cover runtime and rendering
(CSR, SSR, SSG or islands), entry boundaries, routing and route protection, state
ownership (local, shared and server-cache), browser storage usage and limits, client
security boundaries (auth, session, CSP, CORS and sanitization) and consumed external
integrations with pinned contract revisions and provider assumptions.>

## Technology Choices

<Group choices by release unit or shared scope, repeating the H3 block per unit; omit the
H3 heading when one table covers the repository. Cover applicable languages, runtimes,
frameworks, build and packaging tools, persistence, messaging, caching, observability and
mandated testing or static-check tools. State exact versions or supported ranges, where
they are pinned and primary sources or ADR links.>

### <Release Unit or Shared Scope>

| Area   | Technology        | Version                      | Rationale and Source       |
| ------ | ----------------- | ---------------------------- | -------------------------- |
| <Role> | <Tool or package> | <Supported version or range> | <Driver and source or ADR> |

## Runtime Services and Hosting

<Omit this section for libraries, CLIs or static clients that operate no runtime services
or managed infrastructure. Distinguish self-hosted processes or containers (image with
approved tag or digest) from managed services (provider and engine policy). Keep secrets
and credentials out.>

| Service   | Environment   | Hosting or Image                      | Notes and Limits                     |
| --------- | ------------- | ------------------------------------- | ------------------------------------ |
| <Service> | <Environment> | <Managed service or image tag/digest> | <Upgrade owner, recovery and limits> |

## Compatibility and Maintenance

<Summarize cross-unit, OS, browser and CI-vs-runtime version constraints and support or
upgrade windows. Clearly distinguish compatibility verified from primary sources from
assumptions still awaiting installation or runtime trials in scaffold. Link related ADRs
and note accepted risks, deferred choices and triggers for revisiting a choice.
Omit any point that does not apply.>
