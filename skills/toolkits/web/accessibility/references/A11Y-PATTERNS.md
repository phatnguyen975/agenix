# Accessibility Code Patterns

Use these examples with the [audit workflow](../SKILL.md#evidence-led-audit-workflow). Each example assumes its markup is present before its script runs. Scope selectors and assign unique IDs when repeating a component.

## Modal focus trap

Open a native `<dialog>` with `showModal()` to make the rest of the document inert. Choose initial focus for the task. For a destructive action, the safer choice often makes sense.

```html
<button type="button" id="open-help">Help</button>
<dialog id="help" aria-labelledby="help-title">
  <h2 id="help-title">Delivery options</h2>
  <p>Choose a delivery date before checkout.</p>
  <form method="dialog">
    <button autofocus>Close</button>
  </form>
</dialog>
```

```javascript
const openerButton = document.querySelector("#open-help");
const helpDialog = document.querySelector("#help");
openerButton.addEventListener("click", () => helpDialog.showModal());
```

Verify that `Tab` and `Shift+Tab` cannot reach background controls. Dismiss with `Escape` and the close button in separate runs and check that focus returns to the opener. If it disappears, move focus to a logical next step. For custom implementations, follow the [modal dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/).

## Skip link

Allows keyboard users to bypass repetitive navigation and jump straight to main content.

```html
<body>
  <a href="#main-content" class="skip-link">Skip to main content</a>
  <header><!-- navigation --></header>
  <main id="main-content" tabindex="-1">
    <!-- main content -->
  </main>
</body>
```

```css
.skip-link {
  position: absolute;
  top: 0;
  transform: translateY(-100%);
  left: 0;
  background: #000;
  color: #fff;
  padding: 8px 16px;
  z-index: 100;
}

.skip-link:focus {
  transform: none;
}
```

## Error handling

For custom validation, associate the message with its field. After a failed submission, focus the first invalid field or a summary linking to the errors. This example focuses an error link so that submitting with `Enter` from the invalid field also causes a focus change. Verify the announcement and the return path.

```html
<form id="signup" novalidate>
  <a id="signup-error" href="#signup-email" hidden></a>
  <label for="signup-email">Email address (required)</label>
  <input
    id="signup-email"
    type="email"
    name="email"
    required
    autocomplete="email"
    aria-describedby="signup-error"
  />
  <button>Subscribe</button>
</form>
```

```javascript
const signup = document.querySelector("#signup");
const email = document.querySelector("#signup-email");
const feedback = document.querySelector("#signup-error");

signup.addEventListener("submit", (event) => {
  if (email.validity.valid) return;
  event.preventDefault();
  email.setAttribute("aria-invalid", "true");
  feedback.textContent = email.validity.valueMissing
    ? "Enter your email address."
    : "Use an address like name@example.com.";
  feedback.hidden = false;
  feedback.focus();
});

email.addEventListener("input", () => {
  email.removeAttribute("aria-invalid");
  feedback.hidden = true;
  feedback.textContent = "";
});
```

## Form labels

For text inputs, use an explicit (`for`/`id`) or implicit (wrapping `<label>`) label. Keep instructions visible.

```html
<!-- ❌ No label association -->
<input type="email" placeholder="Email" />

<!-- ✅ Explicit label -->
<label for="email">Email address</label>
<input type="email" id="email" name="email" autocomplete="email" required />

<!-- ✅ Implicit label -->
<label>
  Email address
  <input type="email" name="email" autocomplete="email" required />
</label>

<!-- ✅ With instructions -->
<label for="password">Password</label>
<input type="password" id="password" aria-describedby="password-requirements" />
<p id="password-requirements">Must be at least 8 characters with one number.</p>
```

## Dragging movements

For a sortable list, offer controls that work with a click, tap or keyboard. This example moves the selected item up one position while keeping focus on its button.

```html
<ol id="priority">
  <li>
    Apples <button type="button" aria-label="Move up Apples">Move up</button>
  </li>
  <li>
    Pears <button type="button" aria-label="Move up Pears">Move up</button>
  </li>
</ol>
<p id="position" role="status"></p>
```

```javascript
const priority = document.querySelector("#priority");
const positionMessage = document.querySelector("#position");
priority.addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (!button) return;
  const item = button.closest("li");
  const previous = item.previousElementSibling;
  if (!previous) {
    positionMessage.textContent = "Already first.";
    return;
  }
  priority.insertBefore(item, previous);
  button.focus();
  const position = [...priority.children].indexOf(item) + 1;
  positionMessage.textContent = `Moved to position ${position} of ${priority.children.length}.`;
});
```

## ARIA tabs

Tabs require `role="tablist"`, `role="tab"`, and `role="tabpanel"` with proper `aria-selected`, `aria-controls`, and keyboard support.

```html
<div role="tablist" aria-label="Product information">
  <button
    type="button"
    role="tab"
    id="tab-1"
    aria-selected="true"
    aria-controls="panel-1"
  >
    Description
  </button>
  <button
    type="button"
    role="tab"
    id="tab-2"
    aria-selected="false"
    aria-controls="panel-2"
    tabindex="-1"
  >
    Reviews
  </button>
</div>
<div role="tabpanel" id="panel-1" aria-labelledby="tab-1" tabindex="0">
  Cotton shirt
</div>
<div role="tabpanel" id="panel-2" aria-labelledby="tab-2" tabindex="0" hidden>
  No reviews yet.
</div>
```

Use automatic activation for panels that display immediately. For slower panels, move focus with arrows and activate with `Enter` or `Space`. See [tabs keyboard interaction](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/).

```javascript
const tablist = document.querySelector('[role="tablist"]');
const tabs = [...tablist.querySelectorAll('[role="tab"]')];

function selectTab(tab) {
  for (const candidate of tabs) {
    const selected = candidate === tab;
    candidate.setAttribute("aria-selected", String(selected));
    candidate.tabIndex = selected ? 0 : -1;
    document.getElementById(candidate.getAttribute("aria-controls")).hidden =
      !selected;
  }
  tab.focus();
}

tabs.forEach((tab, index) => {
  tab.addEventListener("click", () => selectTab(tab));
  tab.addEventListener("keydown", (event) => {
    const next = {
      ArrowRight: (index + 1) % tabs.length,
      ArrowLeft: (index + tabs.length - 1) % tabs.length,
      Home: 0,
      End: tabs.length - 1,
    }[event.key];
    if (next === undefined) return;
    event.preventDefault();
    selectTab(tabs[next]);
  });
});
```

## Live regions and notifications

Render an empty region before updating it. Use `role="status"` for routine feedback and reserve `role="alert"` for urgent messages. Both roles imply live behavior.

```html
<div id="status" role="status"></div>
<div id="urgent" role="alert"></div>
```

```javascript
function showNotification(message, urgent = false) {
  document.getElementById(urgent ? "urgent" : "status").textContent = message;
}
```

Test in the supported browser and screen reader. Repeated identical updates may be silent. Include meaningful context such as the updated count when it changes.

## Screen reader commands

Use the configured [VoiceOver](https://support.apple.com/guide/voiceover/voiceover-rotor-mchlp2719/mac) modifier (`VO`) on macOS. In [NVDA](https://download.nvaccess.org/documentation/userGuide.html) browse mode on Windows, use single-letter navigation with quick keys enabled.

| Action                | VoiceOver                 | NVDA                  |
| --------------------- | ------------------------- | --------------------- |
| Next or previous item | `VO + Right/Left`         | `Down/Up` reads lines |
| Activate              | `VO + Space`              | `Enter`               |
| Browse headings       | `VO + U`, choose Headings | `H` / `Shift + H`     |
| Browse links          | `VO + U`, choose Links    | `K` / `Shift + K`     |
