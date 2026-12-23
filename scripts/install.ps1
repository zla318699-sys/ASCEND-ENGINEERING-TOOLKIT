param([ValidateSet('Antigravity','Codex','OpenCode','ChatGPT')][string]$Target='Antigravity',[switch]$Apply)
$ErrorActionPreference='Stop'
Write-Host "Target: $Target"
if (!$Apply) { Write-Host 'DRY RUN ONLY. No files copied, dependencies installed or connections created.'; Write-Host 'Review README.md and individual registry entries; use -Apply only after adapting a scoped installation manifest.'; exit 0 }
throw 'SAFE STOP: No verified target-specific installation mapping has been approved. Explicit configuration and audit required.'
