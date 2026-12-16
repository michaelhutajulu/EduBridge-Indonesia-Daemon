# EduBridge Indonesia

Tim Daemon • Institut Teknologi Del • AI & Coding Dashboard Challenge 2026 • Pendidikan

Kami mengkaji akses pendidikan menengah di 38 provinsi. Lihat peta, telusuri angka wilayah, lalu uji peringkat ketika bobot akses, retensi dan kemiskinan berubah. Hasil merupakan urutan usulan kajian. Selisih APS antarkelompok usia tidak mengukur siswa yang keluar.

## Menjalankan aplikasi

Dari direktori yang memuat dashboard.py, gunakan Python 3.12 dalam lingkungan virtual.

```text
python -m pip install -r requirements.txt
python scripts/verify.py
python -m streamlit run dashboard.py
```

Untuk pengujian, buat salinan HTML lokal dahulu, lalu jalankan tes. Berkas HTML dihasilkan di komputer Anda dan tidak perlu dikomit.

```text
python -m src.ui.build
python -m unittest discover -s tests -v
```

Di Streamlit Community Cloud gunakan direktori ini sebagai akar repositori, berkas utama dashboard.py dan Python 3.12. Sertakan .streamlit/config.toml, src, docs, reports, data dan font. Tidak ada kredensial aplikasi yang diperlukan.

## Data dan metode

Enam berkas hasil pengolahan di data/processed adalah input langsung. Kami menggunakan BPS 2026, Rapor Pendidikan dan penduduk 2025, serta statistik pendidikan TA 2025/2026. Lihat docs/METODE.md, docs/DATA_DICTIONARY.md, docs/DATA_SOURCES.md dan data/external/education/README.md. Inventaris input mengacu pada arsip kerja lengkap. PDF dan workbook asli disimpan terpisah dari situs. Tes membandingkan 228 baris skor dan peringkat.

Geometri adaptasi [denyherianto](https://github.com/denyherianto/indonesia-geojson-topojson-maps-with-38-provinces) di bawah [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Nama diselaraskan dan dua geometri diperbaiki. Batas indikatif. Lihat docs/GEO_AUDIT.md. Font DM Sans disertai SIL OFL di src/visualization/fonts. Lisensi Plotly ada di docs/LICENSE_PLOTLY.txt.

Kami menggunakan ChatGPT untuk membantu merumuskan masalah, mengolah dan memeriksa data, mengembangkan dan menguji kode, serta menyunting dokumen dan menyiapkan demo. Perhitungan pada aplikasi berjalan lokal dengan rumus yang dapat ditelusuri.
