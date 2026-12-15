<#
.SYNOPSIS
  Windows wrapper for install.py (same arguments). Needs Python 3.8+.

.EXAMPLE
  .\install.ps1 --list
  .\install.ps1 --category FRONTEND --preset core --project
  .\install.ps1 --all --preset core --dry-run
#>
$py = $null
foreach ($cand in @(@('py', '-3'), @('python3'), @('python'))) {
    if (Get-Command $cand[0] -ErrorAction SilentlyContinue) { $py = $cand; break }
}
if (-not $py) { Write-Error 'Python 3 not found. Install it from https://www.python.org/downloads/'; exit 1 }
$pyArgs = @()
if ($py.Count -gt 1) { $pyArgs = $py[1..($py.Count - 1)] }
& $py[0] @pyArgs (Join-Path $PSScriptRoot 'install.py') @args
exit $LASTEXITCODE
