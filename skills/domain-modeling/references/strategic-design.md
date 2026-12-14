# Strategic Design

A subdomain groups a cohesive part of the problem being addressed, such as related capabilities and specialized knowledge. A bounded context makes explicit where a particular model and its language apply. A subdomain can span contexts, and a context can cover parts of several subdomains. See [Bounded Context in the DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf#page=9).

## Identify Capabilities and Subdomains

Start with the outcomes and obligations in the agreed scope. Group capabilities by shared purpose, decisions, and expertise. Test a proposed split against differences in goals, governing rules, or reasons for change. Use those differences to explain which business problem each subdomain covers.

## Classify Subdomains

Classify subdomains where strategic understanding affects investment or modeling choices. If the problem areas are unclear, start with [Identify Capabilities and Subdomains](#identify-capabilities-and-subdomains). Classifications depend on the organization's current goals and can change.

| Type       | Decision Criterion                                                                                           |
| ---------- | ------------------------------------------------------------------------------------------------------------ |
| Core       | The problem is central to the organization's strategy or differentiation.                                    |
| Supporting | The problem has needs particular to the organization or product and plays a supporting role in its strategy. |
| Generic    | The problem recurs across organizations, with broadly reusable models or solutions.                          |

Base the classification on explicit strategy and evidence. Complexity, an existing vendor, and the decision to build or buy are insufficient on their own. When classification matters, clarify missing priorities before assigning labels. See [Core Domain and Generic Subdomains in the DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf#page=47) and [Vlad Khononov on subdomain types](https://techleadjournal.dev/episodes/76/).

## Define Bounded Contexts

1. Test whether the same concept has different meaning, identity, rules, or lifecycle in different activities. Consider whether independent changes justify the extra translation or coordination. Use current teams, systems, and shared terms as clues, then test the model boundary against scenarios.
2. For each relevant context, name the decisions it owns, where its language applies, and which capabilities it covers. Allow a single model to cover the scope when its language and responsibilities stay coherent. Record material overlaps and which context owns each decision.
3. Walk a scenario through each relevant boundary to check who supplies facts and who decides. Account for in-scope capabilities that depend on an external provider through its confirmed obligations and observable effects. Use [Identify Dependencies](context-mapping.md#identify-dependencies) for model influence or collaboration, and [Describe Exchanges](context-mapping.md#describe-exchanges) for requests, replies, or notifications.
