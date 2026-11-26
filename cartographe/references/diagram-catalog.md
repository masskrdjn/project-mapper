# Catalogue Mermaid

Choisis le diagramme d’après la question posée. Garde une explication en Markdown et nomme les liens qui portent le sens. Si tu utilises des couleurs, donne la même indication avec des mots ou des formes.

Les exemples ci-dessous ont tous le statut « non utilisé » pour `accTitle` et `accDescr`. Ajoute ces directives seulement si le type et le moteur de rendu visés ont été vérifiés ensemble. Pour `mindmap`, conserve l’explication en Markdown.

## Architecture et composants

Pour situer les composants et leurs frontières, groupe les éléments d’un sous-système avec `subgraph`. Nomme le rôle de chaque flèche.

```mermaid
flowchart TD
    Browser["Navigateur"] -->|HTTPS| Web
    subgraph App["Application"]
        Web["Routes"] --> Service["Service de notes"]
    end
    Service --> Store[("Base de données")]
```

## Déroulé d’une requête

Pour suivre une requête dans le temps, déclare les participants puis les appels. Utilise `alt` et `else` si deux branches méritent d’être expliquées.

```mermaid
sequenceDiagram
    actor Client
    participant API as Routes
    participant Auth as Authentification
    Client->>API: POST /login
    API->>Auth: Vérifier les identifiants
    Auth-->>API: Renvoyer la session
    API-->>Client: Confirmer la connexion
```

## Modèle de données

Pour représenter les entités et leurs cardinalités, utilise `erDiagram`. Déduis les cardinalités des clés et contraintes, puis identifie les éventuelles hypothèses.

```mermaid
erDiagram
    USER ||--o{ NOTE : possede
    USER ||--o{ SESSION : ouvre
    NOTE {
        int id PK
        int user_id FK
    }
```

## Structure objet

Pour montrer comment des classes se composent, collaborent ou héritent, utilise `classDiagram`. Garde seulement les membres qui expliquent la relation.

```mermaid
classDiagram
    class NoteService {
        +listNotes()
    }
    class NoteRepository
    NoteService --> NoteRepository : consulte
```

## Cycle de vie

Pour montrer les états autorisés et les événements qui les déclenchent, utilise `stateDiagram-v2`. `[*]` marque l’entrée ou la sortie du cycle.

```mermaid
stateDiagram-v2
    [*] --> Brouillon
    Brouillon --> Publique: publier
    Publique --> Archivee: archiver
    Archivee --> [*]
```

## Arborescence ou carte conceptuelle

Pour ranger les parties d’un tout sans indiquer de flux, utilise `mindmap`. Aligne les éléments de même niveau et utilise une indentation régulière.

```mermaid
mindmap
    root((Application))
        routes[Routes HTTP]
            connexion[Connexion]
        stockage[Stockage]
            notes[Notes]
```

## Dépendances entre modules

Pour montrer qui importe ou appelle qui, utilise `flowchart LR`. Donne la même direction à toutes les flèches de dépendance.

```mermaid
flowchart LR
    Routes["app.py"] -->|importe| Auth["auth.py"]
    Routes -->|importe| Models["models.py"]
    Auth -->|utilise| Models
    Models -->|utilise| DB["db.py"]
```

## Pièges de syntaxe

- Sépare identifiants et libellés. Garde des identifiants courts sans espace et évite `end` en minuscules comme identifiant. Utilise `end` pour fermer les groupes qui l’exigent.
- Pour un `flowchart`, mets entre guillemets les libellés contenant des parenthèses ou des caractères spéciaux, par exemple `A("foo (bar)")`. `A(foo (bar))` est un exemple invalide. Pour les autres types, reprends les formes de libellé et d’alias de leur exemple.
- Termine chaque bloc Markdown sur sa propre ligne. Si un moteur ancien refuse un type, garde le texte d’accompagnement et vérifie un autre type ou un rendu statique selon le lecteur.
