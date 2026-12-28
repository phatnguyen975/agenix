---
name: react-testing
description: React component testing with React Testing Library, Vitest/Jest, MSW for network mocking, accessibility assertions with axe, and the decision boundary between component tests and Playwright/Cypress end-to-end runs. Use when writing or fixing tests for React components, hooks, or pages.
license: MIT
metadata:
  author: affaan-m
---

# React Testing

Use React Testing Library (RTL) to verify how components respond to user actions and how custom hooks expose state and behavior.

## When to Activate

- Write, debug, or review tests for React components, hooks, or pages.
- Add coverage to legacy components or migrate from Enzyme to RTL.
- Set up a React test harness with providers, network mocks, or accessibility checks.
- Decide whether a behavior needs a simulated DOM, a real browser, or an end-to-end (E2E) test.

## Core Principle

Start with an observable outcome. For example, saving a form should send the entered values and show confirmation.

- Render with the providers the behavior depends on, using fresh state for each test.
- Interact through accessible roles and labels with `userEvent`.
- Assert visible output and observable effects such as callbacks or requests.
- Avoid inspecting component state, child props, hook calls, render counts, or incidental DOM structure.

## Test Setup

Use the project's runner and DOM environment. The examples use Vitest with jsdom, RTL, and `user-event` v14. Import test APIs from `vitest` and rendering and query helpers from `@testing-library/react`. Substitute the project's components, hooks, and data.

For Vitest without globals, register DOM matchers and cleanup once in the test setup if the project has not already done so.

```ts
import "@testing-library/jest-dom/vitest";
import { cleanup } from "@testing-library/react";
import { afterEach } from "vitest";

afterEach(cleanup);
```

For Jest with globals, use `@testing-library/jest-dom` and `jest.fn()` in place of `vi.fn()`. RTL registers cleanup automatically when a global `afterEach` is available.

## Query Priority

1. Prefer `getByRole` with an accessible name. Use `getByLabelText` for labeled fields, especially password inputs.
2. Match visible text or displayed values when they identify the content. Use alt text for images. Placeholders and titles are weaker signals.
3. Reserve `getByTestId` for elements without a meaningful user-facing identifier.

```tsx
// Select a control by role and accessible name.
screen.getByRole("button", { name: /save/i });

// Select a field by its label.
screen.getByLabelText("Email");

// Fall back to a test ID only when needed.
screen.getByTestId("save-btn");
```

Choose the query by timing and expected count.

- `getBy*` requires exactly one match now.
- `queryBy*` returns `null` for no match and throws for multiple matches. Use it to assert absence.
- `findBy*` retries until exactly one match appears or the timeout expires. Await the result.
- Use `*AllBy*` for collections and `within(element)` to scope repeated controls to a specific region.

## User Interaction with `userEvent`

```tsx
import userEvent from "@testing-library/user-event";

test("submits the form", async () => {
  const user = userEvent.setup();
  const onSubmit = vi.fn();
  render(<UserForm onSubmit={onSubmit} />);

  await user.type(screen.getByLabelText("Email"), "user@example.com");
  await user.click(screen.getByRole("button", { name: /save/i }));

  expect(onSubmit).toHaveBeenCalledWith({ email: "user@example.com" });
});
```

- Call `userEvent.setup()` once per test before rendering. Await each interaction.
- Prefer `userEvent` for realistic event sequences. Use `fireEvent` for a specific event that `userEvent` cannot simulate.

## Async Patterns

Choose the pattern that matches the expected change. These examples are independent.

```tsx
// Wait for content to appear.
expect(await screen.findByText("Loaded")).toBeVisible();

// Retry an assertion about a side effect.
await waitFor(() => expect(saveSpy).toHaveBeenCalled());

// Wait for removal when the element is currently present.
await waitForElementToBeRemoved(screen.getByText("Loading"));
```

Keep interactions outside `waitFor`. Its callback may run repeatedly and must throw or reject to trigger a retry. If the element may already be gone, use `queryBy*` with a negative assertion inside `waitFor`. Avoid fixed delays.

## Network Mocking with MSW

Mock Service Worker (MSW) intercepts requests so the component exercises its real HTTP client. A mocked response cannot verify the live service.

