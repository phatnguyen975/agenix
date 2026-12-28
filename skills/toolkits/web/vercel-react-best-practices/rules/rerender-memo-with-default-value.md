---
title: Keep Default Props Passed to Memoized Children Stable
impact: MEDIUM
impactDescription: avoids recreating props for memoized children
tags: rerender, memo, optimization
---

## Keep Default Props Passed to Memoized Children Stable

`memo` compares incoming props before the component evaluates its defaults. An omitted prop alone does not break memoization. A new default function, array, or object can break memoization when a parent passes it to a child.

**Incorrect (new callback on each parent render):**

```tsx
function Profile({ onClick = () => {} }: { onClick?: () => void }) {
  return <UserAvatar onClick={onClick} />;
}
```

**Correct (stable default callback):**

```tsx
const NOOP = () => {};

const UserAvatar = memo(function UserAvatar({
  onClick,
}: {
  onClick: () => void;
}) {
  return <button onClick={onClick}>View profile</button>;
});

function Profile({ onClick = NOOP }: { onClick?: () => void }) {
  return <UserAvatar onClick={onClick} />;
}
```

Reference: [React memo](https://react.dev/reference/react/memo)
