# Tracing

Capture detailed execution traces for debugging and analysis. Traces include DOM snapshots, screenshots, network activity, and console logs.

## Basic Usage

```bash
# Open the browser (tracing needs an open browser)
playwright-cli open

# Start trace recording
playwright-cli tracing-start

# Perform actions
playwright-cli goto https://example.com
playwright-cli click e1
playwright-cli fill e2 "test"

# Stop trace recording
playwright-cli tracing-stop
```

## Trace Output Files

Follow the paths printed by the CLI. A typical recording under `.playwright-cli/traces/` includes an action log (`.trace`), a network log (`.network`), and captured resources. Keep related files together. Capture details vary by version and settings.

Inspect the actions, snapshots, and timing around the failure. Use the network log to identify requests worth investigating. Trace overhead can affect timings. Use a performance profiler for performance claims.

Trace data can include page content, request bodies, headers, and screenshots. Use synthetic data and review artifacts before sharing.

## Use Cases

### Debugging Failed Actions

```bash
playwright-cli open
playwright-cli tracing-start
playwright-cli goto https://app.example.com

# This click fails - why?
playwright-cli click e5

playwright-cli tracing-stop
# Open trace to see DOM state when click was attempted
```

### Analyzing Performance

```bash
playwright-cli open
playwright-cli tracing-start
playwright-cli goto https://slow-site.com
playwright-cli tracing-stop

# View network waterfall to identify slow resources
```

### Capturing Evidence

```bash
# Capture a search with synthetic data
playwright-cli open
playwright-cli tracing-start
playwright-cli goto https://app.example.com/search
playwright-cli snapshot
playwright-cli fill e1 "Example item" --submit
playwright-cli snapshot
playwright-cli tracing-stop

playwright-cli close
```

## Trace vs Video vs Screenshot

| Feature                 | Trace       | Video       | Screenshot     |
| ----------------------- | ----------- | ----------- | -------------- |
| **Format**              | Trace files | WebM or MP4 | PNG or JPEG    |
| **DOM inspection**      | Yes         | No          | No             |
| **Network details**     | Yes         | No          | No             |
| **Step-by-step replay** | Yes         | Continuous  | Single frame   |
| **Timing**              | Actions     | Playback    | Single instant |
| **Best for**            | Debugging   | Demos       | Quick capture  |

## Best Practices

### 1. Start Tracing Before the Problem

```bash
# Trace the entire flow, not just the failing step
playwright-cli open
playwright-cli tracing-start
playwright-cli goto https://example.com
# ... all steps leading to the issue ...
playwright-cli tracing-stop
```

### 2. Retain Relevant Evidence

Stop tracing even if a step fails. Preserve required evidence and remove only disposable artifacts created for this run.

## Limitations

- Traces add overhead to automation
- Large traces can consume significant disk space
- Some dynamic content may not replay perfectly
