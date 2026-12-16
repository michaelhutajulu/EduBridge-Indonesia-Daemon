# Status kerja EduBridge Indonesia • 16 Desember 2026

Status ini menggantikan daftar rencana data V3 di bawah.

- [x] Audit sumber 38 provinsi, ETL, pembanding nasional, batasan dan pengujian.
- [x] Aplikasi Streamlit dan HTML luring dengan empat halaman, peta, ekspor dan uji bobot.
- [x] Analisis tiga skenario per jenjang, pemeriksaan peringkat persentil, angka dan rekomendasi.
- [x] Tes browser dan analisis, dokumentasi hasil dan tangkapan layar.
- [x] Folder deploy dan dataset mandiri, panduan publikasi, naskah dan video berteks, draf ringkasan serta tautan.
- [ ] Tim meninjau isi, definisi, hasil dan deklarasi AI.
- [ ] Publikasikan aplikasi, video, dataset dan kode. Uji akses anonim.
- [ ] Ekspor PDF dari Word dan periksa ulang format. Lengkapi administrasi terpisah.
- [ ] Uji enam item, kirim melalui formulir resmi, simpan bukti, pertahankan tautan sampai 22 Desember.
- [ ] Jika lolos, latihan final 5 + 3 + 5 menit.

## Arsip tahapan awal

# Roadmap EduBridge Indonesia — CDC 2026
Checkpoint 03, 16 Des 2026. Deadline guidebook 23.59 WIB. Target: prototipe analitik yang valid dan dapat diakses juri.
## Selesai
- [x] Fokus pendidikan remaja usia 16–18.
- [x] Membuka 7 workbook asli.
- [x] Mencocokkan 38 provinsi dengan nama; memisahkan Indonesia/Luar Negeri.
- [x] Menemukan alternatif tabel kemiskinan dan mentranskripsi kolom total 2025 September serta 2026 Maret.
- [x] Ekstraksi label Rapor SMA/SMK provinsi (76 baris).
- [x] Validasi 38 kunci unik, tanpa kosong pada tabel inti, rentang persentase, dan 76 label.
- [x] Analisis eksploratif awal (Spearman).

## Berikutnya, prioritas pengembangan
- [x] Terima PDF nasional BPS Tabel 8 dan cocokkan 78 nilai dengan transkripsi sebelumnya.
- [x] Terima workbook gender dan integrasikan 4 rasio (1 nilai PT sumber kosong).
- [x] Kemas 8 workbook, PDF, infografik, data olahan, guidebook, template, dan struktur proyek.
- [x] Tambah jumlah siswa dan guru saja SMA/SMK dengan cakupan sama; rasio tersedia (checkpoint 04).
- [ ] EDA: distribusi APS, gap, putus sekolah, korelasi, outlier, uji sensitivitas.
- [ ] Dashboard 4 halaman: Ringkasan, Analisis Regional, Profil Wilayah, Prioritas & Metodologi.
- [ ] Minimal 3 visualisasi (target 6), filter provinsi dan jenjang, 3 insight dan 2 rekomendasi.
- [ ] Priority engine: usulan skor per jenjang = 60% kekurangan partisipasi (100-APS 16–18) + 25% dropout jenjang + 15% kemiskinan, setiap komponen dinormalisasi transparan terhadap 38 provinsi; bobot dapat diubah. Uji beberapa skenario/rank-stability dan jangan menyamakannya dengan risiko individu. Gunakan SMA/SMK terpisah.
- [ ] Unit test nilai/merge/filter, UI QA, deployment publik.
- [ ] Ringkasan maksimal 3 halaman dan deklarasi AI; video demo; source code; tautan PDF dashboard. Administrasi tetap diperlukan sebelum pengumpulan.

## Keputusan (diperbarui checkpoint 02)
Rasio gender sudah diterima sebagai konteks; APM absolut belum diterima pada checkpoint 02 (sudah diterima pada checkpoint 04); fasilitas desa bukan scope. Jangan memblokir MVP untuk data tersebut. Prioritaskan partisipasi, putus sekolah, kemiskinan, konteks RLS dan label capaian. Model ML kompleks tidak diwajibkan; gunakan analisis dan simulator yang dapat dipertanggungjawabkan.

## Checkpoint 03 — peningkatan fondasi data
- [x] Validasi ZIP sumber GeoJSON dan atribusi.
- [x] Audit kode duplikat 91/92; gunakan nama kanonik.
- [x] Perbaikan geometri Papua Barat dan Maluku; 38/38 valid GDAL.
- [x] Integrasi peta satu-ke-satu dengan 38 provinsi, tidak mengubah statistik.
- [x] Uji eksploratif enam kombinasi jenjang/skenario bobot.
- [x] PDF SMA, SMK, APK/APM dan Ikhtisar diterima dan diaudit (checkpoint 04).
- [ ] Implementasi penuh aplikasi — lihat docs/IMPLEMENTATION_SPEC.md.
- [ ] Uji runtime, akses publik, video, laporan, persetujuan admin dan submit.

## Checkpoint 04 — fondasi final
- [x] 4 PDF asli; ETL dan validasi silang 400 sel Ikhtisar, 76 guru, total/pembulatan, cakupan nasional.
- [x] province_analysis.csv 38×75 dan map V3; data tambahan untuk profil, tidak mengubah rumus indeks.
- [x] Dokumentasi metodologi serta master prompt Astra.
- [ ] Bangun dashboard, uji, siapkan output karya, deploy, verifikasi tautan, video, dan submit manual.
