# Install Project Mapper

[Français](README.md)

Project Mapper turns project source files into Mermaid diagrams in Markdown. For example, “Draw a sequence diagram for the sign-in flow” produces a file such as `docs/diagrams/sign-in-flow.md` and adds its link to `docs/diagrams/README.md`. You can specify another output directory. The agent writes in the language of the request.

## Choose an installation directory

Project paths are relative to the project root. In every location below, the final `project-mapper/` directory must contain [SKILL.md](SKILL.md) and its `references/` directory ([catalog](references/diagram-catalog.md) and [validation](references/validation.md)).

| Tool | Support | User directory | Project directory | Shared directories | Frontmatter | Rule file | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code | Yes | `~/.claude/skills/` | `.claude/skills/` | Also read by Grok Build | `name` optional, `description` recommended | `CLAUDE.md` | [Claude Code](https://code.claude.com/docs/en/skills) |
| Codex | Yes | `~/.agents/skills/` | `.agents/skills/` | Project with Antigravity and Grok Build, user with Grok Build | `name` and `description` required | `AGENTS.md` | [Codex](https://developers.openai.com/codex/skills) |
| Antigravity (IDE and CLI) | Yes | `~/.gemini/config/skills/` | `.agents/skills/` | Project with Codex and Grok Build | `name` optional, `description` required | `AGENTS.md`, `GEMINI.md`, or `.agents/rules/` depending on context | [Skills](https://antigravity.google/docs/skills), [discovery](https://antigravity.google/docs/customization-discovery?tab=cli) |
| Grok Build | Yes | `~/.grok/skills/` | `.grok/skills/` | Also reads Claude Code and Codex user and project locations | `name` and `description` optional | `AGENTS.md` | [xAI](https://docs.x.ai/build/features/skills-plugins-marketplaces), [Grok Build guide](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/08-skills.md) |

The common format includes `name` and `description`, following the [Agent Skills specification](https://agentskills.io/specification): a 1–64 character lowercase name (letters, digits, hyphens) matching the folder name, and a 1–1,024 character description. Other host-specific limits depend on each implementation.

## Copy the folder

1. Pick a `skills` directory from the table. A project installation in `.agents/skills/` works for Codex, Antigravity, and Grok Build. If you also install the skill in `.claude/skills/`, check which copy Grok Build discovers first.
2. Copy the entire `project-mapper/` directory, keeping `references/` intact. From the Project Mapper repository root, the source is `./project-mapper`.
3. Open a new session in the project you want to document and select `project-mapper` from the available skills, or ask for a diagram. In Claude Code and Antigravity CLI, you can invoke `/project-mapper`. In Codex, use `$project-mapper`.

In PowerShell, a user installation for Codex looks like this:

```powershell
$skillsDir = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force -Path $skillsDir | Out-Null
Copy-Item -LiteralPath './project-mapper' -Destination $skillsDir -Recurse
```

In a POSIX shell, use `mkdir -p ~/.agents/skills && cp -R ./project-mapper ~/.agents/skills/`. To share a single source copy, symlink the whole folder with `ln -s /absolute/path/to/project-mapper ~/.agents/skills/project-mapper`.

On Windows, copying is the safest default. On NTFS, you can also create a directory junction with `New-Item -ItemType Junction -Path <target> -Target <source>` or `mklink /J <target> <source>` in `cmd` without elevation. `<source>` is the absolute path to the installable folder and `<target>` is the new `project-mapper` folder inside the `skills` directory. `mklink /D` usually requires administrator privileges or Developer Mode.

In Claude Code, if reading `references/` through a user junction is denied, allow the junction target directory for the session with `claude --add-dir C:/path/to/project-mapper`. [Claude Code CLI reference](https://code.claude.com/docs/en/cli-reference)

If your tool version does not discover the skill automatically, adapt the paths below and add the snippet to the rule file listed in the table:

```markdown
## Project Mapper
For visual documentation requests, load these instructions.
Read `C:/Users/Alice/skills/project-mapper/SKILL.md`.
Resolve `references/` from `C:/Users/Alice/skills/project-mapper/`.
Apply the skill to the current project within the requested scope.
```

If your installation still uses the former `cartographe` folder, replace it with `project-mapper` and update any shortcuts and rule-file paths.

## View and verify rendering

- **GitHub.com** renders Mermaid blocks natively. GitHub Enterprise Server has documented support since at least version 3.7. [GitHub.com](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) · [GHES 3.7](https://docs.github.com/en/enterprise-server%403.7/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
- **GitLab** renders Mermaid blocks in Markdown. Current documentation lists Mermaid 12. [GitLab Markdown](https://docs.gitlab.com/user/markdown/#mermaid)
- **VS Code** includes Mermaid rendering in its Markdown preview since version 1.121. Earlier versions can use the Markdown Preview Mermaid Support extension. [Extension repository](https://github.com/mjbvz/vscode-markdown-mermaid)

Diagram generation does not require Node.js. The [optional validation workflow](references/validation.md) uses `mmdc` when installed or `@mermaid-js/mermaid-cli@12.2.0` via `npx` with your approval. Render check artifacts are temporary. When the renderer is unavailable, Project Mapper reviews each block against the catalog and reports “rendering not verified.” [Mermaid CLI releases](https://github.com/mermaid-js/mermaid-cli/releases)
