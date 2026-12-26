# GraphQL SDL

## Schema Assembly

Follow the project's selected GraphQL edition and schema assembly process. For a new schema targeting September 2026, use the [bundled SDL template](../../assets/schema.graphql) and check its constructs against the [GraphQL type system](https://spec.graphql.org/September2026/#sec-Type-System). Confirm support across the schema assembler, validator and client tooling.

- Define a query root object and include distinct mutation and subscription root objects only for the supported operations. Use an explicit `schema` definition for a schema description or nonstandard root names. Check that conventional root names are not being used inadvertently as roots when relying on implicit assembly.
- Use objects, interfaces and unions to express output shapes. Check that implementers satisfy interface fields and argument rules, including inherited interfaces. Each union must have at least one distinct object type as a member.
- Wrap types deliberately. For example, `[Order!]` allows a null list and rejects null elements. Check [failure propagation](../protocols/graphql.md#nullability-and-failures) at each wrapper.
- Use SDL description strings for consumer-facing semantics, bounds, units and permissions so they appear through introspection. For custom scalars, document accepted literals, variable values and serialized results. Use `@specifiedBy` where a stable specification defines that behavior and check the scalar in the configured runtime.

## Inputs and Directives

- Accept scalars, enums and input objects, with list and non-null wrappers as needed. A non-null argument or input field without a default is required. For `first: Int! = 20`, omission uses 20 and explicit null fails. A nullable argument can receive explicit null even with a default.
- For `input OrderLookup @oneOf`, require exactly one supplied field with a non-null value. Declare all alternatives nullable with no defaults. Check literals and variables for missing, null or multiple alternatives. A variable supplied directly for a selected member in an input object literal must have a non-null type.
- For custom directives, declare argument types, locations and repeatability. Document constraints such as length or permission in SDL and verify them in the runtime. Describe transport, authentication and query budgets in accompanying API documentation. See [Transport and Subscriptions](../protocols/graphql.md#transport-and-subscriptions) and [Access and Cost](../protocols/graphql.md#access-and-cost).
- Deprecate supported elements with `@deprecated(reason: "...")` and identify a replacement when available. Make a required argument or input field optional before deprecating it and assess that change separately.

## Validation and Evolution

1. Validate the assembled schema with its root fields, referenced types, directives and extensions. Validate representative executable documents against that schema and check runtime variable coercion separately. Verify custom scalars and directives with the project's runtime.
2. Compare existing queries and generated types against the proposal. Removing a selected field or adding a required input breaks existing uses. Relaxing output non-nullability weakens a guarantee. Tightening it can propagate errors farther even when queries still validate.
3. Check omission, defaults and explicit null independently on input changes. Review new enum values and possible types against exhaustive clients and inspect existing operations with fragments on the changed types. Use schema coordinates such as `Query.orders(first:)` to report impact.
4. For subscriptions, validate the selected operation and check the [transport agreement](../protocols/graphql.md#transport-and-subscriptions) separately. Apply [migration rules](../concerns/versioning-compatibility.md#release-and-retirement) before withdrawing supported behavior.
