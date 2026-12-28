---
name: vitest
description: Vitest fast unit testing framework powered by Vite with Jest-compatible API. Use when writing tests, mocking, configuring coverage, or working with test filtering and fixtures.
license: MIT
metadata:
  author: Anthony Fu
---

# Vitest

Vitest is a Vite-powered testing framework with a Jest-compatible API. It can reuse your application's Vite configuration, transforms, resolvers, and plugins.

## Key Features

- Watch mode that uses the module graph to rerun affected tests
- Native ESM, TypeScript, JSX support without configuration
- Parallel execution across worker processes or threads
- Coverage with the V8 or Istanbul provider
- Snapshot testing, mocking, and spy utilities

> These references were generated on 2026-10-23 for Vitest `5.1.0-beta.1`. Check the project's installed version and configuration before applying version-specific examples.

## Core

| Topic         | Description                                                     | Reference                                    |
| ------------- | --------------------------------------------------------------- | -------------------------------------------- |
| Configuration | Vitest and Vite config integration, defineConfig usage          | [core-config](references/core-config.md)     |
| CLI           | Command line interface, commands and options                    | [core-cli](references/core-cli.md)           |
| Test API      | test/it function, modifiers like skip, only, concurrent         | [core-test-api](references/core-test-api.md) |
| Describe API  | describe/suite for grouping tests and nested suites             | [core-describe](references/core-describe.md) |
| Expect API    | Assertions with toBe, toEqual, matchers and asymmetric matchers | [core-expect](references/core-expect.md)     |
| Hooks         | beforeEach, afterEach, beforeAll, afterAll, aroundEach          | [core-hooks](references/core-hooks.md)       |

## Features

| Topic        | Description                                                    | Reference                                                    |
| ------------ | -------------------------------------------------------------- | ------------------------------------------------------------ |
| Mocking      | Mock functions, modules, timers, dates with vi utilities       | [features-mocking](references/features-mocking.md)           |
| Snapshots    | Snapshot testing with toMatchSnapshot and inline snapshots     | [features-snapshots](references/features-snapshots.md)       |
| Coverage     | Code coverage with V8 or Istanbul providers                    | [features-coverage](references/features-coverage.md)         |
| Test Context | Test fixtures, context.expect, test.extend for custom fixtures | [features-context](references/features-context.md)           |
| Concurrency  | Concurrent tests, parallel execution, sharding                 | [features-concurrency](references/features-concurrency.md)   |
| Filtering    | Filter tests by name, file patterns, tags                      | [features-filtering](references/features-filtering.md)       |
| Test Tags    | Label tests with tags to filter runs and apply shared options  | [features-test-tags](references/features-test-tags.md)       |
| Reporters    | Built-in reporters, default selection, CI/output config        | [features-reporters](references/features-reporters.md)       |
| Benchmarking | Write benchmarks with the bench fixture (Tinybench)            | [features-benchmarking](references/features-benchmarking.md) |

## Advanced

| Topic        | Description                                             | Reference                                                    |
| ------------ | ------------------------------------------------------- | ------------------------------------------------------------ |
| Vi Utilities | vi helper: mock, spyOn, fake timers, hoisted, waitFor   | [advanced-vi](references/advanced-vi.md)                     |
| Environments | Test environments: node, jsdom, happy-dom, custom       | [advanced-environments](references/advanced-environments.md) |
| Type Testing | Type-level testing with expectTypeOf and assertType     | [advanced-type-testing](references/advanced-type-testing.md) |
| Projects     | Multi-project workspaces, different configs per project | [advanced-projects](references/advanced-projects.md)         |
