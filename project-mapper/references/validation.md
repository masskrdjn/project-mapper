# Mermaid validation procedure

Use this procedure to verify that generated Mermaid blocks render cleanly with Mermaid CLI (`mmdc`) without leaving temporary files in the target repository.

## Steps

1. Look for an installed `mmdc` using `Get-Command mmdc -ErrorAction SilentlyContinue` in PowerShell, `where.exe mmdc` in `cmd`, or `command -v mmdc` in a POSIX shell. Empty output or a nonzero exit code indicates it is missing. If `npx` is available and the user approves the download (note that Mermaid CLI may also download Chromium), use `npx -y @mermaid-js/mermaid-cli@12.2.0` in place of `mmdc`.
2. Create a temporary directory **outside the repository** and verify that its resolved path is not inside the repository root. Run `mmdc -i <file.md> -o <tmp>/out.md` for each output file. Quote paths containing spaces. Keep `out.md` and its generated SVGs in the temporary directory. If a file contains multiple Mermaid blocks, copy them into separate temporary Markdown files and validate them one at a time in order (Mermaid CLI can otherwise process blocks in parallel).
3. Exit code `0` confirms that the processed blocks rendered (`$LASTEXITCODE` in PowerShell). On a nonzero exit code, read the diagnostic and fix any syntax error in the first failing block in the source Markdown. Retry after each correction, up to two corrections for that block. If it still fails, stop rendering and report the file, block, diagnostic, and any later blocks that remain unchecked.
4. If rendering is unavailable because the tool is missing, the download was declined, the network is inaccessible, or Chromium is unavailable, review each block against the [diagram catalog](diagram-catalog.md) and report “rendering not verified” (or its equivalent in the request’s language, e.g., « rendu non vérifié »).
5. Clean up temporary files after success, failure, or normal interruption. The examples below show a single render; preserve the same cleanup when running several renders or retrying.

## PowerShell example

With the Markdown path in `$file` and the repository root in `$repoRoot`:

```powershell
$tmp = $null
$renderExitCode = 1
try {
    $resolvedRepo = (Resolve-Path -LiteralPath $repoRoot).Path.TrimEnd('\', '/')
    $tmp = (New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ("project-mapper-" + [guid]::NewGuid())) -ErrorAction Stop).FullName
    $resolvedTmp = (Resolve-Path -LiteralPath $tmp).Path.TrimEnd('\', '/')
    if ($resolvedTmp -eq $resolvedRepo -or $resolvedTmp.StartsWith($resolvedRepo + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Temporary directory $resolvedTmp is inside repository $resolvedRepo."
    }
    mmdc -i $file -o (Join-Path $tmp 'out.md')
    $renderExitCode = $LASTEXITCODE
} finally {
    if ($tmp -and (Test-Path -LiteralPath $tmp)) {
        Remove-Item -LiteralPath $tmp -Recurse -Force
    }
}
exit $renderExitCode
```

## POSIX shell example

With the Markdown path in `file` and the repository root in `repo_root`:

```sh
(
    resolved_repo=$(cd -- "$repo_root" && pwd -P) || exit 1
    tmp=$(mktemp -d) || exit 1
    trap 'rm -rf -- "$tmp"' EXIT
    trap 'exit 130' INT
    trap 'exit 143' TERM
    resolved_tmp=$(cd -- "$tmp" && pwd -P) || exit 1
    case "$resolved_tmp" in
        "$resolved_repo"|"$resolved_repo"/*)
            echo "Temporary directory $resolved_tmp is inside repository $resolved_repo." >&2
            exit 1
            ;;
    esac
    mmdc -i "$file" -o "$tmp/out.md"
)
```