### Setup

For MSW v2 in Node with jsdom, register these hooks once. Match the application's request URL and method. Relative handler paths match the jsdom origin. Use an absolute URL for Node's native `fetch`.

```ts
import { setupServer } from "msw/node";
import { http, HttpResponse } from "msw";
import { beforeAll, afterEach, afterAll } from "vitest";

export const handlers = [
  http.get("/api/users/:id", ({ params }) =>
    HttpResponse.json({ id: params.id, name: "Alice" }),
  ),
  http.post("/api/users", () =>
    HttpResponse.json({ id: "new-id" }, { status: 201 }),
  ),
];

export const server = setupServer(...handlers);

beforeAll(() => server.listen({ onUnhandledRequest: "error" }));
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

Use `onUnhandledRequest: "error"` to block unexpected requests. An application can catch the resulting error, so assert request details when they matter. Reset per-test overrides and avoid concurrent tests that share mutable handlers.

### Per-Test Override

```tsx
test("renders error on 500", async () => {
  const requested = vi.fn();
  server.use(
    http.get("/api/users/:id", ({ params }) => {
      requested(params.id);
      return new HttpResponse(null, { status: 500 });
    }),
  );

  renderWithProviders(<UserPage id="1" />);

  expect(await screen.findByText(/something went wrong/i)).toBeVisible();
  expect(requested).toHaveBeenCalledWith("1");
});
```

## Provider Wrapping

Include only the providers the component needs. For TanStack Query, create a fresh client per test and keep it stable across rerenders. Disable retries for predictable error tests unless retry behavior is under test.

```tsx
import { render, type RenderOptions } from "@testing-library/react";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";

function createWrapper() {
  const queryClient = new QueryClient({
    defaultOptions: { queries: { retry: false } },
  });

  return function Wrapper({ children }: { children: React.ReactNode }) {
    return (
      <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>
    );
  };
}

export function renderWithProviders(
  ui: React.ReactElement,
  options?: Omit<RenderOptions, "wrapper">,
) {
  return render(ui, { ...options, wrapper: createWrapper() });
}
```

## Custom Hook Testing

Prefer a component test when the behavior is visible in the UI. Use `renderHook` for a reusable hook's public API. Wrap direct state updates in `await act(...)`. RTL already wraps rendering and standard interactions.

```tsx
import { renderHook, act } from "@testing-library/react";

test("useCounter increments and decrements", async () => {
  const { result } = renderHook(() => useCounter(0));

  expect(result.current.count).toBe(0);

  await act(async () => {
    result.current.increment();
  });
  expect(result.current.count).toBe(1);

  await act(async () => {
    result.current.decrement();
  });
  expect(result.current.count).toBe(0);
});

test("useCounter accepts initial value", () => {
  const { result } = renderHook(() => useCounter(10));
  expect(result.current.count).toBe(10);
});

test("useUser fetches user data", async () => {
  const { result } = renderHook(() => useUser("1"), {
    wrapper: createWrapper(),
  });

  await waitFor(() => expect(result.current.isSuccess).toBe(true));
  expect(result.current.data).toEqual({ id: "1", name: "Alice" });
});
```

## Accessibility Assertions

Use role and name queries throughout the suite. Test keyboard interactions, focus changes, and error messages where relevant. Run axe on meaningful states, including open dialogs or invalid forms.

```tsx
import { axe } from "jest-axe";

