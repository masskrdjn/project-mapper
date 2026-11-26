# Installer Project Mapper

[English](README.en.md)

Project Mapper transforme les sources d’un projet en diagrammes Mermaid dans des fichiers Markdown. Par exemple, « Fais-moi un diagramme de séquence du flux de connexion » produit un fichier tel que `docs/diagrams/connexion.md` et ajoute son lien à `docs/diagrams/README.md`. Vous pouvez demander un autre dossier de sortie.

## Choisir un emplacement

Les chemins projet sont relatifs à sa racine. Dans chaque chemin du tableau, le dossier final `project-mapper/` doit contenir [SKILL.md](SKILL.md) et le dossier `references/` ([catalogue](references/diagram-catalog.md) et [validation](references/validation.md)).

| Outil | Prise en charge | Dossier utilisateur | Dossier projet | Dossiers partagés | Frontmatter | Fichier de règles | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code | Oui | `~/.claude/skills/` | `.claude/skills/` | Lus aussi par Grok Build | `name` facultatif, `description` recommandée | `CLAUDE.md` | [Claude Code](https://code.claude.com/docs/en/skills) |
| Codex | Oui | `~/.agents/skills/` | `.agents/skills/` | Projet avec Antigravity et Grok Build, utilisateur avec Grok Build | `name` et `description` requis | `AGENTS.md` | [Codex](https://developers.openai.com/codex/skills) |
| Antigravity (IDE et CLI) | Oui | `~/.gemini/config/skills/` | `.agents/skills/` | Projet avec Codex et Grok Build | `name` facultatif, `description` requise | `AGENTS.md`, `GEMINI.md` ou `.agents/rules/` selon le contexte | [Skills](https://antigravity.google/docs/skills), [découverte](https://antigravity.google/docs/customization-discovery?tab=cli) |
| Grok Build | Oui | `~/.grok/skills/` | `.grok/skills/` | Lit aussi les emplacements projet et utilisateur de Claude Code et de Codex | `name` et `description` facultatifs | `AGENTS.md` | [xAI](https://docs.x.ai/build/features/skills-plugins-marketplaces), [guide Grok Build](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/08-skills.md) |

Le format commun retenu contient `name` et `description`. Il suit les limites du [standard Agent Skills](https://agentskills.io/specification) avec un nom de 1 à 64 caractères (minuscules, chiffres et tirets) qui correspond au dossier, et une description de 1 à 1 024 caractères. Claude Code précise un maximum de 64 caractères pour `name` et de 1 024 pour `description`. Les autres limites propres aux hôtes dépendent de leur implémentation.

## Copier le dossier

1. Choisissez un dossier `skills` dans le tableau. Une installation projet dans `.agents/skills/` suffit pour Codex, Antigravity et Grok Build. Si vous installez aussi le skill dans `.claude/skills/`, vérifiez quelle copie Grok Build découvre en priorité.
2. Copiez le dossier `project-mapper/` complet, en conservant `references/`. Depuis la racine du dépôt Project Mapper, la source est `./project-mapper`.
3. Ouvrez une nouvelle session dans le projet à documenter et sélectionnez `project-mapper` dans les skills disponibles, ou demandez un schéma. Dans Claude Code et Antigravity CLI, vous pouvez appeler `/project-mapper`. Dans Codex, utilisez `$project-mapper`.

Sous PowerShell, une installation utilisateur pour Codex peut se faire ainsi :

```powershell
$skillsDir = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force -Path $skillsDir | Out-Null
Copy-Item -LiteralPath './project-mapper' -Destination $skillsDir -Recurse
```

Sous POSIX, utilisez `cp -R ./project-mapper ~/.agents/skills/` après création du dossier parent. Si vous voulez partager la même source, reliez le dossier entier avec `ln -s /chemin/absolu/project-mapper ~/.agents/skills/project-mapper`.

Sous Windows, la copie convient par défaut. Sur NTFS, vous pouvez aussi créer une jonction avec `New-Item -ItemType Junction -Path <cible> -Target <source>` ou `mklink /J <cible> <source>` dans `cmd`, sans élévation. La source est le chemin absolu du dossier installable et la cible est le nouveau dossier `project-mapper` sous le dossier `skills`. `mklink /D` exige en général des droits d’administrateur ou le mode Développeur.

Dans Claude Code, si la lecture du catalogue est refusée avec une jonction utilisateur, ajoutez le dossier source de cette jonction aux dossiers autorisés avec `claude --add-dir C:/chemin/vers/project-mapper`. L’option vaut pour la session lancée. [Options de Claude Code](https://code.claude.com/docs/en/cli-reference)

Si votre version ne découvre pas le skill, adaptez le chemin dans cet extrait et ajoutez-le au fichier de règles indiqué dans le tableau.

```markdown
## Project Mapper
Pour une demande de documentation visuelle, charge les instructions suivantes.
Lis `C:/Users/Alice/skills/project-mapper/SKILL.md`.
Résous `references/` depuis `C:/Users/Alice/skills/project-mapper/`.
Applique le skill au projet courant, dans le périmètre demandé.
```

Si votre installation utilise encore l’ancien dossier `cartographe`, remplacez-le par `project-mapper` et mettez à jour vos raccourcis et fichiers de règles.

## Lire et vérifier le rendu

- **GitHub.com** affiche les blocs Mermaid. GitHub Enterprise Server les documente au moins depuis la version 3.7. [GitHub.com](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) · [GHES 3.7](https://docs.github.com/en/enterprise-server%403.7/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
- **GitLab** affiche les blocs Mermaid en Markdown. La documentation actuelle indique Mermaid 12. [GitLab Markdown](https://docs.gitlab.com/user/markdown/#mermaid)
- **VS Code** intègre le rendu dans son aperçu Markdown depuis la version 1.121. Pour une version antérieure, l’extension Markdown Preview Mermaid Support peut fournir cet aperçu. [Dépôt de l’extension](https://github.com/mjbvz/vscode-markdown-mermaid)

La génération fonctionne sans Node.js. La [validation facultative](references/validation.md) utilise `mmdc` s’il est installé ou `@mermaid-js/mermaid-cli@12.2.0` via `npx` avec votre accord. Les fichiers du rendu de contrôle sont temporaires. Si le moteur est indisponible, Project Mapper effectue une relecture et indique « rendu non vérifié ». [Versions de Mermaid CLI](https://github.com/mermaid-js/mermaid-cli/releases)
