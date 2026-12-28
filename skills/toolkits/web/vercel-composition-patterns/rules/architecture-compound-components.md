---
title: Use Compound Components
impact: HIGH
impactDescription: enables flexible composition without prop drilling
tags: composition, compound-components, architecture
---

## Use Compound Components

Use compound components when callers need to arrange related parts in different ways. Pass local options through props. Use context for shared state and actions when passing them through intermediate layers gets awkward.

**Incorrect (monolithic component with render props):**

```tsx
function Composer({
  renderHeader,
  renderFooter,
  renderActions,
  showAttachments,
  showFormatting,
  showEmojis,
}: Props) {
  return (
    <form>
      {renderHeader?.()}
      <Input />
      {showAttachments && <Attachments />}
      {renderFooter ? (
        renderFooter()
      ) : (
        <Footer>
          {showFormatting && <Formatting />}
          {showEmojis && <Emojis />}
          {renderActions?.()}
        </Footer>
      )}
    </form>
  );
}
```

**Correct (compound components with shared context):**

```tsx
const ComposerContext = createContext<ComposerContextValue | null>(null);

function ComposerProvider({ children, state, actions, meta }: ProviderProps) {
  return (
    <ComposerContext.Provider value={{ state, actions, meta }}>
      {children}
    </ComposerContext.Provider>
  );
}

function useComposer() {
  const value = useContext(ComposerContext);
  if (value === null) throw new Error("Missing Composer.Provider");
  return value;
}

function ComposerFrame({ children }: { children: React.ReactNode }) {
  const { state, actions } = useComposer();
  return (
    <form
      onSubmit={(event) => {
        event.preventDefault();
        if (!state.isSubmitting) actions.submit();
      }}
    >
      {children}
    </form>
  );
}

function ComposerInput({ placeholder }: { placeholder?: string }) {
  const {
    state,
    actions: { update },
    meta: { inputRef },
  } = useComposer();
  return (
    <input
      aria-label="Message"
      placeholder={placeholder}
      ref={inputRef}
      value={state.input}
      onChange={(event) => {
        const input = event.currentTarget.value;
        update((s) => ({ ...s, input }));
      }}
    />
  );
}

function ComposerSubmit() {
  const { state } = useComposer();
  return (
    <button type="submit" disabled={state.isSubmitting}>
      Send
    </button>
  );
}

// Export the shared parts. Variants can add their own controls.
const Composer = {
  Provider: ComposerProvider,
  Frame: ComposerFrame,
  Input: ComposerInput,
  Submit: ComposerSubmit,
  Header: ComposerHeader,
  Footer: ComposerFooter,
  Attachments: ComposerAttachments,
  Formatting: ComposerFormatting,
  Emojis: ComposerEmojis,
};
```

**Usage:**

```tsx
<Composer.Provider state={state} actions={actions} meta={meta}>
  <Composer.Frame>
    <Composer.Header />
    <Composer.Input />
    <Composer.Footer>
      <Composer.Formatting />
      <Composer.Submit />
    </Composer.Footer>
  </Composer.Frame>
</Composer.Provider>
```

The provider supplies state, actions, and metadata to its descendants. The frame handles form submission for both keyboard and button users. Give other buttons inside the form `type="button"` to avoid accidental submission.
