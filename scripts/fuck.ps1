# Installs the `fuck` function in the current PowerShell session and, when
# possible, adds an idempotent block to $PROFILE so it survives restarts.
$ErrorActionPreference = 'Stop'

$thefuck = Get-Command thefuck -ErrorAction SilentlyContinue
if (-not $thefuck) {
    Write-Error "thefuck is not on your PATH. Run install.ps1 from the extracted folder, or add that folder to PATH."
    exit 1
}

$env:THEFUCK_COMMAND = $thefuck.Source
$env:TF_SHELL = 'powershell'
$env:PYTHONIOENCODING = 'utf-8'

$begin = '# >>> thefuck >>>'
$end = '# <<< thefuck <<<'
$profilePath = $PROFILE

if (-not (Test-Path -LiteralPath $profilePath)) {
    New-Item -ItemType File -Path $profilePath -Force | Out-Null
}

$block = @(
    $begin
    '$env:THEFUCK_COMMAND = ''{0}''' -f $env:THEFUCK_COMMAND
    '$env:PYTHONIOENCODING = ''utf-8'''
    'Invoke-Expression (& $env:THEFUCK_COMMAND --alias | Out-String)'
    $end
) -join [Environment]::NewLine

$current = Get-Content -LiteralPath $profilePath -Raw -ErrorAction SilentlyContinue
if ($current -and $current.Contains($block)) {
    Write-Host "  - $profilePath already contains an up-to-date thefuck block"
} elseif ($current -and $current.Contains($begin)) {
    $updated = New-Object System.Collections.Generic.List[string]
    $inside = $false
    foreach ($line in ($current -split "`r?`n")) {
        if ($line.Trim() -eq $begin) {
            $inside = $true
            $updated.Add($block)
            continue
        }
        if ($line.Trim() -eq $end) { $inside = $false; continue }
        if (-not $inside) { $updated.Add($line) }
    }
    Set-Content -LiteralPath $profilePath -Value ($updated -join [Environment]::NewLine)
    Write-Host "  - updated the thefuck block in $profilePath"
} else {
    Add-Content -LiteralPath $profilePath -Value ([Environment]::NewLine + $block + [Environment]::NewLine)
    Write-Host "  - added the thefuck block to $profilePath"
}

$aliasCode = (& $env:THEFUCK_COMMAND --alias | Out-String)
Invoke-Expression ($aliasCode -replace '^function\s+', 'function global:')
Write-Host "  - fuck is ready in this session"
