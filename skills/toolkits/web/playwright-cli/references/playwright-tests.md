# Running Playwright Tests

To run Playwright tests, use the `npx playwright test` command, or a package manager script. To avoid opening the interactive HTML report, use `PLAYWRIGHT_HTML_OPEN=never` environment variable.

```bash
# Run all tests
PLAYWRIGHT_HTML_OPEN=never npx playwright test
```

## Debugging Playwright Tests

Check that the installed runner supports `--debug=cli`. Run the affected test in the background and wait for `Debugging Instructions`. Attach from the same workspace. Substitute the actual session name throughout.

```bash
# Run the test
PLAYWRIGHT_HTML_OPEN=never npx playwright test --debug=cli
# ...
# ... debugging instructions for "tw-abcdef" session ...
# ...

# Attach to the test
playwright-cli attach tw-abcdef
playwright-cli -s=tw-abcdef step-over
playwright-cli -s=tw-abcdef snapshot
```

Use `step-over` to advance one action at a time. Inspect the paused state before calling `resume`, which may finish the test and close the tab. If still attached, detach from the named session. Stop the background run when finished.

Check generated locators and actions against the expected behavior. Diagnose whether the failure comes from the test, application, data, or environment. Rerun the affected test without debug mode after an authorized fix.
