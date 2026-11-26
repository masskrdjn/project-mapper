# Install Project Mapper

[Français](README.md)

Project Mapper turns project source files into Mermaid diagrams in Markdown. For example, “Draw a sequence diagram for the sign-in flow” can produce `docs/diagrams/sign-in.md` and add a link to `docs/diagrams/README.md`. You can specify another output directory. The agent writes in the language of the request.

## Choose an installation directory

Project paths are relative to the project root. Copy the entire `project-mapper/` directory so that [SKILL.md](SKILL.md) and its `references/` directory stay together.

| Tool | User directory | Project directory |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Antigravity | `~/.gemini/config/skills/` | `.agents/skills/` |
| Grok Build | `~/.grok/skills/` | `.grok/skills/` or `.agents/skills/` |

From the repository root, a Codex user installation in PowerShell looks like this.

```powershell
$skillsDir = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force -Path $skillsDir | Out-Null
Copy-Item -LiteralPath './project-mapper' -Destination $skillsDir -Recurse
```

On a POSIX shell, use `mkdir -p ~/.agents/skills && cp -R ./project-mapper ~/.agents/skills/`. You can also link the entire folder with `ln -s /absolute/path/to/project-mapper ~/.agents/skills/project-mapper`.

If your installation still uses the former `cartographe` folder, replace it with `project-mapper` and update any shortcuts and rule-file paths.

## Use the skill

Start a new session in the project you want to document and ask for a diagram. In Codex, invoke `$project-mapper`. In Claude Code or Antigravity CLI, invoke `/project-mapper`.

Open the resulting Markdown in a Mermaid-compatible preview. The [validation workflow](SKILL.md#validation) uses Mermaid CLI when available and reports when it could only review the diagram source.
