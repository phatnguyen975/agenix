# Authentication and Authorization

## Credential Choice

Identify the human, workload or application making each call, including any identity on whose behalf it acts. Choose a credential mechanism supported by both parties and appropriate to the trust boundary. Document how callers obtain, present, renew and revoke credentials without including credential values.

| Context                    | Consider                                                                                                                                                                                           |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Delegated user access      | OAuth authorization code with [PKCE using S256](https://www.rfc-editor.org/rfc/rfc7636.html#section-4.2). Use [OpenID Connect](https://openid.net/specs/openid-connect-core-1_0.html) for sign-in. |
| First-party browser        | Secure, HttpOnly session cookies with appropriate SameSite and [CSRF defenses](api-security.md#browser-and-data-protection)                                                                        |
| Workload acting for itself | Client credentials for confidential clients or a verified workload identity such as mutual TLS                                                                                                     |
| Input-constrained device   | [Device authorization](https://www.rfc-editor.org/rfc/rfc8628.html) with explicit user confirmation                                                                                                |
| Application identification | Scoped, rotatable API key in a header. Establish the user's identity and permissions separately when required.                                                                                     |
| Provider notifications     | [Webhook authenticity and replay checks](../protocols/webhooks.md#authenticity-and-replay)                                                                                                         |

## Token Lifecycle

- Restrict OAuth audiences, scopes and lifetimes. For public clients receiving refresh tokens, use rotation with reuse detection or sender constraint. Follow the [OAuth 2.0 Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700.html) when selecting grant types.
- Send bearer tokens in the authorization header over TLS where supported and keep credentials out of URLs and telemetry. For elevated theft risk, consider [DPoP](https://www.rfc-editor.org/rfc/rfc9449.html) or [certificate-bound access tokens](https://www.rfc-editor.org/rfc/rfc8705.html).
- Validate JWT access tokens with trusted keys, approved algorithms and checks for issuer, audience, expiry, token type and required claims. Plan key rollover and reject tokens whose type or audience is intended for another use, such as ID tokens. See [JWT best practices](https://www.rfc-editor.org/rfc/rfc8725.html) and the [JWT access token profile](https://www.rfc-editor.org/rfc/rfc9068.html).
- For opaque tokens, bound cached [introspection results](https://www.rfc-editor.org/rfc/rfc7662.html) by token expiry and the permitted delay in enforcing revocation.

## Access Decisions

1. Establish the verified actor and effective tenant. Treat caller-supplied role, tenant or resource identifiers as untrusted selectors. Deny access unless the applicable policy permits it. Document deliberate public access.
2. Check operation, object, property, tenant and state permissions separately. A token scope can permit an operation while policy still limits the objects and fields a caller can access. Apply these checks to filters, counts, exports, indirect references, subscriptions and replay.
3. For HTTP, return 401 with the appropriate `WWW-Authenticate` challenge when credentials are missing or invalid. With Bearer authentication, omit the error code when no authentication information was sent. Use 403 for insufficient permission or a consistent 404 policy when concealing existence. See [Bearer error responses](https://www.rfc-editor.org/rfc/rfc6750.html#section-3.1).
4. Check channel publish and subscribe permissions for messaging, method permissions for RPC, and field and resource permissions for GraphQL. For streams and subscriptions, define which permissions apply throughout delivery and what happens on expiry or revocation. For jobs, define execution and result access separately. See [OpenAPI security](../contracts/openapi.md#security-requirements) and [AsyncAPI security](../contracts/asyncapi.md#bindings-and-access) for contract representation.
5. Trace an allowed request, missing credentials, an identity in the wrong tenant and permission revocation during delivery. Confirm that responses, cached data, resumed streams and errors preserve the same access boundaries.
