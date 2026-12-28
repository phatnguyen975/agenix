---
title: Define Generic Context Interfaces for Dependency Injection
impact: HIGH
impactDescription: enables dependency-injectable state across use-cases
tags: composition, context, state, typescript, dependency-injection
---

## Define Generic Context Interfaces for Dependency Injection

When several providers support the same UI, define the smallest contract they can share. This composer groups values into `state`, `actions`, and `meta`. Include metadata only when consumers need it, such as a shared ref.

**Incorrect (UI coupled to specific state implementation):**

```tsx
function ComposerInput() {
  const { input, setInput } = useChannelComposerState();
  return (
    <input
      aria-label="Message"
      value={input}
      onChange={(event) => setInput(event.currentTarget.value)}
    />
  );
}
```

**Correct (generic interface enables dependency injection):**

```tsx
interface ComposerState {
  input: string;
  attachments: Attachment[];
  isSubmitting: boolean;
}

interface ComposerActions {
  update: (updater: (state: ComposerState) => ComposerState) => void;
  submit: () => void;
}

interface ComposerMeta {
  inputRef: React.Ref<HTMLInputElement>;
}

interface ComposerContextValue {
  state: ComposerState;
  actions: ComposerActions;
  meta: ComposerMeta;
}

const ComposerContext = createContext<ComposerContextValue | null>(null);

function useComposer() {
  const value = useContext(ComposerContext);
  if (value === null) throw new Error("Missing Composer.Provider");
  return value;
}
```

**UI components consume the shared interface:**

```tsx
function ComposerInput({ placeholder }: { placeholder?: string }) {
  const {
    state,
    actions: { update },
    meta,
  } = useComposer();

  return (
    <input
      aria-label="Message"
      placeholder={placeholder}
      ref={meta.inputRef}
      value={state.input}
      onChange={(event) => {
        const input = event.currentTarget.value;
        update((s) => ({ ...s, input }));
      }}
    />
  );
}
```

**Different providers implement the same interface:**

```tsx
// Provider A: Local state for ephemeral forms
function ForwardMessageProvider({ children }: { children: React.ReactNode }) {
  const [state, setState] = useState(initialState);
  const inputRef = useRef<HTMLInputElement>(null);
  const submit = useForwardMessage(state);

  return (
    <ComposerContext.Provider
      value={{
        state,
        actions: { update: setState, submit },
        meta: { inputRef },
      }}
    >
      {children}
    </ComposerContext.Provider>
  );
}

// Provider B: Global synced state for channels
function ChannelProvider({ channelId, children }: Props) {
  const { state, update, submit } = useGlobalChannel(channelId);
  const inputRef = useRef<HTMLInputElement>(null);

  return (
    <ComposerContext.Provider
      value={{
        state,
        actions: { update, submit },
        meta: { inputRef },
      }}
    >
      {children}
    </ComposerContext.Provider>
  );
}
```

**The same composed UI works with both:**

```tsx
const localComposer = (
  <ForwardMessageProvider>
    <Composer.Frame>
      <Composer.Input />
      <Composer.Submit />
    </Composer.Frame>
  </ForwardMessageProvider>
);

const channelComposer = (
  <ChannelProvider channelId="abc">
    <Composer.Frame>
      <Composer.Input />
      <Composer.Submit />
    </Composer.Frame>
  </ChannelProvider>
);
```

**Custom UI outside the component can access state and actions:**

The preview and actions can sit outside `Composer.Frame` as long as they share the same provider.

```tsx
function ForwardMessageDialog() {
  return (
    <ForwardMessageProvider>
      <Dialog>
        {/* The composer UI */}
        <Composer.Frame>
          <Composer.Input placeholder="Add a message, if you'd like." />
          <Composer.Footer>
            <Composer.Formatting />
            <Composer.Emojis />
          </Composer.Footer>
        </Composer.Frame>

        {/* Outside the frame, inside the provider */}
        <MessagePreview />

        {/* Actions at the bottom of the dialog */}
        <DialogActions>
          <CancelButton />
          <ForwardButton />
        </DialogActions>
      </Dialog>
    </ForwardMessageProvider>
  );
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

function MessagePreview() {
  const { state } = useComposer();
  return <Preview message={state.input} attachments={state.attachments} />;
}
```
