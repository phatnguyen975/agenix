# Request Mocking

Install a route before the action or navigation that triggers the request. Check the hit count and the visible result. Report mocked behavior separately from live integration evidence. Use only trusted fixtures and upstream destinations.

## CLI Route Commands

```bash
# Mock with custom status
playwright-cli route "**/*.jpg" --status=404

# Mock with JSON body
playwright-cli route "**/api/users" --body='[{"id":1,"name":"Alice"}]' --content-type=application/json

# Mock with custom headers
playwright-cli route "**/api/data" --body='{"ok":true}' --header="X-Custom: value"

# Mock with a body from a file, the content type follows the file extension
playwright-cli route "**/api/users" --body-file=users.json

# Remove headers from requests
playwright-cli route "**/*" --remove-header=cookie,authorization

# Abort requests, optionally with an error code
playwright-cli route "**/analytics/**" --abort
playwright-cli route "**/api/slow" --abort=timedout

# Handle only one resource type, other requests continue as usual
playwright-cli route "**/api/**" --resource-type=fetch --status=500

# Add the Access-Control-Allow-Origin header to a mocked or a real response
playwright-cli route "https://api.example.com/**" --allow-origin="*"

# Take the response from a different URL
playwright-cli route "https://cdn.example.com/app.js" --upstream=http://localhost:3000/app.js

# List active routes with their hit counts and last errors
playwright-cli route-list

# Remove the matching route. Use bare unroute only in a dedicated context.
playwright-cli unroute "**/*.jpg"
playwright-cli unroute
```

Abort error codes: `failed` (default), `aborted`, `accessdenied`, `addressunreachable`, `blockedbyclient`, `blockedbyresponse`, `connectionaborted`, `connectionclosed`, `connectionfailed`, `connectionrefused`, `connectionreset`, `internetdisconnected`, `namenotresolved`, `timedout`.

Resource types: `document`, `stylesheet`, `image`, `media`, `font`, `script`, `texttrack`, `xhr`, `fetch`, `eventsource`, `manifest`, `beacon`, `ping`, `cspreport`, `other`.

`--abort`, `--body`, `--body-file` and `--upstream` are mutually exclusive.

## URL Patterns

```
**/api/users           - Exact path match
**/api/*/details       - Wildcard in path
**/*.{png,jpg,jpeg}    - Match file extensions
**/search?q=*          - Match query parameters
```

If a route has no hits, check the full URL including the query string, resource type, timing, and service worker interception. See [Playwright network interception](https://playwright.dev/docs/network).

## Advanced Mocking with `run-code`

Use `page.route` for conditional responses, request inspection, response modification, or simulated delays. Remove handlers with `page.unroute` using the matching pattern and handler, or close the disposable session.

### Conditional Response Based on Request

```bash
playwright-cli run-code "async page => {
  await page.route('**/api/login', async route => {
    const body = route.request().postDataJSON();
    if (body.username === 'admin') {
      await route.fulfill({ body: JSON.stringify({ token: 'mock-token' }) });
    } else {
      await route.fulfill({ status: 401, body: JSON.stringify({ error: 'Invalid' }) });
    }
  });
}"
```

### Modify Real Response

```bash
playwright-cli run-code "async page => {
  await page.route('**/api/user', async route => {
    const response = await route.fetch();
    const json = await response.json();
    json.isPremium = true;
    await route.fulfill({ response, json });
  });
}"
```

### Delayed Response

```bash
playwright-cli run-code "async page => {
  await page.route('**/api/slow', async route => {
    await new Promise(r => setTimeout(r, 3000));
    await route.fulfill({ body: JSON.stringify({ data: 'loaded' }) });
  });
}"
```
