# API Security

## Exposure and Controls

Map the actors, data, trust boundaries and untrusted inputs of each affected operation, channel or callback. Scale the review to exposure and impact. In a full assessment, record applicable controls and justify omissions using the [OWASP API Security Top 10 (2023)](https://api-security.owasp.org/editions/2023/en/0x11-t10/).

| Risk                             | Contract Check                                                                                                                            |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| API1 Object authorization        | Verify [resource and tenant access](authentication-authorization.md#access-decisions) by every lookup path                                |
| API2 Authentication              | Specify credential validation, renewal, revocation and abuse limits                                                                       |
| API3 Property authorization      | Allowlist writes and readable fields for each actor, including nested input                                                               |
| API4 Resource consumption        | Limit input size, decompression, nesting, query cost, concurrency and lifetime. See [Limit Policy](rate-limiting-quotas.md#limit-policy). |
| API5 Function authorization      | Check privileged actions, alternate methods and administrative surfaces                                                                   |
| API6 Sensitive business flows    | Protect scarce or irreversible actions against automation with appropriate quotas or step-up verification                                 |
| API7 Server-side request forgery | Apply [destination checks](#outbound-requests) to callbacks, previews and imports                                                         |
| API8 Misconfiguration            | Review browser exposure, transport, errors, reflection and introspection                                                                  |
| API9 Inventory                   | Identify exposed hosts, versions, operations, ownership and retirement policy                                                             |
| API10 Upstream consumption       | Treat third-party data as untrusted, bound waits and validate the received representation                                                 |

## Outbound Requests

- Restrict URL schemes, hosts and ports to approved destinations. Reject embedded credentials. Use a trusted URL parser and apply the policy to the actual connection, including all resolved IPv4 and IPv6 addresses.
- For public destinations, exclude internal, loopback, link-local, metadata and reserved addresses. Prevent address changes between validation and connection from bypassing policy. Enforce network egress restrictions as a second control.
- Disable redirects or repeat every check at each hop without forwarding credentials across trust boundaries. Limit redirects, response size and elapsed time. Verify TLS identity. See [OWASP SSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html).

## Browser and Data Protection

- Require encrypted transport with peer identity verification. For browser clients, allow only the required CORS origins, methods and headers. Return an explicit allowed origin for credentialed requests and vary cached responses by origin when it affects the response. See the [Fetch CORS protocol](https://fetch.spec.whatwg.org/#http-cors-protocol).
- Protect state-changing requests that use automatically sent credentials, such as cookies. Select controls such as anti-CSRF tokens or origin verification for the credential flow. Use SameSite cookies as an additional control unless the deployment meets the documented conditions for relying on SameSite alone. Check browser origins during the [WebSocket handshake](../protocols/websocket.md#connection-and-identity). [OWASP CSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html#when-samesite-may-be-sufficient-on-its-own)
- Validate request, message and upstream data shapes and sizes before use. Bind only writable fields after authorization. For file input, see [Uploads and Integrity](content-negotiation-and-file-transfer.md#uploads-and-integrity).
- Minimize sensitive data in responses and messages. Include only what the party receiving, storing or replaying the data is authorized to handle. State applicable masking, retention, encryption and [cache restrictions](caching-and-conditional-requests.md#cache-policy). Check errors, redirects, telemetry and replay storage for unintended disclosure.
- Describe observable controls in the contract. Keep enforcement mechanisms and residual risks in the relevant security assessment. Identify controls that require implementation evidence.
