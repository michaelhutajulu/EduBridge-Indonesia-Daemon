# Dataset EduBridge Indonesia • Daemon, Institut Teknologi Del

Gunakan `data/processed/province_analysis.csv` sebagai tabel utama. CSV menggunakan UTF-8, koma sebagai pemisah dan titik desimal. Saat mengimpor ke Excel gunakan Data → Dari Teks/CSV dengan lokal angka yang memakai titik desimal. Kolom province adalah kunci untuk id GeoJSON. GeoJSON memakai urutan bujur dan lintang. Batas provinsi hanya untuk visualisasi.

- `docs/DATA_DICTIONARY.md` memuat arti, unit, periode dan nilai kosong. `docs/DATA_SOURCES.md` dan `data/external/education/README.md` memuat sumber serta nomor halaman. Inventaris mencatat hash dan lokasi input relatif terhadap arsip lengkap. Dokumen mentah berukuran besar disimpan dalam arsip kerja tim.
- `national_benchmark.csv`, `education_age_2025_with_national.csv`, `education_resources_national.csv` dan `rapor_sma_smk_labels.csv` melengkapi tabel utama di data/processed. Pisahkan baris Indonesia dan Luar Negeri ketika menjumlahkan.
- `reports/eda/TEMUAN.md` menjelaskan interpretasi. `scores.csv` mencatat 38 provinsi × 2 jenjang × 3 skenario. Lihat stability_SMA dan stability_SMK untuk peringkat.
- Peta adaptasi denyherianto berlisensi CC BY 4.0. Nama diselaraskan dan geometri Papua Barat serta Maluku diperbaiki. Rincian tersedia di `docs/GEO_AUDIT.md` dan `data/external/geospatial/DATA_LICENSE.md`. Lisensi peta hanya berlaku untuk data geospasial.
- Jalankan `python scripts/verify.py` dari folder ini untuk memeriksa integritas berkas. Reproduksi lengkap tersedia dalam proyek tim.
