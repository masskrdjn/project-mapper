# Mermaid diagram catalog

Choose the diagram that answers the question. Include a Markdown explanation and label meaningful relationships. If color carries meaning, convey the same information with words or shapes.

The examples omit `accTitle` and `accDescr`. Add these directives only after verifying that the selected diagram type supports them in the target renderer. Keep the Markdown explanation for mind maps.

## Quick selection

| Question | Diagram type | Use when |
| --- | --- | --- |
| How are components structured and connected? | `flowchart TD` | System overview, layers, external services, subsystem boundaries |
| How does a request or interaction unfold step by step? | `sequenceDiagram` | Ordered calls across participants, error/conditional branches |
| What are the data entities and cardinalities? | `erDiagram` | Tables, models, foreign keys, relationships |
| How do classes collaborate or inherit? | `classDiagram` | Object-oriented structure, composition, inheritance |
| What states and transitions govern an entity? | `stateDiagram-v2` | Finite lifecycle, status transitions, triggers |
| How do concepts or areas group hierarchically? | `mindmap` | Non-directional taxonomy (check renderer support first) |
| Which modules import or call which? | `flowchart LR` | Static or runtime dependency graph |

## Architecture and components

Use `subgraph` to group components by subsystem and show their boundaries. Label every arrow with the role or operation of the connection.

```mermaid
flowchart TD
    Browser["Browser"] -->|HTTPS| Web
    subgraph App["Application"]
        Web["Routes"] -->|delegates| Service["Notes service"]
    end
    Service -->|reads and writes| Store[("Database")]
```

## Request flow

Declare the participants and show their calls in order. Use `alt` and `else` when two branches need explaining.

```mermaid
sequenceDiagram
    actor Client
    participant API as Routes
    participant Auth as Authentication
    Client->>API: POST /login
    API->>Auth: Verify credentials
    Auth-->>API: Return session
    API-->>Client: Confirm sign-in
```

## Data model

Use `erDiagram` for entities and cardinalities. Derive cardinalities from keys and constraints and mark any assumptions.

```mermaid
erDiagram
    USER ||--o{ NOTE : owns
    USER ||--o{ SESSION : opens
    NOTE {
        int id PK
        int user_id FK
    }
```

## Class structure

Use `classDiagram` to show composition, collaboration, or inheritance. Include only members that explain a relationship.

```mermaid
classDiagram
    class NoteService {
        +listNotes()
    }
    class NoteRepository
    NoteService --> NoteRepository : queries
```

## Lifecycle

Use `stateDiagram-v2` for states and the events that trigger transitions. `[*]` marks the start or end.

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Published: publish
    Published --> Archived: archive
    Archived --> [*]
```

## Hierarchy or concept map

Use `mindmap` to group related concepts without implying a flow. Use consistent indentation for nodes at the same level. Note that `mindmap` has narrower support than the other types; if the target renderer does not support it, use `flowchart` instead.

```mermaid
mindmap
    root((Application))
        routes[HTTP routes]
            login[Sign-in]
        storage[Storage]
            notes[Notes]
```

## Module dependencies

Use `flowchart LR` to show which modules import or call others. Keep dependency arrows consistent in direction.

```mermaid
flowchart LR
    Routes["app.py"] -->|imports| Auth["auth.py"]
    Routes -->|imports| Models["models.py"]
    Auth -->|uses| Models
    Models -->|uses| DB["db.py"]
```

## Syntax pitfalls

- Keep identifiers distinct from labels. Use short ASCII identifiers without spaces or accents (especially in `erDiagram` and `stateDiagram-v2`), and reserve lowercase `end` for closing constructs that require it.
- Never give a node inside a `subgraph` the same identifier as the `subgraph` itself.
- In a `flowchart`, quote labels with parentheses or special characters, as in `A("foo (bar)")` (not `A(foo (bar))`). For other diagram types, follow their examples for labels and aliases.
- Put the closing fence of each Markdown block on its own line. If an older renderer rejects a diagram type, keep the explanation and verify another type or a static render suited to the audience.
