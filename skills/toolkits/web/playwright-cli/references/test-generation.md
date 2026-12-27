# Playwright Test Generation

Plan independent scenarios, generate tests from real interactions, and diagnose failures against the approved behavior. Use only the stages requested. See [running and debugging tests](playwright-tests.md) for the debug session workflow.

## 0. How generation works

Many interaction commands print equivalent Playwright code. Review generated locators, replace sensitive values with fixture data, and add assertions before saving a test.

```bash
# Start a session
playwright-cli open https://example.com/login

# Take a snapshot to see elements
playwright-cli snapshot
# Output shows: e1 [textbox "Email"], e2 [textbox "Password"], e3 [button "Sign In"]

# Fill form fields - generates code automatically
playwright-cli fill e1 "user@example.com"
# Ran Playwright code:
# await page.getByRole('textbox', { name: 'Email' }).fill('user@example.com');

playwright-cli fill e2 "password123"
# Ran Playwright code:
# await page.getByLabel('Password').fill('password123');

playwright-cli click e3
# Ran Playwright code:
# await page.getByRole('button', { name: 'Sign In' }).click();
```

### Building a test file

Collect the generated code into a Playwright test:

```typescript
import { test, expect } from "@playwright/test";

test("login flow", async ({ page }) => {
  // Generated code from playwright-cli session:
  await page.goto("https://example.com/login");
  await page.getByRole("textbox", { name: "Email" }).fill("user@example.com");
  await page.getByLabel("Password").fill("password123");
  await page.getByRole("button", { name: "Sign In" }).click();

  // Add assertions
  await expect(page).toHaveURL(/.*dashboard/);
});
```

### Use semantic locators

The generated code uses role-based locators when possible, which are more resilient:

```typescript
// Generated (good - semantic)
await page.getByRole("button", { name: "Submit" }).click();

// Avoid (fragile - CSS selectors)
await page.locator("#submit-btn").click();
```

### Explore before recording

Take snapshots to understand the page structure before recording actions:

```bash
playwright-cli open https://example.com
playwright-cli snapshot
# Review the element structure
playwright-cli click e5
```

### Add assertions manually

Generated code captures actions but not assertions. Add expectations in your test using one of the recommended matchers:

- `toBeVisible()` — element is rendered and visible
- `toHaveText(text)` — element text content matches
- `toHaveValue(value) / toBeEmpty()` — input/select value matches
- `toBeChecked() / not.toBeChecked()` — checkbox state matches
- `toMatchAriaSnapshot(snapshot)` — page (or locator) matches a partial accessibility snapshot

