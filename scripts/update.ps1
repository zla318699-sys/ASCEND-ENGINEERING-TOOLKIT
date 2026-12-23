param([switch]$Apply)
if (!$Apply) { Write-Output 'DRY RUN. This command would check for upstream registry updates only after audit.'; exit 0 }
throw 'SAFE STOP: Updating external code automatically is disabled. Review versions, licenses, security and free-tier status first.'
