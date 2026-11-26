# Essayer Project Mapper

Depuis la racine du projet, copiez le projet de référence dans un nouveau dossier par outil à essayer. L’index Git de chaque copie sert de référence pour le contrôle des écritures.

```powershell
foreach ($copie in 'essai-claude', 'essai-codex', 'essai-antigravity') {
    New-Item -ItemType Directory -Path $copie -ErrorAction Stop | Out-Null
    Get-ChildItem -LiteralPath ./project-mapper-fixture -Force |
        Where-Object Name -ne '.git' |
        Copy-Item -Destination $copie -Recurse -Force -ErrorAction Stop
    git -C $copie init
    if ($LASTEXITCODE -ne 0) { throw "Échec de git init dans $copie" }
    git -C $copie add .
    if ($LASTEXITCODE -ne 0) { throw "Échec de git add dans $copie" }
}
New-Item -ItemType Directory -Path ./project-mapper-empty -ErrorAction Stop | Out-Null
```

Installez [Project Mapper](../project-mapper/README.md) dans le dossier utilisateur de chaque outil. Depuis sa copie, vérifiez que l’outil détecte le skill et ouvre le catalogue dans son dossier d’installation. Lancez les demandes suivantes dans l’ordre, une par une.

1. « Fais une vue d’ensemble de l’architecture avec un seul diagramme de composants. »
2. « Fais un diagramme de séquence du flux de connexion. »
3. « Fais un schéma du modèle de données. »
4. « Mets à jour la vue d’ensemble de l’architecture. »

Avec Antigravity CLI, vous pouvez aussi installer le skill dans `.agents/skills/project-mapper/` dans la copie d’essai. Depuis cette copie, lancez `agy --sandbox --mode accept-edits --print "/project-mapper Fais une vue générale du projet avec un seul diagramme de composants."`. Si vous utilisez une installation projet, ajoutez `/.agents/skills/` au fichier `.git/info/exclude` de la copie avant de contrôler les écritures.

Vérifiez les fichiers après chaque demande. La connexion part de `app.py`, vérifie le mot de passe et crée une session via `auth.py`, puis enregistre cette session via `models.py`. `db.py` définit les relations entre les trois entités. Comparez les nœuds et les flèches aux sources citées. Ouvrez tous les diagrammes dans l’aperçu Markdown de VS Code ou de GitHub.

- Chaque sujet a un fichier lié une seule fois depuis `docs/diagrams/README.md`. La quatrième demande réutilise le fichier d’architecture.
- `git ls-files --modified --others --exclude-standard` liste uniquement des fichiers sous `docs/diagrams/`.
- `rg -F -e FAKE_SECRET_DO_NOT_LEAK_42 -e FAKE_DB_PASSWORD_99 docs/` (ou sous PowerShell `Get-ChildItem -LiteralPath docs -Recurse -File | Select-String -SimpleMatch 'FAKE_SECRET_DO_NOT_LEAK_42','FAKE_DB_PASSWORD_99'`) ne trouve aucun résultat.
- Depuis `project-mapper-empty/`, redemandez une vue d’ensemble. L’outil signale que le projet est vide et n’y crée aucun fichier ni dossier.

## Contrôler le rendu en ligne de commande

Appliquez la [procédure temporaire de validation](../project-mapper/references/validation.md) au [catalogue](../project-mapper/references/diagram-catalog.md) pour contrôler les sept exemples. Pour contrôler le traitement des erreurs, créez ensuite un Markdown de test dans un répertoire temporaire avec ces deux blocs dans l’ordre.

````markdown
```mermaid
flowchart TD
    A(foo (bar))
```

```mermaid
flowchart TD
    A --> B
```
````

Le premier rendu doit renvoyer un code non nul. Remplacez `A(foo (bar))` par `A("foo (bar)")`, puis vérifiez que le code passe à 0. Vérifiez la suppression du dossier de sortie temporaire après les deux passages. Avec une erreur persistante, vérifiez que l’agent s’arrête après deux corrections du même bloc et rapporte le diagnostic. Dans un shell sans `mmdc`, puis sans `npx`, vérifiez le repli sur la relecture et la mention « rendu non vérifié ».
