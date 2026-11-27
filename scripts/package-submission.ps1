<#
.SYNOPSIS
    Packages ITT633 Deliverable 3 (Network Automation Project Files) into a clean ZIP under 100 MB.
.DESCRIPTION
    Stages README.md, requirements.txt, automation/, inventory/, topology/, configs/, and tests/
    into dist\ITT633_CDCS2555B_Project_Files, filters out virtual environments, secrets, and
    heavy emulator images, and outputs dist\ITT633_CDCS2555B_Project_Files.zip.
#>

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent $PSScriptRoot
$DistDir = Join-Path $RepoRoot 'dist'
$StageDir = Join-Path $DistDir 'ITT633_CDCS2555B_Project_Files'
$ZipPath = Join-Path $DistDir 'ITT633_CDCS2555B_Project_Files.zip'
$MaxSizeMB = 100

$IncludePaths = @(
    'README.md',
    'requirements.txt',
    'automation',
    'inventory',
    'topology',
    'configs',
    'tests'
)

$ExcludedDirNames = @(
    '.venv',
    'venv',
    'env',
    '__pycache__',
    '.pytest_cache',
    'dynamips',
    'qemu',
    'vpcs'
)

$ExcludedExtensions = @(
    '.bin',
    '.image',
    '.qcow2',
    '.vmdk',
    '.vdi',
    '.ova',
    '.ovf',
    '.iso',
    '.pem',
    '.key',
    '.pyc',
    '.pyo',
    '.retry',
    '.zip'
)

if (Test-Path $StageDir) {
    Remove-Item -Recurse -Force $StageDir
}
if (Test-Path $ZipPath) {
    Remove-Item -Force $ZipPath
}

New-Item -ItemType Directory -Path $StageDir -Force | Out-Null

foreach ($relPath in $IncludePaths) {
    $srcPath = Join-Path $RepoRoot $relPath
    if (-not (Test-Path $srcPath)) {
        Write-Warning "Skipping missing path: $relPath"
        continue
    }

    $item = Get-Item $srcPath
    if (-not $item.PSIsContainer) {
        Copy-Item -Path $srcPath -Destination (Join-Path $StageDir $relPath) -Force
        continue
    }

    $destRoot = Join-Path $StageDir $relPath
    New-Item -ItemType Directory -Path $destRoot -Force | Out-Null

    Get-ChildItem -Path $srcPath -Recurse -Force | ForEach-Object {
        $fullName = $_.FullName
        $relativeSubPath = $fullName.Substring($srcPath.Length).TrimStart('\', '/')
        $pathSegments = $relativeSubPath -split '[\\/]'

        foreach ($seg in $pathSegments) {
            if ($ExcludedDirNames -contains $seg) {
                return
            }
        }

        if ($_.PSIsContainer) {
            $targetDir = Join-Path $destRoot $relativeSubPath
            if (-not (Test-Path $targetDir)) {
                New-Item -ItemType Directory -Path $targetDir -Force | Out-Null
            }
        }
        else {
            $fileName = $_.Name
            $ext = $_.Extension.ToLowerInvariant()
            if ($fileName -like '.env*' -and $fileName -ne '.env.example') {
                Write-Warning "Excluded secret file from archive: $relPath\$relativeSubPath"
                return
            }
            if ($ExcludedExtensions -contains $ext -or $fileName -like '~$*' -or $fileName -eq 'desktop.ini') {
                Write-Warning "Excluded heavy/temp file from archive: $relPath\$relativeSubPath"
                return
            }
            $targetFile = Join-Path $destRoot $relativeSubPath
            $targetParent = Split-Path -Parent $targetFile
            if (-not (Test-Path $targetParent)) {
                New-Item -ItemType Directory -Path $targetParent -Force | Out-Null
            }
            Copy-Item -Path $fullName -Destination $targetFile -Force
        }
    }
}

Compress-Archive -Path $StageDir -DestinationPath $ZipPath -CompressionLevel Optimal -Force
Remove-Item -Recurse -Force $StageDir

$zipInfo = Get-Item $ZipPath
$sizeMB = [Math]::Round($zipInfo.Length / 1MB, 3)

Write-Host "Created archive: $ZipPath ($sizeMB MB)"

if ($sizeMB -gt $MaxSizeMB) {
    Write-Error "Archive size ($sizeMB MB) exceeds the uFuture $MaxSizeMB MB limit. Remove oversized files from topology/ or tests/evidence/ before submitting."
    exit 1
}
