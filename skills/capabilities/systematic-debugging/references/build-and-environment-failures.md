# Build and Environment Failures

## Trace the Failing Stage

Identify the job, step, command, working directory, and first relevant diagnostic. In parallel builds, follow the dependency chain to distinguish an originating error from downstream failures. Compare the actual invocation with the last successful run when available.

| Symptom                              | Distinguishing Checks                                                                                                                   |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------- |
| Compilation or type error            | Compare source, selected target, compiler version, flags, generated inputs, and referenced declarations.                                |
| Missing artifact or module           | Trace its producer, build ordering, installation scope, path case, and artifact transfer between jobs.                                  |
| Dependency resolution failure        | Compare manifest constraints, lockfile, resolved transitive versions, platform choices, registry availability, and access errors.       |
| Clean and incremental results differ | Repeat in isolated directories with the same inputs. Vary cache reuse or generation separately and inspect cache keys and invalidation. |
| Failure only on CI                   | Compare checkout contents, image, permissions, job ordering, parallelism, services, and time or resource limits.                        |

Preserve the failing artifacts before rebuilding when needed for diagnosis. Use disposable output directories and approved caches. Avoid deleting lockfiles, clearing shared caches, or editing generated output to force a pass.

## Compare Environments

Compare effective settings at the failing step with those of a working run. Start with relevant differences in tool versions, architecture, paths, permissions, and configuration precedence. Check data or schema versions, line endings, encoding, locale, time zone, network conditions, or resource limits when they could explain the symptom. For protected settings, verify presence or access without exposing values.

Recreate the failing conditions in isolation and vary one plausible difference at a time. If the failure depends on a combination, test which factors must occur together. A successful retry alone cannot distinguish transient infrastructure trouble from a stale artifact or an order dependency.

## Validate the Correction

After an authorized correction, rerun the failing stage and relevant downstream checks in an isolated environment. For a cache defect, verify both clean and incremental builds. If the original environment is unavailable, identify exactly which equivalent checks ran and what remains unverified.
