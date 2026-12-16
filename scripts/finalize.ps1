# Requires Microsoft Word desktop with Times New Roman. No network submission.
param([Parameter(Mandatory=$true)][string]$DashboardUrl)
$ErrorActionPreference = 'Stop'
$UriValue = [System.Uri]$DashboardUrl
if (-not $UriValue.IsAbsoluteUri -or $UriValue.Scheme -ne 'https' -or $UriValue.IsLoopback -or $UriValue.UserInfo -or $UriValue.Host -notmatch '\.' -or $DashboardUrl -match '\s') {
    throw 'Gunakan URL dashboard HTTPS publik tanpa kredensial.'
}
$Folder = Join-Path (Split-Path -Parent $PSScriptRoot) 'competition\submission'
$Destination = Join-Path $Folder 'final'
[void][System.IO.Directory]::CreateDirectory($Destination)
$Slug = 'Daemon_InstitutTeknologiDel'
$Doc = $null
$Word = $null
$DashboardPdf = Join-Path $Destination "DASHBOARD_$Slug.pdf"
$SummaryPdf = Join-Path $Destination "RINGKASAN_$Slug.pdf"
if ((Test-Path -LiteralPath $DashboardPdf) -or (Test-Path -LiteralPath $SummaryPdf)) {
    throw 'PDF lama masih ada. Pindahkan hasil sebelumnya sebelum mengekspor ulang.'
}
Add-Type -AssemblyName System.Drawing
$Fonts = New-Object System.Drawing.Text.InstalledFontCollection
if ($Fonts.Families.Name -notcontains 'Times New Roman') { throw 'Times New Roman belum terpasang.' }
try {
    $Word = New-Object -ComObject Word.Application
    $Word.Visible = $false
    $Word.DisplayAlerts = 0
    $Doc = $Word.Documents.Open((Join-Path $Folder "drafts\DRAF_DASHBOARD_$Slug.docx"),$false,$true)
    $Range = $Doc.Content
    if (-not $Range.Find.Execute('DRAF UNTUK TIM. Tautan publik belum tersedia. Jangan kirim berkas ini.')) {
        throw 'Penanda draf tidak ditemukan. Periksa dokumen secara manual.'
    }
    $Link = $Doc.Hyperlinks.Add($Range,$DashboardUrl,'','Buka EduBridge Indonesia',$DashboardUrl)
    $Link.Range.Font.Name = 'Times New Roman'
    $Link.Range.Font.Size = 12
    $Link.Range.Font.Color = 0
    $Doc.Repaginate()
    if ($Doc.ComputeStatistics(2) -ne 1 -or $Doc.Hyperlinks.Count -lt 1 -or $Doc.Content.Text.Contains('DRAF UNTUK TIM')) { throw 'Periksa tautan dan tata letak.' }
    $Doc.ExportAsFixedFormat($DashboardPdf,17)
    $Doc.Close(0)
    $Doc = $null
    $Doc = $Word.Documents.Open((Join-Path $Folder "drafts\RINGKASAN_$Slug.docx"),$false,$true)
    $Doc.Repaginate()
    if ($Doc.ComputeStatistics(2) -gt 3) { throw 'Ringkasan melampaui 3 halaman. Tinjau tata letak di Word.' }
    $Doc.ExportAsFixedFormat($SummaryPdf,17)
    Write-Host 'Periksa PDF di competition\submission\final dan uji URL tanpa login.'
} finally {
    if ($null -ne $Doc) { $Doc.Close(0) }
    if ($null -ne $Word) { $Word.Quit() }
}
