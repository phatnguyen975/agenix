---
title: React 19 API Changes
impact: MEDIUM
impactDescription: cleaner component definitions and context usage
tags: react19, refs, context, hooks
---

## React 19 API Changes

Check the oldest React version the component must support, including the peer dependency range for a shared library.

**React 18 compatibility**

Use `forwardRef` when callers need a ref to the underlying input. This pattern also works in React 19.

```tsx
const ComposerInput = forwardRef<
  HTMLInputElement,
  React.ComponentPropsWithoutRef<"input">
>((props, ref) => <input {...props} ref={ref} />);
```

**React 19 and later**

Function components can receive `ref` as a prop with the modern JSX transform.

```tsx
function ComposerInput({
  ref,
  ...props
}: React.ComponentPropsWithRef<"input">) {
  return <input {...props} ref={ref} />;
}
```

**Reading context**

`useContext` remains supported. Call it at the top level of a component or custom Hook.

```tsx
function ThemeLabel() {
  const theme = useContext(ThemeContext);
  return <span>{theme}</span>;
}
```

In React 19, `use` can read context after an early return. Call it inside a component or Hook, never in an event handler.

```tsx
function ThemeLabel({ visible }: { visible: boolean }) {
  if (!visible) return null;
  const theme = use(ThemeContext);
  return <span>{theme}</span>;
}
```

React 19 also supports `<ThemeContext value={theme}>` as a provider. Use `<ThemeContext.Provider value={theme}>` for compatibility with React 18.

See [forwardRef](https://react.dev/reference/react/forwardRef), [use](https://react.dev/reference/react/use), and [createContext](https://react.dev/reference/react/createContext).
