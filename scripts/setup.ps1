$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
Push-Location $Root
try {
    $Python = Join-Path $Root '.venv\Scripts\python.exe'
    if (-not (Test-Path -LiteralPath $Python)) {
        if (Test-Path -LiteralPath '.venv') { throw 'Folder .venv belum siap. Gunakan ekstraksi baru agar berkas lama aman.' }
        if (Get-Command py -ErrorAction SilentlyContinue) {
            & py -3.12 -m venv .venv
        } else {
            & python -m venv .venv
        }
        if ($LASTEXITCODE -ne 0) { throw 'Pasang Python 3.12 64-bit dahulu.' }
    }
    & $Python -c "import sys; sys.exit(0 if sys.version_info[:2] == (3,12) else 1)"
    if ($LASTEXITCODE -ne 0) { throw 'Gunakan Python 3.12 di folder baru.' }
    & $Python -m pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) { throw 'Instalasi gagal. Cek koneksi dan versi Python.' }
    & $Python -m pip check
    if ($LASTEXITCODE -ne 0) { throw 'Dependensi belum konsisten.' }
    Write-Host 'Siap. Jalankan .\scripts\run.ps1'
} finally { Pop-Location }
