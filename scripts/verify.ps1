param([switch]$Strict)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$paths = @('README.md','AGENTS.md','registries/repositories.json','registries/technical-tools.json','docs/TECHNICAL_TOOLCHAIN.md','registries/skills.json','registries/plugins.json','registries/mcp-servers.json','design-tokens/palettes.json','docs/MASTER_BUILD_PLAN.md')
$errors = @()
foreach ($p in $paths) { $full = Join-Path $root $p; if (!(Test-Path $full)) { $errors += "Missing: $p"; continue }; if ($p.EndsWith('.json')) { try { $null = Get-Content -Raw -LiteralPath $full | ConvertFrom-Json } catch { $errors += "Invalid JSON: $p" } } }
if ($errors.Count -gt 0) { $errors | ForEach-Object { Write-Error $_ }; exit 1 }
Write-Output "PASS: toolkit manifests are present and JSON is readable. This does NOT validate installed plugins or external repositories."
