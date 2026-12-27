# Attaching Screenshots and Videos to Pull Requests

Check the installed `gh` command with `--help` for the repeatable `--attach` flag. Confirm that the destination supports the file format and that you have upload access.

## When to attach

Publish only to an authorized destination. Review every frame for private data, including notifications and account details. Attach visual evidence when it saves the reviewer a checkout: a screenshot of a UI fix, a before/after pair, a short video of a new user-facing flow, or the failure state when filing a bug. Skip it for refactors, backend-only changes and anything the diff already shows.

## From a local session

```bash
# capture the evidence
playwright-cli open http://localhost:3000/settings
playwright-cli screenshot --filename=settings-after.png
playwright-cli video-start settings-flow.webm
playwright-cli click e5
playwright-cli fill e7 "New name" --submit
playwright-cli video-stop

# attach when creating the PR; alt text goes after "#" (images only)
gh pr create --title "fix(settings): keep name after save" --body-file body.md \
  --attach './settings-after.png#Settings page after saving' --attach ./settings-flow.webm

# or comment on an existing PR / issue
gh pr comment 123 --body "Recorded the new flow end to end." --attach ./settings-flow.webm
gh issue comment 456 --body "Failure state after submitting the form." --attach ./failure.png
```

Reference the file in the body as `![alt](./settings-after.png)` to place it inline and `gh` rewrites the path to the uploaded URL. Unreferenced attachments are appended at the end in flag order.

## Limits and CI

- Check the current [GitHub attachment limits](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files) and repository permissions. Alt text applies to images only.
- In CI, keep failure screenshots and videos as access-controlled test artifacts by default. Review selected files before any approved upload. Use the exact artifact path and destination from the trusted workflow.

For a walkthrough of a new feature, record a scripted demo as described in [video-recording.md](video-recording.md) and attach the resulting WebM the same way.
