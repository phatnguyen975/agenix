---
name: web-perf
description: Audit, diagnose, or optimize website loading and interaction performance, Core Web Vitals, and Lighthouse performance scores.
license: Apache-2.0
metadata:
  author: cloudflare
---

# Web Performance Audit

Identify what delays a page load or interaction, what makes the layout unstable, and which changes measurably improve the affected task. Keep an audit read-only unless implementation is requested.

## Verify available tools

Discover available browser and performance tools before starting. If trace tools are unavailable, continue any useful source or network analysis and state which measurements could not be collected. Treat source-only findings as hypotheses about runtime impact.

Use the [Chrome DevTools Performance panel](https://developer.chrome.com/docs/devtools/performance/reference), an equivalent profiler, or an existing automation setup. Check the installed [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) tool schemas before using the examples below. Only change tool configuration when setup is within the authorized scope.

## Key guidelines

- **Verify before recommending.** Connect a symptom to a request, task, or rendering event. Separate observed effects from suspected causes.
- **Quantify impact.** Label estimated savings and avoid adding overlapping estimates. When estimated savings are zero, look for evidence of another cost before recommending a change.
- **Be specific.** Identify the affected element, resource, or handler and explain how to test the proposed change.
- **Prioritize by user impact.** Address budget violations and reproducible delays first. Report when the evidence supports no change.
- **Protect sensitive data.** Redact private URLs, headers, and user data before sharing evidence. Traces may include screenshots.

## Quick reference

| Task                         | Chrome DevTools MCP example                                                                                    |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------- |
| Load the target              | `navigate_page(url: "<target-url>")`                                                                           |
| Record a reload              | `performance_start_trace(autoStop: true, reload: true)`                                                        |
| Record an interaction        | `performance_start_trace(autoStop: false, reload: false)`, perform the action, then `performance_stop_trace()` |
| Analyze an available insight | `performance_analyze_insight(insightSetId: "<id>", insightName: "LCPBreakdown")`                               |
| List requests                | `list_network_requests()`                                                                                      |
| Inspect a request            | `get_network_request(reqid: <id>)`                                                                             |

## Workflow

### Phase 1. Record a performance trace

1. **Define the scenario.** Record the target URL or route, build or revision, user steps, expected result, and any performance budget. Identify a comparable baseline before claiming a regression.
2. **Control the conditions.** Prefer a production build. Record browser and tool versions, viewport, device, CPU and network settings, and cache state.
3. **Verify cache behavior.** For a first visit, use a fresh browser profile. To isolate HTTP cache effects, [disable the browser cache](https://developer.chrome.com/docs/devtools/network/reference) or use `ignoreCache: true` on reload when supported. For a repeat visit, enable caching and prime it consistently. Verify actual transfers, cache hits, and service worker responses in the network log.
4. **Capture the relevant interval.** For loading, start recording before navigation or reload. For a slow interaction, reproduce the initial state, start recording, then click, tap, or type. Continue through the next paint and the expected result. Include late content and scrolling when investigating layout shifts.
5. **Check the recording.** Confirm the intended page, action, and end state. If an automatic recording ends early, repeat with manual stop. If the trace is empty, check navigation and tool attachment before retrying.

### Phase 2. Analyze Core Web Vitals

Separate real-user field data from controlled lab runs. For field data, record the source, time window, page or origin, and device group. Assess [Core Web Vitals](https://web.dev/articles/vitals) at the 75th percentile (p75) separately for mobile and desktop. Use lab results to reproduce and diagnose problems.

| Metric                          | Good     | Needs improvement  | Poor     |
| ------------------------------- | -------- | ------------------ | -------- |
| Largest Contentful Paint (LCP)  | ≤ 2.5 s  | > 2.5 s to 4 s     | > 4 s    |
| Interaction to Next Paint (INP) | ≤ 200 ms | > 200 ms to 500 ms | > 500 ms |
| Cumulative Layout Shift (CLS)   | ≤ 0.10   | > 0.10 to 0.25     | > 0.25   |

Check the [current thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds) when citing ratings. The middle range includes its upper bound. With complete field data, all three metrics must be good to pass. Apply project budgets separately.

Mark missing metrics as unavailable. [PageSpeed Insights](https://developers.google.com/speed/docs/insights/v5/about) can fall back to origin data or report a pass with good LCP and CLS when INP data is insufficient. Without enough LCP or CLS data, the assessment is unavailable. State which data the verdict covers.

For trace analysis, use the timeline or the insights available for the affected navigation. With MCP, pass the returned `insightSetId` and insight name to `performance_analyze_insight`.

- **[LCP](https://web.dev/articles/optimize-lcp).** Identify the final LCP element in the recording. Separate time to first byte (TTFB), resource load delay, resource load duration, and element render delay. For text without a separate LCP resource, inspect font loading, blocking styles, and main-thread work.
- **[INP](https://web.dev/articles/optimize-inp).** Inspect input delay, event processing, and presentation delay. Look for competing long tasks, expensive handlers, and rendering work. Report a single action's latency as a sample. Measure any remaining wait for asynchronous results separately. A load-only trace cannot establish INP.
- **[CLS](https://web.dev/articles/cls).** Exclude shifts with `hadRecentInput` set to `true`. Group shifts less than 1 second apart into windows of up to 5 seconds. Sum the scores in each window and use the largest sum. Trace moved elements back to the trigger, such as an image without reserved space, injected content, or a font swap.

Use First Contentful Paint (FCP) and TTFB to locate early delays. Total Blocking Time (TBT) measures main-thread blocking in the lab and cannot substitute for INP. For [Lighthouse](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring), record the version, mode, and preset. Compare individual metrics such as TBT and Speed Index alongside the score under matching conditions.

### Phase 3. Analyze network requests

Follow the request chain for the affected paint or action. Include document, API, and third-party requests. Inspect initiators, timing, priority, transfer size, and cache source.

1. **Document latency.** Separate redirects, connection setup, and response wait. Use server timings when available before attributing a delay to backend work.
2. **Render blocking.** Verify which scripts or styles actually delay rendering and what depends on their execution order.
3. **Late discovery.** Trace CSS imports, script-inserted images, and fonts. Make critical resources discoverable early. Avoid lazy-loading the LCP image. Test preload or preconnect only when the waterfall shows a delay, then check for duplicate transfers and contention.
4. **Caching.** Compare first and repeat visits. Check `Cache-Control`, validators such as `ETag`, and service worker behavior against the resource's update and privacy requirements.
5. **Large payloads.** Compare transferred and decoded sizes. Check compression for text assets and match image dimensions to the rendered size and device pixel ratio.

### Phase 4. Analyze the codebase

Skip this phase without source access. Trace costly requests and main-thread work to the matching build. Check the framework, bundler, and production settings before suggesting changes.

- **Tree shaking and unused code.** Inspect bundle contents, side effects, and coverage across relevant routes and states. A single recording cannot prove that code or a resource is unused.
- **JavaScript and CSS.** Compare eager and dynamic imports, critical styles, and runtime styling costs. Check whether deferring work creates a request chain or delays the next interaction.
- **Polyfills.** Compare shipped polyfills with supported browsers and build targets before removing them.
- **Compression and minification.** Verify minification in the production output and compression on the actual response.

### Phase 5. Verify the result

Repeat the scenario under the same conditions for each build. Follow the project's sampling rule or run several lab trials per build and report the median and range. If several changes ship together, isolate them before attributing a gain to one fix.

Confirm the task still works and check other affected metrics for regressions. If variation obscures the difference, report the comparison as inconclusive. Without a baseline, report absolute results against any applicable budget and leave the change unquantified.

## Output format

1. **Scope.** Identify the target, revision, scenario, conditions, evidence source, and limitations.
2. **Measurements.** Show metric, unit, sample count, baseline, candidate, change, and applicable budget or field rating. Keep field and lab results separate.
3. **Top issues.** Rank observed problems by impact. Cite the supporting trace event, request, or code and flag uncertain causes.
4. **Recommendations.** Give a targeted fix and a repeatable check for each issue. Distinguish measured results, estimated savings, and pending verification.
