# Pipeline Security

## Trust Boundaries

Trace who controls the workflow definition, code, inputs, and dependencies at the revision that runs. Include generated configuration and reusable workflows. Identify what each job can execute, which resources it can reach, and where its outputs cross into a more privileged context.

- **Execution.** Run untrusted code and build hooks without privileged access or deployment credentials. Prefer isolated, ephemeral runners and check network access, shared mounts, persistent state, and cleanup.
- **Privileged operations.** Use a trusted workflow definition. Verify the candidate and permitted action independently of any code or configuration the candidate can modify.
- **Dependencies.** Check origin and integrity before use. Pin external actions, build tools, and images to verified immutable revisions or digests under project policy.
- **Shared state.** Isolate cache access by trust level. Verify artifact origin, identity, format, and paths before consumption. Keep untrusted outputs out of privileged scripts and executable search paths.

Treat external values as data throughout the pipeline. Pass them through typed inputs or environment variables, validate their format and permitted scope, and quote shell arguments. Check how downstream tools interpret options, paths, and configuration even when shell quoting is correct.

## Access Controls

Grant each job only the permissions it needs for the intended repository and environment. Prefer short-lived workload credentials where supported. For federated identities, verify that the receiving service restricts the issuer, audience, subject, and authorized workflow or environment.

Keep signing and production credentials in protected jobs. Use disposable test identities for isolated services and verify behavior when credentials are unavailable. If a required check cannot run safely, report the blocker and preserve the requirement.

Check effective permissions through policy inspection or authorized tests with sanitized inputs. Verify both permitted and denied operations without exposing live credentials. Identify any access rules or provider settings that remain unverified.

Limit logs and retained reports to the evidence needed for diagnosis and audit. Check diagnostic bundles, caches, and artifacts for sensitive data before sharing them. If exposure is suspected, stop further disclosure and follow the project's incident procedure.
