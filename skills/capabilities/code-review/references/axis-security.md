# Axis: Security

Review affected assets, actors, permissions, entry points, and trust boundaries. Consider relevant spoofing, tampering, repudiation, disclosure, denial of service, and privilege changes. Treat user input, files, APIs, model and tool output, retrieved content, state, and build inputs according to their origin.

Document the failed control, relevant conditions, affected assets, and credible impact using the [Finding Record](findings.md#finding-record). Redact sensitive values and exclude exploit instructions and payloads. Apply the shared [Severity](findings.md#severity) and [Confidence](findings.md#confidence) criteria. Use OWASP category numbers to identify control areas.

## Routing

Use the general controls for changed boundaries and follow only the applicable specialized sections. A taxonomy is a coverage aid and one weakness can map to several entries.

| Surface                                                                                                                                     | Checklist                                                            |
| ------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| Access, configuration, supply chain, cryptographic controls, injection, design, authentication, integrity, audit, or exceptional conditions | [Application Controls](#application-controls)                        |
| Nontrivial inputs, outbound requests, filesystem actions, secrets, or personal data                                                         | [Cross-Cutting Controls](#cross-cutting-controls)                    |
| API exposure or consumption                                                                                                                 | [API Security Top 10:2023](#api-security-top-102023)                 |
| Large language model input, output, or state                                                                                                | [LLM Top 10:2026](#llm-top-102026)                                   |
| Tool-using, planning, persistent, delegated, or acting agents                                                                               | [Agentic Applications Top 10:2026](#agentic-applications-top-102026) |
| Agent lifecycle hooks or a separate policy enforcement layer                                                                                | [Agent Control Standard](#agent-control-standard-acs)                |
| Native or hybrid mobile features, OS integration, SDKs, or on-device storage                                                                | [Mobile Top 10:2024](#mobile-top-102024)                             |
| CI, delivery, runners, artifact promotion, or deployment credentials                                                                        | [CI/CD Security Risks](#cicd-security-risks)                         |

## Application Controls

Use the [OWASP Top 10:2025](https://top10.owasp.org/2025/) categories to locate relevant controls. Consult [OWASP ASVS](https://asvs.owasp.org/) for applicable application verification requirements.

### A01 Broken Access Control

- Are identity and permissions checked at the trusted boundary for protected requests and background work, including alternate endpoints, exports, and batch operations?
- Is object-level authorization enforced for every resource identifier, including nested resources and cross-tenant access?
- Are function/administrative operations guarded by role/permission checks with deny-by-default behavior?
- Are property-level reads and writes allowlisted so clients cannot read or mass-assign privileged fields (owner, role, tenant, price, status)?
- Are service accounts, API keys, tokens, and delegated permissions scoped to the minimum required resources/actions?
- Are user-influenced resource identifiers and redirections constrained by policy? Use [Outbound Requests](#ssrf-and-outbound-requests) and [Filesystem Operations](#filesystem-and-destructive-path-operations) for those boundaries.
- Do shared caches, generated artifacts, and search or retrieval results preserve tenant isolation, current permissions, and authentication context?

### A02 Security Misconfiguration

- Are debug, verbose errors, test endpoints, default credentials, sample accounts, permissive ACLs, and unnecessary services/features disabled in production?
- Are identities, service accounts, storage, network, containers, and cloud permissions least-privileged?
- Are browser security headers configured for the actual response/content model? Consider CSP (nonce/hash/source policy), HSTS (only when HTTPS/subdomain rollout is safe), `X-Content-Type-Options`, framing controls (`frame-ancestors`/appropriate header), `Referrer-Policy`, and `Permissions-Policy`. Do not force a same-origin-only CSP if the application has justified sources.
- Is CORS limited to required origins, methods, and headers? Do not combine credentialed requests with wildcard origins. A public, non-credentialed resource may legitimately use `*`. Validate the actual exposure.
- Are XML parsers configured to prevent unsafe external entity/schema resolution where XML is accepted?
- Are cloud storage buckets, object ACLs, debug/admin interfaces, error pages, and deployment defaults appropriately restricted?
- Are secrets absent from example/config files and supplied through approved secret-management mechanisms?

### A03 Software Supply Chain Failures

Use this checklist for supply-chain trust and integrity. Review ordinary installation reproducibility under [Dependency Changes](axis-implementation.md#dependency-changes).

- Package, registry, publisher, artifact, plugin, and SDK identity. Account for ownership changes, lookalikes, remote sources, integrity metadata, and required signatures or attestations.
- Resolved direct and transitive versions, advisory applicability and exposure, documented deferrals or compensating controls, and changes introduced by automated remediation.
- Lifecycle hooks, native builds, code generation, and extensions. Review script policy, isolation, credentials, and permissions under the project's package-manager version.
- Build inputs from reviewed manifests and lockfiles, trusted source overrides, necessary approval for exceptional inputs, and integrity of SBOMs or provenance when required.
- Runtime downloads, dynamic plugin loading, remote scripts, and model or tool artifacts with verified origin and integrity before use.

### A04 Cryptographic Failures

- Is sensitive data protected in transit and at rest according to its classification, threat model, and applicable policy?
- Are current, approved cryptographic libraries and protocols used instead of custom algorithms or deprecated modes?
- Are passwords stored with an approved adaptive password-hashing scheme and parameters appropriate to policy and runtime? Prefer Argon2id where suitable and consult the [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) for alternatives and migration guidance.
- Are security tokens, reset secrets, and non-guessable identifiers generated with a cryptographically secure random source?
- Are secret/token comparisons constant-time where timing leakage is relevant?
- Are keys, certificates, salts, peppers, and encryption contexts managed with access control, rotation, revocation, and backup/recovery as required?
- Are authenticated encryption/integrity protections used where tampering must be detected? Are nonces/IVs unique or generated according to the algorithm requirements?

### A05 Injection

- Are SQL/NoSQL, LDAP, shell/OS commands, search queries, templates, expressions, and other interpreter inputs parameterized or safely constructed rather than concatenated from untrusted data?
- Is output encoded for its exact sink context (HTML text, attribute, script, URL, CSS, terminal, logs) using platform-safe mechanisms?
- Are dangerous HTML/script/markdown rendering and sanitization bypasses justified and constrained?
- Does untrusted input reach dynamic evaluation, deserialization, template compilation, command execution, or unsafe reflection?
- Are file names, archive entries, and structured input protected from traversal, parser confusion, and injection into downstream tools?

### A06 Insecure Design

- Do plausible abuse cases have controls proportionate to impact (authorization, workflow state, quotas, limits, confirmation, rate controls, fraud/abuse detection)?
- Are trust boundaries and security invariants explicit and enforced by trusted application logic?
- Are multi-step privileged or financial actions authorized against current state and made atomic/idempotent where necessary?
- Are security controls fail-safe and designed for degraded dependencies, partial failures, retries, and concurrency?
- Are privacy/security requirements captured in applicable specs or policies and tested at the enforcing boundary?

### A07 Authentication Failures

- Are credentials protected against brute force, credential stuffing, enumeration, and abuse without creating trivial account-lockout denial of service?
- Are MFA/passkeys or step-up authentication used for sensitive operations where the threat model/product policy requires them?
- Are sessions rotated after authentication/privilege changes, time-bounded, revocable, and invalidated on logout or credential reset as appropriate?
- For cookie sessions, are `Secure`, `HttpOnly`, and suitable `SameSite` or scope attributes set, with CSRF protection where required?
- Are password-reset, recovery, and verification tokens unpredictable, purpose-bound, short-lived, single-use, and safely delivered?
- Are OAuth/OIDC flows validated as applicable (state, nonce, PKCE, issuer/audience, redirect URI, token signature/expiry, allowed algorithms, key rotation)?
- Are [JWT access tokens](https://www.rfc-editor.org/rfc/rfc9068.html#section-4) validated for the expected issuer, audience, lifetime, signature, key, and algorithm? Check scopes and revocation according to the token model, including active status for flows that use [introspection](https://www.rfc-editor.org/rfc/rfc7662.html#section-2.2).

### A08 Software or Data Integrity Failures

- Is deserialization of untrusted data avoided or restricted to safe schemas/types? Are unsafe native object formats/loaders (for example untrusted pickle-like formats) rejected?
- Are updates, artifacts, downloaded code, model/tool files, and deployment bundles authenticated and integrity-checked before use?
- Are webhooks and signed callbacks authenticated, timestamp/replay checked, and bound to the expected event/resource?
- Are archive extraction and file import protected against path traversal, symlink escape, decompression bombs, and overwrite of protected files?
- Are client-supplied prices, roles, ownership, state, and other authoritative values recomputed or verified server-side?
- Are idempotency keys, sequence numbers, and replay protections used where repeated messages/actions could duplicate effects?

### A09 Security Logging and Alerting Failures

Review security events and protection of audit records here. Review general operational diagnostics under [Release and Operations](axis-implementation.md#release-and-operations).

- Are authentication events, authorization denials, privilege changes, secret/key changes, high-impact actions, and relevant security failures recorded?
- Are events attributable to an actor, time, target, outcome, and correlation/request ID without logging secrets or unnecessary sensitive data?
- Is untrusted log content safely encoded/structured to prevent log injection and control-character spoofing?
- Are security logs access-controlled, retained, monitored, and protected against unauthorized alteration/deletion where required?
- Do material security events trigger actionable alerts with an escalation path?

### A10 Mishandling of Exceptional Conditions

- Do authorization, validation, signature, and policy failures fail closed?
- Do external errors avoid disclosing secrets, stack traces, queries, internal paths, or sensitive configuration to untrusted callers?
- Are security-relevant exceptions surfaced/handled rather than swallowed?
- Are partial failures, cleanup, transaction rollback, and resource release safe when security checks or side effects fail midway?
- Can error handling, fallback, retry, or recovery paths bypass controls that exist on the normal path?

## Cross-Cutting Controls

### Input, Parsing, and Resource Limits

Review resource exhaustion here when untrusted inputs or actions can trigger it through weakened controls. Review ordinary capacity limits under [Performance](axis-performance.md#io-latency-and-capacity).

- Validate at trust boundaries using schema/type/range/length constraints and canonical parsers. Prefer allowlisted values where the domain has a closed set. Do not assume denylist-only validation is sufficient.
- Normalize/validate before authorization decisions where equivalent encodings or identifiers exist. Avoid validation/use on different canonical forms.
- Bound request body size, nesting/depth, decompressed size, processing time, batch size, pagination, upload count, and concurrent work.
- Verify uploads by content as well as declared type/extension. Store outside executable web roots, use safe names, and apply malware/content scanning where the threat model requires it.

### SSRF and Outbound Requests

- For user/model-controlled URLs or destinations, allowlist scheme/host/port where possible. Block loopback, link-local, private, reserved, and metadata destinations when not explicitly required.
- Resolve and validate every address actually connected to. Account for DNS rebinding, redirects, IPv4/IPv6 representations, alternate encodings, proxies, and redirects to disallowed destinations.
- Restrict egress at the network/runtime boundary. Do not rely only on string checks in application code.
- Apply outbound timeouts, response-size limits, content-type validation, and redirect limits.

### Filesystem and Destructive Path Operations

- Treat a user/model-supplied path as a candidate, never as authorization. Constrain operations to an explicit allowed root and reject root/parent escape.
- Resolve/canonicalize paths and account for symlinks, hard links, mount points, case normalization, and platform-specific separators.
- Close check/use races where an attacker can mutate the path hierarchy. Use safe directory/file-handle APIs or equivalent beneath-root/no-follow semantics when available.
- Prove resource ownership and authorization from trusted state. A marker file writable by an attacker is not proof of ownership.
- Make delete/move/overwrite operations narrow, auditable, recoverable, and protected against unintended target selection.

### Secrets and Privacy

- Are secrets absent from source, build output, logs, fixtures, snapshots, and version control? If a usable secret is exposed, recommend revocation or rotation and assess where it was distributed.
- Are local environment/key files excluded according to repository policy, while example files use unmistakable placeholders?
- Are sensitive fields minimized in prompts, telemetry, API responses, logs, analytics, and crash reports?
- Is personal data collected for a defined purpose, retained only as needed, and deleted across primary stores, backups, caches, indexes, and downstream processors where applicable?
- Are export/deletion/consent and third-party processing controls implemented where required by product policy or law? Do not infer jurisdictional requirements from code alone.

## Conditional Security Profiles

Apply each profile according to [Routing](#routing). Use the profile's identifiers to describe relevant coverage and report a shared defect once.

### API Security Top 10:2023

- **API1 Broken Object Level Authorization** — Every operation using a client-controlled object/resource ID checks access to that object.
- **API2 Broken Authentication** — Authentication tokens and credential flows resist compromise, forgery, replay, and misuse.
- **API3 Broken Object Property Level Authorization** — Responses expose only authorized fields. Writes allow only authorized properties (includes excessive data exposure/mass assignment concerns).
- **API4 Unrestricted Resource Consumption** — Cap request rates, payloads, batch/page sizes, execution time, concurrency, and paid third-party spend per relevant identity/tenant.
- **API5 Broken Function Level Authorization** — Privileged functions/operations require explicit server-side permissions.
- **API6 Unrestricted Access to Sensitive Business Flows** — Protect flows vulnerable to automation/abuse at scale (purchases, sign-ups, bookings, inventory claims) with proportionate business controls.
- **API7 Server-Side Request Forgery** — Apply outbound destination and egress controls above.
- **API8 Security Misconfiguration** — Review API gateway, CORS, debug/documentation endpoints, transports, error handling, and deployment defaults.
- **API9 Improper Inventory Management** — Maintain an accurate inventory of hosts, API versions, environments, and data exposure. Retire or protect deprecated/debug interfaces.
- **API10 Unsafe Consumption of APIs** — Validate third-party API data as untrusted, enforce timeouts/size/type constraints, and handle redirects/errors safely.

### LLM Top 10:2026

- **LLM01 Prompt Injection** — Treat direct and indirect user input, retrieved documents, websites, files, tool output, multimodal content, and persistent memory as untrusted data. Do not rely on prompt wording or input filtering alone to enforce authorization. Constrain what model output can reach and what actions it can trigger.
- **LLM02 Sensitive Information Disclosure** — Prevent unauthorized disclosure of secrets, personal data, private prompts/context, training or retrieval data, and cross-user/tenant information through model output, context assembly, logs, and downstream channels.
- **LLM03 Excessive Agency** — Limit model-enabled functionality, permissions, autonomy, tool scope, action count, and side-effect impact. Enforce authorization and critical invariants in deterministic application code. Require approval where impact warrants it.
- **LLM04 Supply Chain** — Review provenance, integrity, versioning, licensing, and access controls for models, datasets, adapters, plugins, tool servers, model-serving components, and model artifacts. Use [Software Supply Chain Failures](#a03-software-supply-chain-failures) for shared package controls.
- **LLM05 Data and Model Poisoning** — Protect training, fine-tuning, evaluation, feedback, retrieval, and indexing pipelines against malicious or low-integrity data. Preserve provenance, validation, review, and rollback capability.
- **LLM06 Unbounded Consumption** — Bound tokens, context size, model calls, tool calls, loops, retries, concurrency, execution time, payload sizes, and provider spend by relevant user, tenant, and task.
- **LLM07 Misinformation** — Validate model claims used for consequential decisions or actions against appropriate authoritative sources. Preserve provenance, communicate uncertainty, and require human review when the impact requires it.
- **LLM08 Hidden Context Exposure** — Prevent unintended disclosure of system/developer instructions, hidden context, internal reasoning or other non-user-facing context, retrieved private content, and operational details. Do not store secrets in prompts or rely on prompt secrecy as an access control.
- **LLM09 Vector and Embedding Weaknesses** — Enforce tenant- and permission-aware retrieval. Control ingestion, indexing, provenance, poisoning, isolation, update/deletion propagation, and retrieval relevance. Do not treat vector similarity as authorization.
- **LLM10 Improper Output Handling** — Treat model output as untrusted before using it in HTML, SQL, shell, code execution, file paths, URLs, templates, or downstream APIs. Validate, encode, constrain, and authorize at the receiving sink. Do not assume model-generated code is safe.

### Agentic Applications Top 10:2026

- **ASI01 Agent Goal Hijack** — Trusted goals/policies are separated from untrusted content. Malicious instructions in external artifacts/tool outputs cannot redirect the agent's objective or plan.
- **ASI02 Tool Misuse and Exploitation** — Tools are explicitly allowlisted, inputs/schemas validated, outputs treated as untrusted, and side effects constrained.
- **ASI03 Identity and Privilege Abuse** — Agents use least-privilege identities or appropriately scoped delegated user identities, short-lived credentials, and action-level authorization. Never inherit broader rights than required.
- **ASI04 Agentic Supply Chain Vulnerabilities** — Review agent frameworks, tool servers, MCP/connectors, plugins, skills, models, and artifacts for provenance, integrity, identity, and granted capabilities. Use [Software Supply Chain Failures](#a03-software-supply-chain-failures) for package and installation controls.
- **ASI05 Unexpected Code Execution (RCE)** — Generated code/commands are not executed directly from model output. Execution is sandboxed with least privilege, resource/network limits, and disposable workspaces where feasible.
- **ASI06 Memory & Context Poisoning** — Persistent memory, summaries, retrieved context, and cross-session state have provenance, integrity, scope, expiry/deletion, and tenant/user isolation.
- **ASI07 Insecure Inter-Agent Communication** — Agent messages are authenticated, integrity-protected, scoped, replay-resistant, and validated as data rather than trusted instructions.
- **ASI08 Cascading Failures** — Bound agent loops, delegation depth, retries, fan-out, tool spend, and deadlines. Use checkpoints, cancellation, circuit breakers, and recovery controls.
- **ASI09 Human-Agent Trust Exploitation** — Users can distinguish generated/verified content. Show source/action details and obtain meaningful confirmation before high-impact actions.
- **ASI10 Rogue Agents** — Constrain autonomy and behavior, log attributable actions, monitor deviations, and provide a reliable stop/revoke/containment mechanism.

### Agent Control Standard (ACS)

Use these checks where the runtime has applicable policy hooks or an independent control layer. Apply the project's actual policy and hook semantics alongside the agentic checks above.

- Are consequential tool/action requests intercepted before execution at the platform's available pre-action hook, rather than relying only on post-action logging?
- Are policy decisions enforced outside the model's own untrusted reasoning, with deterministic checks for identity, scope, resource, action, and risk where feasible?
- Does the integration make the decision semantics explicit (for example allow, deny, modify, ask for approval, or defer), and are modified arguments revalidated before execution?
- Is the policy/guardian communication authenticated and integrity-protected, with replay protection and bounded timeouts appropriate to the threat model?
- Is the failure posture explicit for guardian timeout, crash, unavailable policy, malformed decision, and transport failure? High-impact actions should not silently proceed when required authorization cannot be obtained. Lower-risk fallback behavior must be deliberate and documented.
- Can an auditor reconstruct which agent/session requested an action, what target and arguments were evaluated, which policy decided, the disposition, and the final outcome without exposing secrets?
- Is the runtime inventory of agent identity, models, tools, and dependencies available or discoverable where the deployment needs it? Treat inventory claims as evidence only when the implementation actually emits and maintains them.
- Do authorized check results establish policy enforcement for denied requests and for unavailable policy services?

### Mobile Top 10:2024

- **M1 Improper Credential Usage** — No embedded secrets. Use platform-protected credential storage and short-lived tokens.
- **M2 Inadequate Supply Chain Security** — Vet SDKs, libraries, build tools, and update channels.
- **M3 Insecure Authentication/Authorization** — Enforce authorization server-side. Do not trust client-only checks.
- **M4 Insufficient Input/Output Validation** — Validate deep links, intents, IPC, notifications, files, and responses.
- **M5 Insecure Communication** — Use authenticated encrypted transport. Do not silently downgrade or disable certificate validation.
- **M6 Inadequate Privacy Controls** — Minimize collection, permissions, analytics, and sensitive logs.
- **M7 Insufficient Binary Protections** — Apply tamper/debugging/reverse-engineering protections when justified by the threat model. Do not require obfuscation as a substitute for server-side controls.
- **M8 Security Misconfiguration** — Review debug/release flags, exported components, backup policies, WebViews, and platform permissions.
- **M9 Insecure Data Storage** — Protect local databases, files, caches, notifications, screenshots, backups, and app-switcher snapshots.
- **M10 Insufficient Cryptography** — Use approved algorithms/APIs and platform key management. Avoid custom or obsolete cryptography.

### CI/CD Security Risks

- **CICD-SEC-1 Insufficient Flow Control Mechanisms** — Preserve required reviews, branch protections, approval gates, and deployment separation.
- **CICD-SEC-2 Inadequate Identity and Access Management** — Use individual/workload identities and least privilege. Avoid shared long-lived accounts.
- **CICD-SEC-3 Dependency Chain Abuse** — Pin and verify pipeline dependencies and external actions/plugins.
- **CICD-SEC-4 Poisoned Pipeline Execution** — Prevent attacker-controlled branch names, titles, PR content, filenames, and artifacts from becoming executed commands or trusted pipeline instructions.
- **CICD-SEC-5 Insufficient Pipeline-Based Access Controls** — Grant each job only the permissions, secrets, and environments it needs.
- **CICD-SEC-6 Insufficient Credential Hygiene** — Use scoped, short-lived credentials. Keep secrets out of logs/artifacts and rotate exposed credentials.
- **CICD-SEC-7 Insecure System Configuration** — Isolate, harden, and preferably make runners ephemeral. Separate untrusted PR execution from protected deployment secrets.
- **CICD-SEC-8 Ungoverned Usage of 3rd Party Services** — Vet third-party integrations and pin immutable versions where possible.
- **CICD-SEC-9 Improper Artifact Integrity Validation** — Sign/attest and verify build artifacts before promotion/deployment.
- **CICD-SEC-10 Insufficient Logging and Visibility** — Audit pipeline, identity, approval, artifact, and deployment activity.