Use `playwright-cli generate-locator <target>` to propose a locator. Compare snapshot or eval results with the expected outcome from the requirements. Prefer [auto-retrying assertions](https://playwright.dev/docs/test-assertions).

When asserting text content, make sure that generated locator does not contain text from the element itself. `getByTestId()` or `getByLabel()` usually work well with asserting text. When locator is text-based, prefer `toBeVisible()` instead.

Snapshot to be matched does not have to contain all the information - only capture what's necessary for the assertion. You can use regular expressions for unstable values.

```bash
# Get a stable locator for an element ref to use in the assertion
playwright-cli --raw generate-locator e5
# getByRole('button', { name: 'Submit' })

# Capture expected text content for toHaveText
playwright-cli --raw eval "el => el.textContent" e5

# Capture expected input value for toHaveValue/toBeEmpty
playwright-cli --raw eval "el => el.value" e5

# Capture expected aria snapshot for toMatchAriaSnapshot/toBeChecked
# (whole page, or use a ref to scope to a region)
playwright-cli --raw snapshot
playwright-cli --raw snapshot e5
```

```typescript
// Generated action
await page.getByRole("button", { name: "Submit" }).click();

// Manual assertions using the outputs above:
await expect(page.getByRole("alert")).toHaveText("Success");
await expect(page.getByTestId("main-header")).toHaveText("Welcome, user");
await expect(page.getByRole("textbox", { name: "Email" })).toHaveValue(
  "user@example.com",
);
await expect(
  page.getByRole("checkbox", { name: "Enable notifications" }),
).toBeChecked();

// toMatchAriaSnapshot on the whole page, finds a matching region
await expect(page).toMatchAriaSnapshot(`
  - heading "Welcome, user"
  - link /\\d+ new messages?/
  - button "Sign out"
`);

// toMatchAriaSnapshot scoped to a region
await expect(page.getByRole("navigation")).toMatchAriaSnapshot(`
  - link "Home"
  - link /\\d+ new messages?/
  - link "Profile"
`);
```

## 1. Planning

Use the requested format and project conventions for the test plan. The paths and naming patterns below are examples.

### 1.1 Prerequisite: workspace

Check the workspace has Playwright installed before anything else:

```bash
# Check the installed runner and available options
npx --no-install playwright --version
npx --no-install playwright test --help
```

Inspect the project configuration and fixtures. If setup is missing, report the dependency or initialize it only when requested.

### 1.2 Prerequisite: seed test

A **seed test** establishes the starting state for a scenario, including navigation, authentication, and feature flags. With `--debug=cli`, pause before the final check so the page stays open for exploration.

Minimum viable seed:

```ts
// tests/seed.spec.ts
import { test, expect } from "@playwright/test";

test("seed", async ({ page }) => {
  await page.goto("https://example.com/");
  await expect(
    page.getByRole("heading", { name: "Example Domain" }),
  ).toBeVisible();
});
```

Preferred — push navigation into a fixture so scenario tests reuse it:

```ts
// tests/fixtures.ts
import { test as baseTest } from "@playwright/test";
export { expect } from "@playwright/test";

export const test = baseTest.extend({
  page: async ({ page }, use) => {
    await page.goto("https://example.com/");
    await use(page);
  },
});
```

```ts
// tests/seed.spec.ts
import { test, expect } from "./fixtures";

test("seed", async ({ page }) => {
  await expect(
    page.getByRole("heading", { name: "Example Domain" }),
  ).toBeVisible();
});
```

Reuse existing setup where possible. Create a seed only when authoring tests is in scope.

### 1.3 Explore the app

Launch the app via the seed in the background and attach:

```bash
PLAYWRIGHT_HTML_OPEN=never npx playwright test tests/seed.spec.ts --debug=cli
# wait for "Debugging Instructions" and the session name tw-XXXX
playwright-cli attach tw-XXXX
```

Use the session printed by `attach` for every command. Step through setup and inspect the page before the test finishes.

```bash
playwright-cli -s=tw-XXXX step-over
playwright-cli -s=tw-XXXX snapshot
playwright-cli -s=tw-XXXX click e5
playwright-cli -s=tw-XXXX eval "location.href"
```

Map out:

- Interactive surfaces (forms, buttons, lists, filters, modals).
- Primary user journeys end-to-end.
- Edge cases: empty states, validation errors, very long input, boundary values.
- Persistence: reload, local/session storage, URL fragments.
- Navigation: which controls change the URL, back/forward behavior.

Preserve the test setup during exploration. Detach and stop any remaining debug run when finished.

### 1.4 Write the spec file

Example plan for `specs/<feature>.plan.md`:

```markdown
# <Feature> Test Plan

## Application Overview

<One paragraph describing what the feature does and why it matters.>

## Test Scenarios

### 1. <Group Name>

**Seed:** `tests/seed.spec.ts`

#### 1.1. <kebab-case-scenario-name>

**File:** `tests/<group>/<kebab-case-scenario-name>.spec.ts`

**Steps:**

1. <Concrete user step>

   - expect: <observable outcome>

   - expect: <another observable outcome>

2. <Next step> - expect: <outcome>

#### 1.2. <next-scenario>

...

### 2. <Next Group>

**Seed:** `tests/seed.spec.ts`
...
```

Guidelines:

- Each scenario is independent and starts from the seed's fresh state — never chain scenarios.
- Follow the project naming convention. In this example, `should-add-single-todo` maps to `should-add-single-todo.spec.ts`.
- Cover happy path, edge cases, validation, negative flows, persistence.
- Describe steps from the user's perspective, such as "Type 'Buy milk' into the input."
- Put observable outcomes in `- expect:` bullets; each becomes an assertion during generation.

## 2. Generation

Generate tests for the selected scenarios using the project fixtures and conventions.

### 2.1 Inputs

- **Spec file**, e.g. `specs/basic-operations.plan.md`.
- **Target**: either a single scenario (e.g. `1.2`), a whole group (`1`), or all.
- **Seed file**, read from the `**Seed:**` line of the scenario's group.

### 2.2 Generate one scenario

Start a fresh seed run for each scenario. Run the test in the background and wait for the session name before attaching.

```bash
PLAYWRIGHT_HTML_OPEN=never npx playwright test tests/seed.spec.ts --debug=cli
playwright-cli attach tw-XXXX
playwright-cli -s=tw-XXXX step-over
```

Walk the scenario with the seed setup in place. If an observed outcome contradicts the spec, record the discrepancy and check the requirements before changing expectations. Review the emitted actions as you go.

```bash
playwright-cli -s=tw-XXXX snapshot
playwright-cli -s=tw-XXXX fill e3 "John Doe"
playwright-cli -s=tw-XXXX fill e4 "TestPassword"
playwright-cli -s=tw-XXXX press Enter
```

For each `- expect:` bullet, add an explicit assertion. See [How generation works](#0-how-generation-works) for details.

Write the test at the path given in the spec. This example assumes the shared fixture opens the sign-in page.

```ts
// spec: specs/basic-operations.plan.md
// seed: tests/seed.spec.ts
import { test, expect } from "./fixtures";

test.describe("Signing in and out", () => {
  test("should sign in", async ({ page }) => {
    // 1. Navigate to the application
    // (handled by the seed fixture)

    // 2. Type 'John Doe' into the username field
    await page.getByRole("textbox", { name: "username" }).fill("John Doe");

    // 3. Type password
    await page.getByLabel("Password").fill("TestPassword");

    // 4. Press Enter to submit
    await page.getByLabel("Password").press("Enter");

    await expect(page.getByRole("heading")).toContainText("Welcome, John Doe!");
  });
});
```

Use the project test layout and fixture imports. Keep scenario identifiers traceable to the plan. Detach from the session and stop any remaining background run.

### 2.3 Generate multiple scenarios

Repeat the generation steps for each selected scenario. Finish the current debug run before reusing its session name or test data.

### 2.4 Run generated tests

After generation, run the new tests once:

```bash
PLAYWRIGHT_HTML_OPEN=never npx playwright test tests/login.spec.ts
```

Any failure goes to Section 3.

## 3. Diagnose and repair failures

Identify the cause before changing the test or its expected outcome.

### 3.1 Find failing tests

```bash
PLAYWRIGHT_HTML_OPEN=never npx playwright test
```

Record the list of failing `<file>:<line>` entries and process them one at a time. Do not attempt parallel fixes — shared state and the single CLI session make that fragile.

### 3.2 Debug one failure

Run the single failing test in debug mode in the background, then attach:

```bash
PLAYWRIGHT_HTML_OPEN=never npx playwright test tests/login.spec.ts:10 --debug=cli
# wait for "Debugging Instructions" and the tw-XXXX session name
playwright-cli attach tw-XXXX
```

The test is paused at the start. Step forward until just before the failing action or assertion, then diagnose:

```bash
playwright-cli -s=tw-XXXX snapshot                # did the element change / move / rename?
playwright-cli -s=tw-XXXX console                 # app-side errors?
playwright-cli -s=tw-XXXX requests                # failed request? wrong payload?
```

Common causes: selector drift, new wrapper element, label/ARIA rename, timing (transition, async load), assertion text updated in the app, test data leaking between runs.

Rehearse the correction in the selected session. Review the generated code before using it.

### 3.3 Verify the correction

- For a test defect, correct the locator, setup, or assertion while preserving the intended behavior. Avoid fixed sleeps and `networkidle` as readiness checks.
- For a product regression, keep the failing assertion and report the expected and actual outcomes. Fix the product only within scope.
- For an approved behavior change, align the scenario and test with the updated requirements. If intent is unclear, identify the conflicting evidence and ask for clarification before changing expectations.

Stop the debug run. Rerun the affected test normally, then relevant neighboring tests. Report remaining failures and any checks that could not run.

## Cross-references

| For...                                         | See                                            |
| ---------------------------------------------- | ---------------------------------------------- |
| `--debug=cli` / attach mechanics               | [playwright-tests.md](playwright-tests.md)     |
| Mocking requests during exploration/generation | [request-mocking.md](request-mocking.md)       |
| Managing the CLI browser session               | [session-management.md](session-management.md) |