test("UserCard passes automated accessibility checks", async () => {
  const { container } = render(<UserCard user={mockUser} />);
  const { violations } = await axe(container);
  expect(violations).toEqual([]);
});
```

Scan `baseElement` when content renders in a portal outside `container`. Axe can flag missing labels, invalid ARIA, and missing alt text. Color contrast requires a real browser. Automated checks alone cannot establish accessibility.

## Snapshot Tests

Prefer explicit assertions for user-visible behavior. Keep snapshots small, stable, and easy to review, such as a serialized value or a focused markup fragment. Review each diff before updating it. Use browser screenshots for visual regressions.

## When to Use a Browser

| Behavior to verify                                             | Test environment                             |
| -------------------------------------------------------------- | -------------------------------------------- |
| Hook results, form validation, loading states, callbacks       | RTL with jsdom and the project's runner      |
| Layout, scrolling, CSS transitions, native drag and drop       | Component tests in a real browser            |
| Navigation across pages, popups, downloads, cross-origin flows | Browser E2E tests with Playwright or Cypress |

A simulated event can verify a handler. Use a real browser when the outcome depends on rendering or native browser behavior. Use a live test service when the claim depends on backend integration.

## Coverage

Choose cases by risk and expected behavior. Cover the main user path and relevant alternatives such as empty data, validation failures, permission changes, and recovery after a failed request. Follow the project's coverage thresholds. Use uncovered branches to find missing scenarios.

## Anti-Patterns

- Selecting elements by CSS classes or DOM position when a semantic query is available.
- Mocking React, framework hooks, or child components by default. Isolate external dependencies at the narrowest useful boundary.
- Ignoring `act` warnings. Check for missing awaits, unfinished requests, or updates triggered outside RTL.
- Sharing mutable state across tests, including caches, timers, or mock implementations.
- Letting a test pass without checking the outcome, for example by putting assertions in a conditional that may never run.

## TDD Workflow

When using test-driven development, write a test for the next observable behavior. Verify that it fails for the expected reason, implement the smallest change that passes, then refactor with the test green. Repeat for the next case.

## Test Commands

Use the project's test scripts. These examples assume the local runner is on `PATH`. Replace `UserForm.test.tsx` with the target test file. Coverage requires a configured provider.

```bash
# Vitest
vitest --watch
vitest run
vitest run --coverage
vitest run UserForm.test.tsx

# Jest
jest --watch
jest --coverage
jest --runTestsByPath UserForm.test.tsx
```

## Examples

### Form Submission with MSW and `userEvent`

```tsx
test("submits user form and shows success", async () => {
  const submitted = vi.fn();
  server.use(
    http.post("/api/users", async ({ request }) => {
      submitted(await request.json());
      return HttpResponse.json({ id: "1", name: "Alice" }, { status: 201 });
    }),
  );

  const user = userEvent.setup();
  renderWithProviders(<UserForm />);

  await user.type(screen.getByLabelText("Name"), "Alice");
  await user.type(screen.getByLabelText("Email"), "alice@example.com");
  await user.click(screen.getByRole("button", { name: /save/i }));

  expect(await screen.findByText(/saved successfully/i)).toBeVisible();
  expect(submitted).toHaveBeenCalledWith({
    name: "Alice",
    email: "alice@example.com",
  });
});
```

### Error Boundary

Verify the application's fallback. With React 19 and a compatible RTL version, `onCaughtError` captures the error without muting unrelated console output. On React 18, omit the spy, the render option, and the spy assertion.

```tsx
function Broken(): never {
  throw new Error("boom");
}

test("error boundary renders fallback", () => {
  const onCaughtError = vi.fn();
  render(
    <ErrorBoundary fallback={<div>Something went wrong</div>}>
      <Broken />
    </ErrorBoundary>,
    { onCaughtError },
  );

  expect(screen.getByText("Something went wrong")).toBeVisible();
  expect(onCaughtError).toHaveBeenCalledWith(
    expect.objectContaining({ message: "boom" }),
    expect.anything(),
  );
});
```

### Suspense Boundary

Use a component that suspends, such as one loaded with `lazy`. Fetching in an effect alone does not trigger Suspense. Control when the promise resolves so the fallback is observable.

```tsx
import { lazy, Suspense } from "react";

test("shows loading then content", async () => {
  let release!: () => void;
  const pending = new Promise<void>((resolve) => {
    release = resolve;
  });
  const UserDetail = lazy(async () => {
    await pending;
    return { default: () => <div>Alice</div> };
  });

  render(
    <Suspense fallback={<div>Loading...</div>}>
      <UserDetail />
    </Suspense>,
  );

  expect(screen.getByText("Loading...")).toBeVisible();
  release();
  expect(await screen.findByText("Alice")).toBeVisible();
  expect(screen.queryByText("Loading...")).not.toBeInTheDocument();
});
```
