# Optional formal verification script for Lean 4 (requires `lean` in PATH or elan)
$repoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$leanFiles = @(
    (Join-Path $repoRoot "src\formal_verification\lean_verification.lean"),
    (Join-Path $repoRoot "src\formal_verification\extended_formalization.lean")
)
$leanBin = if (Get-Command lean -ErrorAction SilentlyContinue) { "lean" } elseif (Test-Path "$env:USERPROFILE\.elan\bin\lean.exe") { "$env:USERPROFILE\.elan\bin\lean.exe" } else { $null }
if (-not $leanBin) {
    Write-Warning "Lean 4 binary not found. Install elan/lean 4.28.0+ to run formal verification."
    exit 1
}
foreach ($f in $leanFiles) {
    & $leanBin $f
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
$mathlibProj = Join-Path $repoRoot "formalization\mathlib_project"
$lakeBin = if (Get-Command lake -ErrorAction SilentlyContinue) { "lake" } elseif (Test-Path "$env:USERPROFILE\.elan\bin\lake.exe") { "$env:USERPROFILE\.elan\bin\lake.exe" } else { $null }
if (-not $lakeBin) {
    Write-Warning "Lake binary not found. Install elan/lake to build formalization/mathlib_project."
    exit 1
}
Push-Location $mathlibProj
try {
    $pkgOverride = Join-Path $mathlibProj "packages.local.json"
    if (Test-Path $pkgOverride) {
        & $lakeBin --packages=packages.local.json build TresTiempos
    } else {
        & $lakeBin build TresTiempos
    }
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
} finally {
    Pop-Location
}
