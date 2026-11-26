---
name: project-mapper
description: Map a project or part of it from source files into Mermaid diagrams in Markdown. Use for project overviews, architecture or data diagrams, dependency maps, or workflows. Aussi utilisable pour une vue d’ensemble, un schéma d’architecture ou de données, une carte des dépendances ou un diagramme de flux. Do not use for conceptual diagrams unrelated to source code or for code edits.
---

# Project Mapper

Write all generated documentation and replies in the language of the request. Localize status markers accordingly: use “inferred” / « déduit » for inferred details, and “rendering not verified” / « rendu non vérifié » when Mermaid CLI validation is unavailable. Resolve skill resources relative to the installed skill directory, including in a global installation.

## Define the scope

Identify the requested project, directory, module, or workflow and where to write the documentation. For a specific workflow, trace it to its response or result and preserve the branches and conditional calls in the code. Use `docs/diagrams/` at the project root unless the user specifies another directory. Ask one focused question if ambiguity prevents you from determining the scope.

## Read the source

- Start with relevant entry points, routes, imports, models, and configuration. Verify relationships and cardinalities before drawing them. Mark inferred details as “inferred” (or the equivalent in the request’s language) and briefly state the evidence.
- For a very large project or monorepo, bound initial exploration: inspect the top-level layout (depth 1–2), project manifests (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, etc.), and main entry points to build an overview, then expand on request.
- Exclude build, cache, dependency, and lock noise: `.git/`, `node_modules/`, `vendor/`, `dist/`, `build/`, `out/`, `bin/`, `obj/`, `target/`, `.venv/`, `venv/`, `__pycache__/`, `.next/`, `coverage/`, and lock files (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `Cargo.lock`, `uv.lock`).
- Exclude sensitive files: `.env*` except `.env.example`, `.env.sample`, and `.env.template`; `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*.jks`, `id_rsa*`, `id_ed25519*`, `.npmrc`, `.pypirc`, `.netrc`, `*.tfvars`, `*.sqlite`, `*.db`, and config or data files matching `*credentials*` or `*secret*` (application source files such as `secret_manager.py` remain readable). Apply all exclusions both when searching and when opening files directly.
- If the scope is empty or unreadable, report it without creating files or directories.
- Omit sensitive values wherever they appear, including ordinary files and `.env.example`/`.env.sample`/`.env.template`. Refer to the variable or service by name in the documentation and summary without copying passwords, tokens, keys, or connection strings.

## Choose and write diagrams

Read the [diagram catalog](references/diagram-catalog.md) before choosing a Mermaid diagram type. Resolve the link from this skill file. Use the target project for source and output paths.

Produce one to five diagrams per request, with about 15 nodes or fewer per diagram. Use one diagram when the topic fits and split by subsystem when needed. Use one Markdown file per topic, named in lowercase ASCII `kebab-case` without accents or spaces (such as `architecture.md` or `sign-in-flow.md`), following this structure:

````markdown
# <Topic title>

<2 to 4 sentences explaining the main elements and relationships.>

```mermaid
<diagram>
```

<!-- Optional legend when shape or color carries meaning -->

## Sources

- `path/from/project/root.ext`
````

Follow these diagram rules:

- Keep node and arrow labels short and specific. If a source name can mislead readers about a component’s role, keep the name and add the role verified in the code. Label each arrow with the operation and include any mode or condition that changes its meaning.
- When shape or color carries meaning, include a legend and give each color cue an equivalent label or shape.
- If crossing arrows or repeated labels make the main path hard to follow, split the diagram by subsystem or workflow. Keep secondary relationships in the accompanying text when they are useful to the requested scope.
- List only source files actually consulted, as project-root-relative paths in backticks.

Keep persistent writes within the output directory. Preserve project sources and configuration even if they are in that directory. Verify that the resolved paths of files you write stay within the output directory, including when symlinks or junctions are present.

Read the existing index and diagrams to find topics already covered. Update the matching file in place. Create or update `<output>/README.md` with a relative link and one sentence per diagram. Keep valid entries, add missing ones, and remove duplicates or broken links.

## Validation

Review the cited sources, index links, and write boundaries. Check that the text lets readers understand each diagram without seeing it.

Follow the [validation procedure](references/validation.md) to verify Mermaid rendering with `mmdc` (or `npx -y @mermaid-js/mermaid-cli@12.2.0` if approved), handle multi-block files, retry at most twice per failing block, clean up temporary files, or fall back to a catalog review with “rendering not verified” (or its localized equivalent).

Readers can open the files in a Markdown preview with Mermaid support. If the audience lacks one, use `mmdc` to create an SVG or PNG in the output directory and link it from the Markdown.
