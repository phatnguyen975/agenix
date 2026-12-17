# Views and Diagrams

Choose architecture views by stakeholder question. Use prose or a table when it answers the question clearly and use Mermaid for every diagram. The [arc42 overview](https://arc42.org/overview/) describes common views, and the [C4 model](https://c4model.com/diagrams) defines diagram scopes and abstraction levels.

## Choose the View

| Question                                                                   | View                                                |
| -------------------------------------------------------------------------- | --------------------------------------------------- |
| Who uses the system and what other systems does it depend on?              | [C4 System Context](#system-context-example)        |
| Which major applications and data stores are inside one system?            | [C4 Container](#container-example)                  |
| How does a significant application divide its responsibilities internally? | [C4 Component](#component-example)                  |
| How do the parts collaborate during a significant scenario?                | [C4 Dynamic or Runtime Sequence](#runtime-examples) |
| Where do instances run in a particular environment?                        | [C4 Deployment](#deployment-example)                |

A **C4 container** is an application or a data store, and a **component** groups related functionality within one container. A **deployment node** is a place where instances run, such as a device, runtime, or managed platform. Keep logical containers distinct from runtime instances and release units. For a library or small tool, describe only the integration and internal structure that answer the stakeholder question.

## Apply C4 Notation in Mermaid

C4 is notation-independent. Use [Mermaid flowchart syntax](https://mermaid.js.org/syntax/flowchart.html) for C4 views, including numbered dynamic views. The table maps [C4 notation guidance](https://c4model.com/diagrams/notation) to Mermaid shapes and relationships.

| Meaning                                                              | Mermaid Representation                                                                           |
| -------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| Person                                                               | Stadium shape, e.g. `shopper(["Shopper [Person]"])`                                              |
| Software System, Application Container, Component, or Instance       | Rectangle, e.g. `api["Catalog API [Container]"]`, with an explicit type                          |
| Data Store or Store Instance                                         | Cylinder, e.g. `store[("Catalog Store [Container: Data Store]")]`                                |
| System Boundary, Container Boundary, Environment, or Deployment Node | Labeled `subgraph` with an explicit type                                                         |
| External Software System                                             | Rectangle labeled `[External Software System]`, outside the owned boundary at the relevant scope |
| Relationship                                                         | Directed, labeled arrow, e.g. `web -- "Requests product details [HTTPS]" --> api`                |

Give each diagram a title with its type and scope. Identify the architecture state in the diagram, title, or accompanying text, including when a group of diagrams shares that state. Include a legend that explains the shapes, group boundaries, arrow types, color or line-style coding, and unfamiliar abbreviations.

Name each modeled element, give its type, and describe its responsibility. Use a directed line for each relevant relationship and label it to match the direction. Context views express relationships at the business level. Container and component views identify known or proposed technologies of their primary elements and protocols for cross-container interactions, with material undecided details labeled as such.

The examples below show one fictional proposed Product Catalog. Reuse the notation as needed and replace the example architecture with project facts or explicitly proposed choices.

## System Context Example

Show the system as a whole, alongside the people and external software systems that interact with it. Describe the purpose of each interaction without implying access to external internals.

**C4 System Context — Product Catalog**

```mermaid
flowchart LR
  shopper(["Shopper [Person]<br/>Browses products"])
  catalog["Product Catalog [Software System]<br/>Displays product details and availability"]
  stock["Stock Service [External Software System]<br/>Provides stock availability"]

  shopper -->|"Browses products"| catalog
  catalog -->|"Looks up stock availability"| stock
```

**Legend:** Stadium denotes a person. Rectangles denote software systems. The external system has an explicit type label. Arrows show directed interactions.

## Container Example

Zoom inside the owned software system. Keep hosting, replica counts, and failover in the deployment view.

**C4 Container — Product Catalog**

```mermaid
flowchart TB
  shopper(["Shopper [Person]<br/>Browses products"])
  stock["Stock Service [External Software System]<br/>Provides stock availability"]
  subgraph catalog ["Product Catalog [Software System Boundary]"]
    web["Storefront [Container: Browser Application]<br/>JavaScript<br/>Displays product details"]
    api["Catalog API [Container: Server Application]<br/>Python<br/>Combines details and availability"]
    store[("Catalog Store [Container: Data Store]<br/>PostgreSQL<br/>Holds product descriptions")]
  end

  shopper -->|"Opens product details"| web
  web -->|"Requests product details [HTTPS]"| api
  api -->|"Reads descriptions [PostgreSQL over TLS]"| store
  api -->|"Looks up stock availability [HTTPS]"| stock
```

**Legend:** The stadium denotes a person and the cylinder denotes a logical data store. Rectangles denote applications or the labeled external system. The group bounds the owned software system. Arrows show directed interactions.

## Component Example

Decompose one container when its internal structure explains a decision. Include only relevant collaborating containers, people, or external systems.

**C4 Component — Catalog API**

```mermaid
flowchart TB
  web["Storefront [Container: Browser Application]<br/>Displays product details"]
  store[("Catalog Store [Container: Data Store]<br/>Holds product descriptions")]
  stock["Stock Service [External Software System]<br/>Provides stock availability"]
  subgraph api ["Catalog API [Container Boundary]"]
    query["Product Query [Component]<br/>Python<br/>Combines descriptions and availability"]
    adapter["Stock Adapter [Component]<br/>Python<br/>Translates stock responses"]
  end

  web -->|"Requests product details [HTTPS]"| query
  query -->|"Reads descriptions [PostgreSQL over TLS]"| store
  query -->|"Requests availability [In-process call]"| adapter
  adapter -->|"Looks up stock availability [HTTPS]"| stock
```

**Legend:** Rectangles denote typed components, a collaborating application, or an external system. The cylinder denotes a data store. The group bounds the decomposed container. Arrows show directed interactions.

## Runtime Examples

Show collaboration for a material success, degraded, or recovery scenario. Use the same participants and responsibilities as the corresponding structural view. Number meaningful interactions for a [C4 Dynamic](https://c4model.com/diagrams/dynamic) collaboration view. For a response-oriented walkthrough with branches, use a separate [Mermaid sequence diagram](https://mermaid.js.org/syntax/sequenceDiagram.html).

**C4 Dynamic — Read Product Details (Stock Lookup Succeeds)**

```mermaid
flowchart LR
  web["Storefront [Container: Browser Application]"]
  api["Catalog API [Container: Server Application]"]
  store[("Catalog Store [Container: Data Store]")]
  stock["Stock Service [External Software System]"]

  web -->|"1. Requests product details [HTTPS]"| api
  api -->|"2. Reads descriptions [PostgreSQL over TLS]"| store
  api -->|"3. Looks up stock availability [HTTPS]"| stock
  api -->|"4. Returns details with availability [HTTPS response]"| web
```

**Legend:** Rectangles denote applications or the labeled external system. The cylinder denotes the catalog data store. Numbered arrows show interactions in order. Read and lookup replies are implicit in those interactions.

**Runtime Sequence — Read Product Details (Including Stock Timeout)**

```mermaid
sequenceDiagram
  participant Web as Storefront
  participant API as Catalog API
  participant Store as Catalog Store
  participant Stock as Stock Service

  Web->>API: Request product details over HTTPS
  API->>Store: Query product description via PostgreSQL over TLS
  Store-->>API: Return product description
  API->>Stock: Look up availability over HTTPS
  alt Stock lookup returns before timeout
    Stock-->>API: Return availability
    API-->>Web: Return details with availability
  else Stock lookup times out
    API-->>Web: Return details with availability unknown
  end
```

**Legend:** Lifelines denote participants. Solid arrows denote requests and dashed arrows denote responses. The alternative block shows mutually exclusive outcomes.

## Deployment Example

Map the relevant system or container instances to nodes within a named environment. Include managed services and client devices where they affect the design. Include infrastructure such as proxies, load balancers, or network boundaries only when it explains a requirement or failure mode.

**C4 Deployment — Product Catalog**

```mermaid
flowchart TB
  stock["Stock Service [External Software System]<br/>Provides stock availability"]
  subgraph prod ["Production [Environment]"]
    subgraph device ["Customer Device [Deployment Node]"]
      web["Storefront [Container Instance]<br/>Browser"]
    end
    subgraph runtime ["Application Runtime [Deployment Node]"]
      api["Catalog API [Container Instance]"]
    end
    subgraph data ["Managed Data Platform [Deployment Node]"]
      store[("Catalog Store [Data Store Instance]")]
    end
  end

  web -->|"Requests product details [HTTPS]"| api
  api -->|"Reads descriptions [PostgreSQL over TLS]"| store
  api -->|"Looks up stock availability [HTTPS]"| stock
```

**Legend:** The outer group names the environment, and nested groups are deployment nodes. Rectangles show application instances or the labeled external system. The cylinder shows a data-store instance. Arrows show directed runtime interactions.

## Check Agreement Across Views

- Match names, roles, interactions, data authority, and trust boundaries across the views and related ADRs. A partial view shows only its declared scope. Give each relevant logical element a deployment mapping or explain why it is outside that view.
- Show observed, transitional, or target elements with their actual state. A new replica changes deployment without necessarily changing the logical model. Moving a responsibility to a new owned application also changes the container and affected runtime views.
- Check rendered labels, directed relationships, grouping, and legend in a compatible Mermaid renderer. Check whether each view communicates its stated scope and use the [C4 notation checklist](https://c4model.com/diagrams/checklist) for C4 views.
