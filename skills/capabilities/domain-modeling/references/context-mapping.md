# Context Mapping

Use a context map when distinct models influence one another or have obligations that matter to domain behavior. Record the supported dependencies and use relationship names only where they explain how the models or teams relate. A context inventory can include independent contexts without connecting them. Represent an external model only to the extent that the local model depends on it.

## Identify Dependencies

For each relevant dependency, identify which concepts, decisions, or obligations cross the boundary and whose changes constrain whom. If influence differs across parts of the collaboration, specify the role and scope of each dependency. Record mutual planning commitments when they matter to how the models can evolve.

In this guide, `Upstream → Downstream` means the upstream model or contract constrains the downstream model. The direction of individual messages can differ, for example when the downstream sends a query to the upstream.

Use [Choose Relationship Patterns](#choose-relationship-patterns) when a named pattern explains the arrangement. Use [Describe Exchanges](#describe-exchanges) when outcomes depend on information or actions crossing the boundary, including exchanges with an external party whose model is outside scope.

## Choose Relationship Patterns

Distinguish an observed arrangement from a proposed change in collaboration. Establish material commitments with the parties involved before describing a proposed pattern as agreed.

| Pattern               | When It Applies                                                                                    |
| --------------------- | -------------------------------------------------------------------------------------------------- |
| Partnership           | The teams depend on each other's success and coordinate their plans and changes accordingly.       |
| Shared Kernel         | The teams explicitly share a small part of their model and coordinate changes to that shared part. |
| Customer/Supplier     | In an upstream/downstream relationship, downstream needs factor into upstream planning.            |
| Conformist            | The downstream adopts the relevant upstream model instead of maintaining a translation for it.     |
| Anti-Corruption Layer | The downstream translates the external model into its own terms to protect its semantics.          |
| Open Host Service     | An upstream provides a common integration offering to multiple consumers.                          |
| Published Language    | Collaborators use a documented shared language to exchange domain information.                     |
| Separate Ways         | The parties deliberately forgo integration where its benefit does not justify its cost.            |

A common offering may use a Published Language while some consumers translate it via an Anti-Corruption Layer. When describing a downstream integration, distinguish adoption of upstream semantics from translation into local terms. Establish actual joint model ownership before labeling a shared library a Shared Kernel. See the [Context Map and relationship patterns in the DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf#page=36).

When tangled models make an existing boundary unclear, describe the known boundary and dependency at the level the evidence supports. The [Big Ball of Mud pattern](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf#page=45) gives a name to that existing condition when the label helps.

## Describe Exchanges

For each material exchange, identify the sender and recipient, what prompts the exchange, and what it means to each party. A request may seek an action or information, and a reply may communicate a result or refusal. An event notification communicates a fact across the boundary and can differ from the originating context's internal event in name, timing, and detail.

Record translations and who interprets the received meaning. Call out any loss of precision, required freshness, deadlines, or consequences of refusal or unavailability when they affect decisions. If timing matters, distinguish when the authoritative decision takes effect from when a collaborator learns the result.

Check both sides of each in-scope exchange for agreement on direction, meaning, and obligations. Distinguish the party that supplies a fact from the party that owns the decision made with it. For external parties, limit claims to confirmed responsibilities and observable effects. Describe delivery or synchronization guarantees only when they are part of the agreed obligations.

**Illustration.** Ordering may request stock availability from Warehouse, which defines what "available" means. The request goes from Ordering to Warehouse, while the influence for that concept goes from Warehouse to Ordering. Ordering can apply its own sales restrictions when translating "available units" into "sellable quantity".
