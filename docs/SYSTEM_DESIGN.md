> Arsip persiapan V3. Untuk versi yang berjalan, lihat README.md di akar proyek, docs/METODE.md dan docs/qa. Keputusan terbaru ada di bagian akhir docs/DECISION_LOG.md.

# Rancangan EduBridge Indonesia
Tujuan: analisis pemerataan partisipasi remaja 16–18 tahun, dropout dan konteks sosial. Target pengguna: dinas pendidikan, perencana kebijakan, peneliti dan masyarakat.
## Arsitektur
XLSX + PDF asli → ETL Python → CSV terverifikasi → analitik dan skor transparan → Streamlit + Plotly → deployment publik.
Tidak memerlukan database, login, API backend atau model ML pada MVP. Halaman Metodologi harus menjelaskan keterbatasan; jangan menyebut indeks sebagai skor pemerintah atau prediksi individu.
## Halaman
1. Ringkasan Nasional: KPI APS 16–18, 100−APS, gap 13–15 vs 16–18, 38 provinsi; grafik APS kelompok usia dan peringkat provinsi.
2. Analisis Regional: filter provinsi, jenjang SMA/SMK, perbandingan dropout, scatter kemiskinan vs APS, korelasi Spearman; choropleth peta 38 wilayah dan fallback bar ranking.
3. Profil Wilayah: bandingkan provinsi dengan nasional, dropdown wilayah, RLS, jumlah guru, gender, label Rapor; tampilkan periode, nilai hilang dan definisi.
4. Prioritas & Metodologi: tabel prioritas per jenjang, komponen skor, slider bobot, peringkat perubahan, panel rekomendasi berbasis indikator, sumber dan batasan.
## Skor usulan (sudah diuji eksploratif, belum diimplementasikan di aplikasi)
Masing-masing variabel risiko dinormalisasi min–max ke 0–100 menggunakan seluruh 38 provinsi, bukan subset hasil filter. Jika rentang nol, komponen konstan menjadi 0 dengan catatan.
Indeks = 0,60 × N(100−APS usia 16–18) + 0,25 × N(dropout jenjang SMA atau SMK) + 0,15 × N(persentase miskin Maret 2026). Bobot dapat diubah, jumlah harus 1. SMA dan SMK dihitung terpisah. Uji sensitivitas (60/25/15, 80/20/0, 40/40/20); sajikan perubahan peringkat. Indeks adalah skenario prioritas relatif bukan estimasi dampak program, kausalitas atau probabilitas putus sekolah. Validasi bobot melalui penjelasan substantif; potensi indikator berkorelasi dan double counting harus dibahas.
## Temuan awal terhitung
- APS nasional 13–15: 96,37%; 16–18: 77,91%; selisih 18,46 poin persentase, bukan angka transisi kohor.
- APS 16–18 Papua Tengah 44,69%, DI Yogyakarta 92,67%, selisih 47,98 poin.
- Spearman APS 16–18 dengan kemiskinan −0,354 dan RLS 15+ 0,691 (38 provinsi); korelasi eksploratif bukan kausal.
- Spearman kemiskinan dengan dropout SMA 0,502 dan SMK 0,652.
## Hipotesis rekomendasi untuk diverifikasi saat EDA
- Wilayah partisipasi rendah dan kemiskinan tinggi: kaji akses bantuan pendidikan, biaya transportasi dan program kembali bersekolah melalui verifikasi lapangan.
- Wilayah dropout SMK tinggi: kaji retensi dan pendampingan peserta didik SMK; jangan menyimpulkan penyebab dari korelasi saja.
## Kriteria penerimaan
6 visualisasi target (minimum 3), filter benar, 3 insight tervalidasi dan 2 rekomendasi, sumber/definisi, uji desktop/mobile, deployment publik tanpa login, link video dan dokumen. Jangan menambah fitur yang tidak menjawab pertanyaan utama.

## Pembaruan checkpoint 03
Peta sudah tersedia dan join 38/38 valid; peta bukan batas resmi bersertifikat. Lihat GEO_AUDIT.md. Hasil EDA skenario awal di reports/preliminary_priority_scenarios.csv. Spesifikasi implementasi yang lebih lengkap dan gate submit di IMPLEMENTATION_SPEC.md (meneruskan rancangan ini).

## Checkpoint 04 — final scope
Data tambahan SMA/SMK dan APK/APM sudah valid dan terintegrasi; gunakan spesifikasi aktif di IMPLEMENTATION_SPEC.md dan MASTER_PROMPT_ASTRA.md. Tambahkan dua dimensi urgensi (APS) dan skala (populasi usia 16–18 2025), serta profil rasio siswa/guru. Tidak ada headcount ATS yang valid; tidak ditaksir.
