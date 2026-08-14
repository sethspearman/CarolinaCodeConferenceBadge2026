[CmdletBinding()]
param(
    [ValidatePattern('^[A-Za-z]:?$')]
    [string]$DriveLetter
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$sourceRoot = $PSScriptRoot

if ($DriveLetter) {
    $letter = $DriveLetter.TrimEnd(':').ToUpperInvariant()
    $volume = Get-Volume -DriveLetter $letter -ErrorAction Stop
    if ($volume.FileSystemLabel -ne 'CIRCUITPY') {
        throw "Drive ${letter}: is labeled '$($volume.FileSystemLabel)', not 'CIRCUITPY'."
    }
} else {
    $volumes = @(Get-Volume -FileSystemLabel 'CIRCUITPY' -ErrorAction SilentlyContinue |
        Where-Object { $_.DriveLetter })

    if ($volumes.Count -eq 0) {
        throw 'No mounted drive labeled CIRCUITPY was found. Connect the badge and try again.'
    }
    if ($volumes.Count -gt 1) {
        $letters = ($volumes | ForEach-Object { "$($_.DriveLetter):" }) -join ', '
        throw "More than one CIRCUITPY drive was found ($letters). Rerun with -DriveLetter X."
    }
    $volume = $volumes[0]
    $letter = $volume.DriveLetter
}

$targetRoot = "${letter}:\"
Write-Host "Deploying badge runtime files to $targetRoot"

function Copy-BadgeDirectory {
    param([Parameter(Mandatory)][string]$Name)

    $source = Join-Path $sourceRoot $Name
    $target = Join-Path $targetRoot $Name
    if (-not (Test-Path -LiteralPath $source -PathType Container)) {
        throw "Required source directory is missing: $source"
    }

    New-Item -ItemType Directory -Path $target -Force | Out-Null
    Get-ChildItem -LiteralPath $source -Force | ForEach-Object {
        Copy-Item -LiteralPath $_.FullName -Destination $target -Recurse -Force
    }
    Write-Host "  Copied $Name\"
}

# Copy dependencies and assets before code.py; saving code.py triggers reload.
Copy-BadgeDirectory 'lib'
Copy-BadgeDirectory 'img'
Copy-BadgeDirectory 'samples'

$settingsSource = Join-Path $sourceRoot 'settings.toml'
if (Test-Path -LiteralPath $settingsSource -PathType Leaf) {
    Copy-Item -LiteralPath $settingsSource -Destination (Join-Path $targetRoot 'settings.toml') -Force
    Write-Host '  Copied settings.toml'
} else {
    Write-Warning 'No settings.toml found; Wi-Fi credentials were not deployed.'
}

$codeSource = Join-Path $sourceRoot 'code.py'
if (-not (Test-Path -LiteralPath $codeSource -PathType Leaf)) {
    throw "Required source file is missing: $codeSource"
}
Copy-Item -LiteralPath $codeSource -Destination (Join-Path $targetRoot 'code.py') -Force
Write-Host '  Copied code.py (badge will reload)'
Write-Host 'Deployment complete.'
