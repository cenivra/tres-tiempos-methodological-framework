param(
    [string]$PackagesDir = "$env:USERPROFILE\.elan\pkgs_v4_28_0",
    [switch]$FetchCache
)

$ErrorActionPreference = "Stop"
$proj = $PSScriptRoot
$manifest = Get-Content (Join-Path $proj "lake-manifest.json") | ConvertFrom-Json

New-Item -ItemType Directory -Force -Path $PackagesDir | Out-Null

# Clone dependencies into a short local path if not yet present, without modifying global Git config or disabling TLS
foreach ($pkg in $manifest.packages) {
    $dest = Join-Path $PackagesDir $pkg.name
    if (-not (Test-Path (Join-Path $dest ".git"))) {
        Write-Host "Cloning $($pkg.name) ($($pkg.rev)) into $dest..."
        git -c core.longpaths=true -c http.sslBackend=openssl -c http.version=HTTP/1.1 init $dest | Out-Null
        git -C $dest remote add origin $pkg.url
        git -c core.longpaths=true -c http.sslBackend=openssl -c http.version=HTTP/1.1 -C $dest fetch --depth 1 origin $pkg.rev
        git -c core.longpaths=true -C $dest checkout FETCH_HEAD
        if ($pkg.inputRev -and $pkg.inputRev.StartsWith("v")) {
            git -C $dest tag -f $pkg.inputRev HEAD | Out-Null
        }
    }
}

# Generate packages.local.json (ignored by .gitignore) without altering lakefile.toml or lake-manifest.json
$shortBase = ($PackagesDir -replace '\\', '/')
$pkgs = @()
foreach ($pkg in $manifest.packages) {
    $pkgs += [PSCustomObject]@{
        name         = $pkg.name
        type         = "path"
        dir          = "$shortBase/$($pkg.name)"
        scope        = $pkg.scope
        manifestFile = $pkg.manifestFile
        configFile   = $pkg.configFile
        inherited    = $pkg.inherited
    }
}
$jsonOut = [PSCustomObject]@{
    schemaVersion = "1.2.0"
    packages      = $pkgs
} | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText((Join-Path $proj "packages.local.json"), $jsonOut, [System.Text.UTF8Encoding]::new($false))

Write-Host "Generated packages.local.json pointing to $PackagesDir"

if ($FetchCache) {
    Push-Location $proj
    try {
        lake --packages=packages.local.json exe cache get
    } finally {
        Pop-Location
    }
}
