# Script PowerShell de mise à jour & publication GitHub Pages pour D4-ML
# Usage:
#   .\pipeline\publish_gh_pages.ps1 -InputFile .\data\source\mon_export.csv
#   .\pipeline\publish_gh_pages.ps1 -SkipIngest

param(
    [string]$InputFile = ".\data\demo_cycle_catalog.json",
    [string]$MappingFile = "",
    [string]$ImagesDir = "",
    [switch]$SkipIngest,
    [switch]$DeployBranch
)

$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
Set-Location $RepoRoot

if (-not $SkipIngest) {
    Write-Host "[1/3] Ingestion du catalogue depuis $InputFile ..." -ForegroundColor Cyan
    $pyArgs = @("pipeline\ingest.py", "--input", $InputFile)
    if ($MappingFile -ne "") { $pyArgs += @("--mapping", $MappingFile) }
    if ($ImagesDir -ne "") { $pyArgs += @("--images-dir", $ImagesDir) }
    & python @pyArgs
    if ($LASTEXITCODE -ne 0) { throw "Échec de l'ingestion Python." }
}

Write-Host "[2/3] Build de la PWA hors-ligne (Vite) ..." -ForegroundColor Cyan
Push-Location (Join-Path $RepoRoot "app")
$env:VITE_BASE_PATH = "./"
cmd /c npm run build
$buildCode = $LASTEXITCODE
Pop-Location
if ($buildCode -ne 0) { throw "Échec du build Vite." }

if ($DeployBranch) {
    Write-Host "[3/3] Publication propre vers la branche orpheline gh-pages (sans historique binaire) ..." -ForegroundColor Cyan
    $DistDir = Join-Path $RepoRoot "app\dist"
    $RemoteUrl = git config --get remote.origin.url
    if (-not $RemoteUrl) {
        throw "Aucun remote Git 'origin' configuré. Ajoutez votre dépôt GitHub puis relancez."
    }
    Push-Location $DistDir
    if (Test-Path ".git") { Remove-Item -Recurse -Force ".git" }
    git init -b gh-pages
    git add -A
    git commit -m "Deploy D4-ML catalog $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
    git remote add origin $RemoteUrl
    git push -f origin gh-pages
    Remove-Item -Recurse -Force ".git"
    Pop-Location
    Write-Host "[OK] Déployé sur gh-pages !" -ForegroundColor Green
} else {
    Write-Host "[3/3] Build prêt dans app\dist\. Ajoutez -DeployBranch pour pousser vers GitHub Pages (branche gh-pages)." -ForegroundColor Green
}
