> Arsip persiapan V3. Untuk versi yang berjalan, lihat README.md di akar proyek, docs/METODE.md dan docs/qa. Keputusan terbaru ada di bagian akhir docs/DECISION_LOG.md.

# EduBridge Indonesia — V3 Final Data & Development Handoff
16 Desember 2026. **Data telah diaudit dan terintegrasi; aplikasi belum diimplementasikan. Bukan paket submit.**
Judul: EduBridge Indonesia: Dashboard Analitik dan Sistem Prioritas Pemerataan Akses Pendidikan Menengah di Indonesia Berbasis Data.
Subtema Pendidikan. Tema resmi Data for Better Future: From Data to Insight, From Insight to Solution.
## Untuk Astra
Baca MASTER_PROMPT_ASTRA.md terlebih dahulu, guidebook asli, docs/IMPLEMENTATION_SPEC.md, docs/DATA_SOURCES.md, DATA_DICTIONARY.md, GEO_AUDIT.md, education audit, roadmap dan test evidence. V3 dan master prompt mengungguli bagian historis V1/V2.
Runtime utama: data/processed/province_analysis.csv (38 provinsi, 75 kolom), province_analysis_map.geojson (38 fitur), national_benchmark.csv, education_age_2025_with_national.csv, education_resources_national.csv, rapor_sma_smk_labels.csv. Semua sudah tersedia offline. Core baseline 38×26 dan map lama tetap untuk regresi.
## Reproduksi dari root, PowerShell, Python 3.12
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe prepare_data.py
.\.venv\Scripts\python.exe preliminary_analysis.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```
Instalasi memerlukan PyPI. Data olahan telah disertakan. ETL utama membaca XLSX, PDF dan GeoJSON asli serta teks ekstraksi Ikhtisar yang diarsipkan; lihat README pendidikan untuk ekstraksi ulang Poppler. 
## Struktur
data/raw: 8 XLSX asli; data/external: sumber BPS, peta, 4 PDF pendidikan + bukti ekstraksi; data/processed: CSV/GeoJSON siap runtime; docs: audit, data dictionary, rancangan, hasil uji, keputusan; reports: EDA awal; app/src/notebooks: kerangka direktori (belum implementasi); competition/guidebook: panduan; competition/submission: checklist; perbaikan.md: roadmap.
Tidak memuat KTM atau template administratif. Tim menyelesaikan administrasi sendiri. Deadline 16 Des 2026 23.59 WIB (guidebook p12); tautan pengumpulan https://forms.gle/JRfgFmwBh9vfLyWA8. 
