---
title: Lift State into Provider Components
impact: HIGH
impactDescription: enables state sharing outside component boundaries
tags: composition, state, context, providers
---

## Lift State into Provider Components

Lift shared state to the closest common parent. Pass props directly when that stays simple. If several nested components need the same values and actions, place a provider around the smallest subtree that contains them.

**Incorrect (state trapped inside component):**

```tsx
function ForwardMessageComposer() {
  const [input, setInput] = useState("");
  return (
    <input
      aria-label="Message"
      value={input}
      onChange={(event) => setInput(event.currentTarget.value)}
    />
  );
}

// Problem: How does this button access composer state?
function ForwardMessageDialog() {
  return (
    <Dialog>
      <ForwardMessageComposer />
      <MessagePreview /> {/* Needs composer state */}
      <DialogActions>
        <CancelButton />
        <ForwardButton /> {/* Needs to call submit */}
      </DialogActions>
    </Dialog>
  );
}
```

**Incorrect (duplicating state with `useEffect`):**

```tsx
function ForwardMessageDialog() {
  const [input, setInput] = useState("");
  return (
    <Dialog>
      <ForwardMessageComposer onInputChange={setInput} />
      <MessagePreview input={input} />
    </Dialog>
  );
}

function ForwardMessageComposer({
  onInputChange,
}: {
  onInputChange: (input: string) => void;
}) {
  const [input, setInput] = useState("");
  useEffect(() => {
    onInputChange(input);
  }, [input, onInputChange]);

  return (
    <input
      aria-label="Message"
      value={input}
      onChange={(event) => setInput(event.currentTarget.value)}
    />
  );
}
```

**Incorrect (a ref cannot keep a live preview in sync):**

```tsx
function ForwardMessageDialog() {
  const inputRef = useRef<HTMLInputElement>(null);
  return (
    <Dialog>
      <input aria-label="Message" ref={inputRef} />
      <MessagePreview input={inputRef.current?.value ?? ""} />
    </Dialog>
  );
}
```

Changing a ref does not trigger a render. Keep the input value in state and reserve the ref for imperative actions such as focusing the input.

**Correct (state lifted to a provider):**

Here `useComposer()` reads the shared context and throws if the provider is missing.

```tsx
function ForwardMessageComposer() {
  return (
    <Composer.Frame>
      <Composer.Input />
      <Composer.Footer />
    </Composer.Frame>
  );
}

function ForwardMessageProvider({ children }: { children: React.ReactNode }) {
  const [state, setState] = useState(initialState);
  const forwardMessage = useForwardMessage(state);
  const inputRef = useRef<HTMLInputElement>(null);

  return (
    <Composer.Provider
      state={state}
      actions={{ update: setState, submit: forwardMessage }}
      meta={{ inputRef }}
    >
      {children}
    </Composer.Provider>
  );
}

function ForwardMessageDialog() {
  return (
    <ForwardMessageProvider>
      <Dialog>
        <ForwardMessageComposer />
        <MessagePreview />
        <DialogActions>
          <CancelButton />
          <ForwardButton />
        </DialogActions>
      </Dialog>
    </ForwardMessageProvider>
  );
}

function MessagePreview() {
  const { state } = useComposer();
  return <Preview message={state.input} attachments={state.attachments} />;
}

function ForwardButton() {
  const { state, actions } = useComposer();
  return (
    <button
      type="button"
      disabled={state.isSubmitting}
      onClick={actions.submit}
    >
      Forward
    </button>
  );
}
```

The preview and button share the composer's state because all three sit under the same provider, even though they are siblings.

See [Sharing State Between Components](https://react.dev/learn/sharing-state-between-components) and [Passing Data Deeply with Context](https://react.dev/learn/passing-data-deeply-with-context).
