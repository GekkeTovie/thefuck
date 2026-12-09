<#
.SYNOPSIS
    Installs The Fuck for the current user: adds the extracted folder to the
    user PATH and puts an idempotent hook block in the PowerShell profile.

.DESCRIPTION
    Works for Windows PowerShell 5.1 and PowerShell 7. Needs no administrator
    rights and no Python: the folder contains a standalone `thefuck.exe`.

    Nothing outside the marked `# >>> thefuck >>>` block is ever touched, and
    running it twice is safe.

.PARAMETER Uninstall
    Removes the profile block and the PATH entry again.

.PARAMETER ProfilePath
    Profile to write to. Defaults to $PROFILE. Used by the tests.

.PARAMETER WhatIf
    Prints what would change without writing anything.
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [string]$ProfilePath = $PROFILE,
    [switch]$Uninstall
)

$ErrorActionPreference = 'Stop'

$begin = '# >>> thefuck >>>'
$end = '# <<< thefuck <<<'
$installDir = Split-Path -Parent $MyInvocation.MyCommand.Path

function Get-UserPath {
    [Environment]::GetEnvironmentVariable('Path', 'User')
}

function Set-UserPath {
    param([string]$Value)
    [Environment]::SetEnvironmentVariable('Path', $Value, 'User')
}

function Test-InUserPath {
    param([string]$Dir)
    $entries = (Get-UserPath) -split ';' | Where-Object { $_ }
    return ($entries | Where-Object { $_.TrimEnd('\') -ieq $Dir.TrimEnd('\') }).Count -gt 0
}

function Add-ToUserPath {
    param([string]$Dir)
    if (Test-InUserPath $Dir) {
        Write-Host "  - $Dir is already on your user PATH"
        return
    }
    if ($PSCmdlet.ShouldProcess('user PATH', "add $Dir")) {
        $old = Get-UserPath
        $new = if ([string]::IsNullOrWhiteSpace($old)) { $Dir } else { "$old;$Dir" }
        Set-UserPath $new
        Write-Host "  - added $Dir to your user PATH (open a new terminal to use it)"
    }
}

function Remove-FromUserPath {
    param([string]$Dir)
    if (-not (Test-InUserPath $Dir)) { return }
    if ($PSCmdlet.ShouldProcess('user PATH', "remove $Dir")) {
        $entries = (Get-UserPath) -split ';' |
            Where-Object { $_ -and ($_.TrimEnd('\') -ine $Dir.TrimEnd('\')) }
        Set-UserPath ($entries -join ';')
        Write-Host "  - removed $Dir from your user PATH"
    }
}

function Get-ProfileBlock {
    $lines = @($begin)
    $lines += '$env:THEFUCK_COMMAND = ''{0}''' -f (Join-Path $installDir 'thefuck.exe')
    $lines += '$env:PYTHONIOENCODING = ''utf-8'''
    $lines += 'Invoke-Expression (& $env:THEFUCK_COMMAND --alias | Out-String)'
    $lines += $end
    return ($lines -join [Environment]::NewLine)
}

function Remove-ProfileBlock {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path)) { return }
    $content = Get-Content -LiteralPath $Path -Raw
    if (-not $content -or -not $content.Contains($begin)) { return }

    $kept = New-Object System.Collections.Generic.List[string]
    $inside = $false
    foreach ($line in ($content -split "`r?`n")) {
        if ($line.Trim() -eq $begin) { $inside = $true; continue }
        if ($line.Trim() -eq $end) { $inside = $false; continue }
        if (-not $inside) { $kept.Add($line) }
    }

    if ($PSCmdlet.ShouldProcess($Path, 'remove the thefuck block')) {
        Set-Content -LiteralPath $Path -Value ($kept -join [Environment]::NewLine)
        Write-Host "  - removed the thefuck block from $Path"
    }
}

if ($Uninstall) {
    Remove-ProfileBlock -Path $ProfilePath
    Remove-FromUserPath $installDir
    Write-Host 'The Fuck removed. Close this window to drop the session settings.'
    return
}

if (-not (Test-Path -LiteralPath (Join-Path $installDir 'thefuck.exe'))) {
    throw "thefuck.exe not found next to install.ps1. Extract the whole zip first."
}

if (-not (Test-Path -LiteralPath $ProfilePath)) {
    if ($PSCmdlet.ShouldProcess($ProfilePath, 'create the profile file')) {
        New-Item -ItemType File -Path $ProfilePath -Force | Out-Null
    }
}

$desiredBlock = Get-ProfileBlock
$content = Get-Content -LiteralPath $ProfilePath -Raw -ErrorAction SilentlyContinue
if ($content -and $content.Contains($desiredBlock)) {
    Write-Host "  - $ProfilePath already has an up-to-date thefuck block"
} elseif ($content -and $content.Contains($begin)) {
    $updated = New-Object System.Collections.Generic.List[string]
    $inside = $false
    foreach ($line in ($content -split "`r?`n")) {
        if ($line.Trim() -eq $begin) {
            $inside = $true
            $updated.Add($desiredBlock)
            continue
        }
        if ($line.Trim() -eq $end) { $inside = $false; continue }
        if (-not $inside) { $updated.Add($line) }
    }
    if ($PSCmdlet.ShouldProcess($ProfilePath, 'update the thefuck block')) {
        Set-Content -LiteralPath $ProfilePath -Value ($updated -join [Environment]::NewLine)
        Write-Host "  - updated the thefuck block in $ProfilePath"
    }
} elseif ($PSCmdlet.ShouldProcess($ProfilePath, 'add the thefuck block')) {
    Add-Content -LiteralPath $ProfilePath -Value ([Environment]::NewLine + $desiredBlock + [Environment]::NewLine)
    Write-Host "  - added the thefuck block to $ProfilePath"
}

Add-ToUserPath $installDir

Write-Host ''
Write-Host 'The Fuck is installed:'
Write-Host "  PowerShell : open a new window and type  fuck"
Write-Host "  cmd.exe    : open a new window and type  fuck"
Write-Host ''
Write-Host 'To remove it again:  .\install.ps1 -Uninstall'
