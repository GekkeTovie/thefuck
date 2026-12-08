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

$current = Get-Content -LiteralPath $profilePath -Raw -ErrorAction SilentlyContinue
if ($current -and $current.Contains($begin)) {
    Write-Host "  - $profilePath already contains the thefuck block, leaving it alone"
} else {
    $block = @(
        $begin
        '$env:THEFUCK_COMMAND = ''{0}''' -f $env:THEFUCK_COMMAND
        '$env:PYTHONIOENCODING = ''utf-8'''
        'iex "$(& $env:THEFUCK_COMMAND --alias)"'
        $end
    ) -join [Environment]::NewLine
    Add-Content -LiteralPath $profilePath -Value ([Environment]::NewLine + $block + [Environment]::NewLine)
    Write-Host "  - added the thefuck block to $profilePath"
}

Invoke-Expression (& $env:THEFUCK_COMMAND --alias | Out-String)
Write-Host "  - fuck is ready in this session"
& fuck @args
