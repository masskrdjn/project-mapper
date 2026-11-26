---
name: project-mapper
description: Map a project or part of it from source files into Mermaid diagrams in Markdown. Use for project overviews, architecture or data diagrams, dependency maps, or workflows. Aussi utilisable pour une vue d’ensemble, un schéma d’architecture ou de données, une carte des dépendances ou un diagramme de flux.
---

# Project Mapper

For a French-language request, use the [French instructions](references/instructions.fr.md) for the workflow below. Resolve skill resources relative to the installed skill, including in a global installation.

## Define the scope

Identify the requested project, directory, module, or workflow and where to write the documentation. For a specific workflow, trace it to its response or result and preserve the branches and conditional calls in the code. Use `docs/diagrams/` at the project root unless the user specifies another directory. Ask one focused question if ambiguity prevents you from determining the scope.

## Read the source

- Start with relevant entry points, routes, imports, models, and configuration. Verify relationships and cardinalities before drawing them. Mark inferred details as “inferred” in the request’s language and briefly state the evidence.
- Exclude `.git/`, `node_modules/`, `vendor/`, `dist/`, `build/`, `target/`, and `.venv/`, plus files matching `.env*` except `.env.example`, `*.pem`, `*.key`, `id_rsa*`, `*credentials*`, and `*secret*`. Apply these exclusions both when searching and when opening files directly.
- If the scope is empty or unreadable, report it without creating files or directories. For a very large project, start with an overview and expand on request.
- Omit sensitive values wherever they appear, including ordinary files and `.env.example`. Refer to the variable or service by name in the documentation and summary without copying passwords, tokens, keys, or connection strings.

## Choose and write diagrams

Read the [diagram catalog](references/diagram-catalog.md) before choosing a Mermaid diagram type. Resolve the link from this skill file. Use the target project for source and output paths.

Produce one to five diagrams per request, with about 15 nodes or fewer per diagram. Use one diagram when the topic fits and split by subsystem when needed. Write in the language of the request. Use one Markdown file per topic, such as `architecture.md`, with these elements.

- A title and two to four sentences explaining the main elements and relationships.
- A fenced `mermaid` block and a legend when shape or color carries meaning. Give each color cue an equivalent label or shape.
- Keep node and arrow labels short and specific. If a source name can mislead readers about a component’s role, keep the name and add the role verified in the code. Label each arrow with the operation and include any mode or condition that changes its meaning.
- If crossing arrows or repeated labels make the main path hard to follow, split the diagram by subsystem or workflow. Keep secondary relationships in the accompanying text when they are useful to the requested scope.
- Paths to the source files actually consulted, relative to the project root.

Keep persistent writes within the output directory. Preserve project sources and configuration even if they are in that directory. Verify that the resolved paths of files you write stay within the output directory, including when symlinks or junctions are present.

Read the existing index and diagrams to find topics already covered. Update the matching file in place. Create or update `<output>/README.md` with a relative link and one sentence per diagram. Keep valid entries, add missing ones, and remove duplicates.

## Validation

Review the cited sources, index links, and write boundaries. Check that the text lets readers understand each diagram without seeing it.

1. Look for an installed `mmdc` using `Get-Command mmdc -ErrorAction SilentlyContinue` in PowerShell, `where.exe mmdc` in cmd, or `command -v mmdc` in a POSIX shell. Empty output or a nonzero exit code indicates it is missing. If `npx` is available and the user approves the download, use `npx -y @mermaid-js/mermaid-cli@12.2.0` in place of `mmdc`.
2. Create a temporary directory outside the repository. Run `mmdc -i <file.md> -o <tmp>/out.md` for each output file. Quote paths containing spaces. Keep `out.md` and its generated SVGs in the temporary directory. If an existing file contains multiple Mermaid blocks, copy them into separate temporary Markdown files and validate them one at a time in order. Mermaid CLI can otherwise process multiple blocks in parallel.
3. Exit code 0 confirms that the processed blocks rendered. Read failures and fix any syntax error in the first failing block in the source Markdown. Retry after each correction, up to two corrections for that block. If it still fails, stop rendering and report the file, block, diagnostic, and any later blocks that remain unchecked.
4. If rendering is unavailable because the tool is missing, the download was declined, the network is inaccessible, or Chromium is unavailable, review each block against the catalog and report “rendering not verified.”
5. Clean up temporary files after success, failure, or normal interruption. The examples below show a single render. Preserve cleanup when running several renders or retrying.

PowerShell with the Markdown path in `$file`:

```powershell
$tmp = $null
try {
    $tmp = (New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ("project-mapper-" + [guid]::NewGuid())) -ErrorAction Stop).FullName
    # Verify that $tmp is outside the repository before rendering.
    mmdc -i $file -o (Join-Path $tmp 'out.md')
    $renderExitCode = $LASTEXITCODE
} finally {
    if ($tmp -and (Test-Path -LiteralPath $tmp)) {
        Remove-Item -LiteralPath $tmp -Recurse -Force
    }
}
```

POSIX shell with the Markdown path in `file`:

```sh
(
    tmp=$(mktemp -d) || exit 1
    trap 'rm -rf -- "$tmp"' EXIT
    trap 'exit 130' INT
    trap 'exit 143' TERM
    # Verify that $tmp is outside the repository before rendering.
    mmdc -i "$file" -o "$tmp/out.md"
)
```

Readers can open the files in a Markdown preview with Mermaid support. If the audience lacks one, use `mmdc` to create an SVG or PNG in the output directory and link it from the Markdown.
