# Ubiquitous Language

A ubiquitous language is the shared language that domain experts and modelers refine around a model within a bounded context. Exercise it in real conversations and scenarios as well as in the document. A glossary records the terms that matter, while their use in rules, behavior, and examples reveals whether the meanings actually agree. See [Ubiquitous Language in the DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf#page=10).

## Define and Test Terms

1. Extract terms from domain evidence, including roles, concepts, actions, states, and meaningful occurrences. Prefer words used by domain experts that express the relevant distinctions.
2. Define each important term in the domain's language. State identity, relationships, constraints, or examples when they help a reader decide whether something qualifies. Scope a definition to its context when that scope would otherwise be ambiguous.
3. Compare synonyms, homonyms, and similar concepts. Within a context, prefer one term for a meaning and record actual aliases where helpful. If two roles have different responsibilities, distinguish them even when one person fills both roles.
4. Use the definitions to describe concrete scenarios. Look for different outcomes that the same term appears to permit, and clarify differences with the people responsible. When a meaning changes, trace it through the affected rules, decisions, states, events, and external language. Use [Describe Exchanges](context-mapping.md#describe-exchanges) when a dependency requires a translation between meanings.

**Illustration.** If "customer" can mean either the payer or the account holder, identify which role each rule refers to. Use the chosen terms in scenarios to expose any rule that still confuses those roles.
