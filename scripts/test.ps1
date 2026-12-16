$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
$Python = Join-Path $Root '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $Python)) { throw 'Jalankan .\scripts\setup.ps1 dahulu.' }
Push-Location $Root
try {
    $env:PYTHONUTF8 = '1'
    & $Python -m unittest discover -s tests -v
    if ($LASTEXITCODE -ne 0) { throw 'Proses test gagal. Periksa pesan di atas.' }
} finally { Pop-Location }
