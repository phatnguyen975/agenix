# Storage Management

Manage cookies, localStorage, sessionStorage, and browser storage state.

## Storage State

Storage state includes cookies and localStorage for saved origins. It does not restore tabs or sessionStorage. For IndexedDB-based sign-in, check whether your version exports the required database. Verify the signed-in state after loading. Follow [Playwright authentication guidance](https://playwright.dev/docs/auth) for sensitive files.

### Save Storage State

```bash
# Use the generated path reported by the CLI
playwright-cli state-save

# Save to specific filename
playwright-cli state-save my-auth-state.json
```

### Restore Storage State

Load the file into an open, isolated session before navigating to the intended origin. Use the same session for subsequent commands.

```bash
playwright-cli open
playwright-cli state-load my-auth-state.json
playwright-cli goto https://example.com
```

### Storage State File Format

Example with synthetic values:

```json
{
  "cookies": [
    {
      "name": "session_id",
      "value": "abc123",
      "domain": "example.com",
      "path": "/",
      "expires": 1893456000,
      "httpOnly": true,
      "secure": true,
      "sameSite": "Lax"
    }
  ],
  "origins": [
    {
      "origin": "https://example.com",
      "localStorage": [
        { "name": "theme", "value": "dark" },
        { "name": "user_id", "value": "12345" }
      ]
    }
  ]
}
```

## Cookies

Use these examples only with test accounts. Inspect or clear state only within the selected test scope.

### List All Cookies

```bash
playwright-cli cookie-list
```

### Filter Cookies by Domain

```bash
playwright-cli cookie-list --domain=example.com
```

### Filter Cookies by Path

```bash
playwright-cli cookie-list --path=/api
```

### Get Specific Cookie

```bash
playwright-cli cookie-get session_id
```

### Set a Cookie

```bash
# Basic cookie
playwright-cli cookie-set session abc123

# Cookie with options
playwright-cli cookie-set session abc123 --domain=example.com --path=/ --httpOnly --secure --sameSite=Lax

# Cookie with expiration (Unix timestamp)
playwright-cli cookie-set remember_me token123 --expires=1893456000
```

### Delete a Cookie

```bash
playwright-cli cookie-delete session_id

# Only on one domain, other domains keep their session_id
playwright-cli cookie-delete session_id --domain=example.com
```

### Clear All Cookies

```bash
playwright-cli cookie-clear
```

### Advanced: Multiple Cookies or Custom Options

For complex scenarios like adding multiple cookies at once, use `run-code`:

```bash
playwright-cli run-code "async page => {
  await page.context().addCookies([
    { name: 'session_id', value: 'sess_abc123', domain: 'example.com', path: '/', httpOnly: true },
    { name: 'preferences', value: JSON.stringify({ theme: 'dark' }), domain: 'example.com', path: '/' }
  ]);
}"
```

## Local Storage

### List All localStorage Items

```bash
playwright-cli localstorage-list
```

### Get Single Value

```bash
playwright-cli localstorage-get theme
```

### Set Value

```bash
playwright-cli localstorage-set theme dark
```

### Set JSON Value

```bash
playwright-cli localstorage-set user_settings '{"theme":"dark","language":"en"}'
```

### Delete Single Item

```bash
playwright-cli localstorage-delete theme
```

### Clear All localStorage

```bash
playwright-cli localstorage-clear
```

### Advanced: Multiple Operations

For complex scenarios like setting multiple values at once, use `run-code`:

```bash
playwright-cli run-code "async page => {
  await page.evaluate(() => {
    localStorage.setItem('token', 'jwt_abc123');
    localStorage.setItem('user_id', '12345');
    localStorage.setItem('expires_at', Date.now() + 3600000);
  });
}"
```

## Session Storage

### List All sessionStorage Items

```bash
playwright-cli sessionstorage-list
```

### Get Single Value

```bash
playwright-cli sessionstorage-get form_data
```

### Set Value

```bash
playwright-cli sessionstorage-set step 3
```

### Delete Single Item

```bash
playwright-cli sessionstorage-delete step
```

### Clear sessionStorage

```bash
playwright-cli sessionstorage-clear
```

## IndexedDB

### List Databases

```bash
playwright-cli run-code "async page => {
  return await page.evaluate(async () => {
    const databases = await indexedDB.databases();
    return databases;
  });
}"
```

### Delete a Disposable Test Database

```bash
playwright-cli run-code "async page => {
  await page.evaluate(() => {
    return new Promise((resolve, reject) => {
      const request = indexedDB.deleteDatabase('myDatabase');
      request.onsuccess = () => resolve(true);
      request.onerror = () => reject(request.error);
      request.onblocked = () => reject(new Error('Close other database connections'));
    });
  });
}"
```

## Common Patterns

### Authentication State Reuse

```bash
# Sign in with a disposable fixture account
playwright-cli open https://app.example.com/login
playwright-cli snapshot
playwright-cli fill e1 "user@example.com"
playwright-cli fill e2 "password123"
playwright-cli click e3

# Verify the expected signed-in view before saving
playwright-cli snapshot
playwright-cli state-save demo.auth-state.json
playwright-cli close

# Restore in a fresh session and verify access
playwright-cli open
playwright-cli state-load demo.auth-state.json
playwright-cli goto https://app.example.com/dashboard
playwright-cli snapshot
```

### Save and Restore Roundtrip

```bash
# Set up authentication state
playwright-cli open https://example.com
playwright-cli eval "() => { document.cookie = 'session=abc123'; localStorage.setItem('user', 'john'); }"

# Save state to file
playwright-cli state-save my-session.json
playwright-cli close

# Restore in a new session
playwright-cli open
playwright-cli state-load my-session.json
playwright-cli goto https://example.com
playwright-cli localstorage-get user
```

## Security Notes

- Store state in a private, ignored location. The example filenames are placeholders. Never commit or attach state files.
- Use synthetic values in examples. Keep credentials out of shell history, traces, and logs.
- Remove only your own temporary files once the task and any required evidence retention are complete.
